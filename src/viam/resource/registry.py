from dataclasses import dataclass
from threading import Lock
from typing import TYPE_CHECKING, Callable, ClassVar, Dict, Generic, List, Mapping, Sequence, Type, TypeVar

from grpclib.client import Channel

from viam.errors import DuplicateResourceError, ResourceNotFoundError, ValidationError

from .base import ResourceBase

if TYPE_CHECKING:
    from .rpc_service_base import ResourceRPCServiceBase
    from .types import API, Model, ResourceCreator, Validator

Resource = TypeVar("Resource", bound=ResourceBase)


@dataclass
class ResourceCreatorRegistration:
    """An object representing a resource creator to be registered.

    If creating a custom Resource creator, you should register the creator by creating a ``ResourceCreatorRegistration`` object and
    registering it to the ``Registry``.
    """

    creator: "ResourceCreator"
    """A function that can create a resource given a mapping of dependencies (``ResourceName`` to ``ResourceBase``
    """

    validator: "Validator" = lambda x: ([], [])
    """A function that can validate a resource and return implicit dependencies.

    If called without a validator function, default to a function returning an empty Sequence
    """


@dataclass
class ResourceRegistration(Generic[Resource]):
    """An object representing a resource to be registered.

    This object is generic over the ``ResourceBase``, and it includes various functionality for the resource,
    such as creating its RPC client or status.

    If creating a custom Resource type, you should register the resource by creating a ``ResourceRegistration`` object and registering it
    to the ``Registry``.
    """

    resource_type: Type[Resource]
    """The type of the Resource to be registered
    """

    rpc_service: Type["ResourceRPCServiceBase"]
    """The type of the RPC service of the resource. This must extend from ``RPCServiceBase``
    """

    create_rpc_client: Callable[[str, Channel], Resource]
    """A function that will create the RPC client for this resource
    """


class Registry:
    """The global registry of robotic parts.

    **NB** The Registry should almost never be used directly

    The Registry keeps track of the types of Resources that are available on robots using this SDK. All the base resource types are
    pre-registered (for example Arm, Motor).

    If you create a new resource type that is not an extension of any of the existing base resource types, then you must register said
    resource using ``Registry.register(...)``.
    """

    _APIS: ClassVar[Dict["API", ResourceRegistration]] = {}
    _RESOURCES: ClassVar[Dict[str, ResourceCreatorRegistration]] = {}
    _MULTI_API_MODELS: ClassVar[Dict[str, List["API"]]] = {}
    _lock: ClassVar[Lock] = Lock()

    @classmethod
    def register_api(cls, registration: ResourceRegistration[Resource]):
        """Register a API with the Registry

        Args:
            registration (ResourceRegistration): Object containing registration data for the API

        Raises:
            DuplicateResourceError: Raised if the API to register is already in the registry
            ValidationError: Raised if registration is missing any necessary parameters
        """
        with cls._lock:
            if registration.resource_type.API in cls._APIS:
                raise DuplicateResourceError(str(registration.resource_type.API))

            if registration.resource_type and registration.rpc_service and registration.create_rpc_client:
                cls._APIS[registration.resource_type.API] = registration
            else:
                raise ValidationError("Passed resource registration does not have correct parameters")

    @classmethod
    def register_resource_creator(cls, api: "API", model: "Model", registration: ResourceCreatorRegistration):
        """Register a specific ``Model`` and validator function for the specific resource ``API`` with the Registry

        Args:
            api (API): The API of the resource
            model (Model): The Model of the resource
            registration (ResourceCreatorRegistration): The registration functions of the model

        Raises:
            DuplicateResourceError: Raised if the API and Model pairing is already registered
            ValueError: Raised if the Model was registered with ``register_multi_api`` for a set of APIs that does not include this one
            ValidationError: Raised if registration does not have creator
        """
        key = f"{api}/{model}"
        with cls._lock:
            if key in cls._RESOURCES:
                raise DuplicateResourceError(key)
            multi_api = cls._MULTI_API_MODELS.get(str(model))
            if multi_api is not None and api not in multi_api:
                raise ValueError(
                    f"Model {model} is registered as one resource serving {', '.join(str(a) for a in multi_api)}; "
                    f"it cannot also be registered separately under {api}"
                )

            if registration.creator:
                cls._RESOURCES[key] = registration
            else:
                raise ValidationError("A creator function was not provided")

    @classmethod
    def register_multi_api(cls, apis: Sequence["API"], model: "Model", registration: ResourceCreatorRegistration):
        """Register one ``Model`` that serves one or more APIs as a single resource.

        The resource is created once and served under every API in ``apis``. The creator returns either one object
        that implements every API, or the result of ``viam.resource.compose`` when two of the APIs define the same
        method differently.

        ::

            class CamSensor(Sensor, Camera):
                MODEL = Model(ModelFamily("acme", "camera"), "imu")

                @classmethod
                def new(cls, config, dependencies):
                    return cls(config.name)

                ...

            Registry.register_multi_api(
                [Sensor.API, Camera.API],
                CamSensor.MODEL,
                ResourceCreatorRegistration(CamSensor.new),
            )

        A class that uses the ``EasyResource`` mixin is registered when it is defined, so it does not call this.

        Args:
            apis (Sequence[API]): The APIs the model serves
            model (Model): The Model of the resource
            registration (ResourceCreatorRegistration): The registration functions of the model

        Raises:
            ValueError: Raised if ``apis`` is empty, holds more than one of arm, gantry and gripper, or the Model is
                already registered under an API outside ``apis``
            DuplicateResourceError: Raised if the Model is already registered for one of the APIs
            ValidationError: Raised if registration does not have creator
        """
        from .multi_api import kinematic_apis

        unique_apis: List["API"] = []
        for api in apis:
            if api not in unique_apis:
                unique_apis.append(api)
        if not unique_apis:
            raise ValueError(f"register_multi_api requires at least one API for model {model}")
        kinematic = kinematic_apis(unique_apis)
        if len(kinematic) > 1:
            raise ValueError(
                f"Model {model} registers {len(kinematic)} kinematic APIs; a model may serve at most one of arm, gantry and gripper"
            )
        if not registration.creator:
            raise ValidationError("A creator function was not provided")

        with cls._lock:
            for api in unique_apis:
                key = f"{api}/{model}"
                if key in cls._RESOURCES:
                    raise DuplicateResourceError(key)
            if len(unique_apis) > 1:
                # viam-server builds a model advertised under several APIs once, so an API registered outside this set
                # would never be served.
                for key in cls._RESOURCES:
                    # split on the first "/" only: an API never contains one, but a model name can
                    other_api, _, other_model = key.partition("/")
                    if other_model == str(model) and other_api not in [str(api) for api in unique_apis]:
                        raise ValueError(
                            f"Model {model} is already registered under {other_api}; "
                            "register every API it serves in one register_multi_api call"
                        )
            for api in unique_apis:
                cls._RESOURCES[f"{api}/{model}"] = registration
            if len(unique_apis) > 1:
                cls._MULTI_API_MODELS[str(model)] = sorted(unique_apis, key=str)

    @classmethod
    def apis_for_model(cls, model: "Model") -> List["API"]:
        """Get the APIs a ``Model`` was registered with through ``register_multi_api``.

        Args:
            model (Model): The Model of the resource

        Returns:
            List[API]: The APIs the model serves as one resource, sorted by their string form. Empty if the model
            serves a single API.
        """
        with cls._lock:
            return list(cls._MULTI_API_MODELS.get(str(model), []))

    @classmethod
    def lookup_api(cls, api: "API") -> ResourceRegistration:
        """Lookup and retrieve a registered API by its name

        Args:
            api (str): The API of the resource

        Raises:
            ResourceNotFoundError: Raised if the API is not registered

        Returns:
            ResourceRegistration: The registration object of the resource
        """
        with cls._lock:
            try:
                return cls._APIS[api]
            except KeyError:
                raise ResourceNotFoundError(api.resource_type, api.resource_subtype)

    @classmethod
    def lookup_resource_creator(cls, api: "API", model: "Model") -> "ResourceCreator":
        """Lookup and retrieve a registered resource creator by its API and model

        Args:
            api (API): The API of the resource
            model (Model): The Model of the resource

        Raises:
            ResourceNotFoundError: Raised if the API Model pairing is not registered

        Returns:
            ResourceCreator: The function to create the resource
        """
        with cls._lock:
            try:
                return cls._RESOURCES[f"{api}/{model}"].creator
            except KeyError:
                raise ResourceNotFoundError(api.resource_type, api.resource_subtype)

    @classmethod
    def lookup_validator(cls, api: "API", model: "Model") -> "Validator":
        """Lookup and retrieve a registered validator function by its API and model. If there is none, return None

        Args:
            api (API): The API of the resource
            model (Model): The Model of the resource

        Returns:
            Validator: The function to validate the resource
        """
        try:
            return cls._RESOURCES[f"{api}/{model}"].validator
        except AttributeError:
            return lambda x: ([], [])
        except KeyError:
            raise ResourceNotFoundError(api.resource_type, api.resource_subtype)

    @classmethod
    def REGISTERED_APIS(cls) -> Mapping["API", ResourceRegistration]:
        """The dictionary of all registered resources
        - Key: API of the resource
        - Value: The registration object for the resource

        Returns:
            Mapping[API, ResourceRegistration]: All registered resources
        """
        with cls._lock:
            return cls._APIS.copy()

    @classmethod
    def REGISTERED_RESOURCE_CREATORS(cls) -> Mapping[str, "ResourceCreatorRegistration"]:
        """The dictionary of all registered resources
        - Key: API/model
        - Value: The ResourceCreatorRegistration for the resource

        Returns:
            Mapping[str, ResourceCreatorRegistration]: All registered resources
        """
        with cls._lock:
            return cls._RESOURCES.copy()
