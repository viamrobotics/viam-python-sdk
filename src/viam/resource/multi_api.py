"""Support for resources that serve more than one API under a single name.

A model registered with ``Registry.register_multi_api`` is built once and served under every API it declares.
This module holds the handle that represents such a resource, and the helpers for building and consuming one.
"""

import inspect
import sys
from typing import TYPE_CHECKING, Any, Dict, List, Mapping, Optional, Sequence, Tuple, Type, TypeVar, Union

from grpclib.client import Channel
from typing_extensions import Self

from viam.errors import ResourceNotFoundError, ViamError
from viam.logging import getLogger
from viam.proto.common import ResourceName

from .base import ResourceBase
from .types import API

if TYPE_CHECKING:
    from viam.robot.client import RobotClient
    from viam.utils import ValueTypes

    from .types import Model

LOGGER = getLogger(__name__)

ResourceT = TypeVar("ResourceT", bound=ResourceBase)

# The frame system cannot yet combine more than one kinematic API on a single resource.
_KINEMATIC_APIS = frozenset({"rdk:component:arm", "rdk:component:gantry", "rdk:component:gripper"})

# Methods every resource class defines for itself. They are never called through an API's RPC service,
# so two APIs defining them differently is not a conflict.
_NON_API_METHODS = frozenset({"from_robot", "get_resource_name"})


class MultiAPIResource(ResourceBase):
    """A single resource that serves more than one API.

    It maps each API it serves to the object that implements that API. For a class that inherits every API, each
    API maps to the same object. For a resource built with ``compose``, each API maps to its own object.

    Use ``as_type`` to get the object for one API, and ``apis_of`` to list the APIs.

    Its own ``API`` is the first of the APIs it serves, sorted by their string form. ``do_command`` and ``get_status``
    go to the object serving that API.
    """

    def __init__(self, name: str, by_api: Mapping[API, ResourceBase], *, channel: Optional[Channel] = None):
        if not by_api:
            raise ValueError("A MultiAPIResource must serve at least one API")
        self.name = name
        self._by_api: Dict[API, ResourceBase] = dict(sorted(by_api.items(), key=lambda item: str(item[0])))
        self._channel = channel
        # ResourceBase declares API per class, but the APIs of a multi-API resource are only known per instance.
        self.API = next(iter(self._by_api))  # pyright: ignore [reportAttributeAccessIssue]
        # One name for the whole resource, as viam-server uses, rather than the logger of one of its APIs.
        self.logger = getLogger(f"composite/{name}")

    @classmethod
    def from_robot(cls, robot: "RobotClient", name: str) -> Self:
        """Get the multi-API resource named ``name`` from the provided robot, under every API the robot serves it with.

        Args:
            robot (RobotClient): The robot
            name (str): The name of the resource

        Raises:
            ResourceNotFoundError: Raised if the robot has no resource with that name, or serves it under one API only.
                Use ``named_from_provider`` to get a resource whether it serves one API or several.

        Returns:
            Self: The resource, if it exists on the robot
        """
        resource = named_from_provider(robot, name)
        if not isinstance(resource, cls):
            raise ResourceNotFoundError("multi-API resource", name)
        return resource

    @property
    def apis(self) -> List[API]:
        """The APIs this resource serves, sorted by their string form."""
        return list(self._by_api.keys())

    @property
    def subresources(self) -> List[ResourceBase]:
        """Each distinct object behind this resource, once, in the order of ``apis``."""
        distinct: List[ResourceBase] = []
        for sub in self._by_api.values():
            if not any(sub is seen for seen in distinct):
                distinct.append(sub)
        return distinct

    def resource_for_api(self, api: API) -> Optional[ResourceBase]:
        """Get the object that serves ``api``, or ``None`` if this resource does not serve it."""
        return self._by_api.get(api)

    async def do_command(
        self, command: Mapping[str, "ValueTypes"], *, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, "ValueTypes"]:
        """Send a command to the object serving the first API."""
        return await self.subresources[0].do_command(command, timeout=timeout, **kwargs)

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, "ValueTypes"]:
        """Get the status of the object serving the first API."""
        return await self.subresources[0].get_status(timeout=timeout, **kwargs)

    async def close(self):
        """Close each distinct object behind this resource once.

        Every object is closed even if an earlier one fails. The first error is raised once all have been tried.
        """
        first_error: Optional[Exception] = None
        for sub in self.subresources:
            try:
                await sub.close()
            except Exception as e:
                if first_error is None:
                    first_error = e
                else:
                    LOGGER.error(f"Error while closing {self.name}", exc_info=e)
        if first_error is not None:
            raise first_error

    def __repr__(self) -> str:
        return f"<MultiAPIResource {self.name} [{', '.join(str(api) for api in self.apis)}]>"


def compose(subs: Mapping[Union[Type[ResourceBase], API], ResourceBase]) -> MultiAPIResource:
    """Build one resource out of one object per API.

    Use this when two APIs of a model define the same method differently (for example ``get_properties`` on a
    camera and on a movement sensor), so that a single class cannot implement both. Give each API its own object,
    typically a small class that holds the shared device and forwards to it.

    ``do_command`` and ``get_status`` on the resulting resource go to one object only, the one serving the first API.
    Implement them once on the shared device and forward to it from every object, so they behave the same whichever
    API a caller uses and can draw on all of them.

    ::

        device = MyDevice(config.name)
        return compose({Camera: CameraSide(device), MovementSensor: MovementSensorSide(device)})

    Args:
        subs (Mapping[Type[ResourceBase] | API, ResourceBase]): The object serving each API, keyed by the API's
            resource class or by the ``API`` itself

    Raises:
        ValueError: Raised if ``subs`` is empty, names two objects for one API, or the objects have different names
        TypeError: Raised if an object keyed by a resource class is not an instance of that class

    Returns:
        MultiAPIResource: The resource serving every given API
    """
    if not subs:
        raise ValueError("compose requires at least one resource")
    by_api: Dict[API, ResourceBase] = {}
    name: Optional[str] = None
    for key, sub in subs.items():
        if isinstance(key, API):
            api = key
        else:
            api = key.API
            if not isinstance(sub, key):
                raise TypeError(f"The resource given for {api} is a {type(sub).__name__}, which is not a {key.__name__}")
        if api in by_api:
            raise ValueError(f"compose was given more than one resource for {api}")
        if name is None:
            name = sub.name
        elif sub.name != name:
            raise ValueError(f"compose was given resources with different names: {name!r} and {sub.name!r}")
        by_api[api] = sub
    assert name is not None
    return MultiAPIResource(name, by_api)


def apis_of(res: ResourceBase) -> List[API]:
    """Get the APIs a resource serves, sorted by their string form. This is a best-effort report.

    ::

        res = named_from_provider(machine, "combo")
        for api in apis_of(res):
            print(api)

    Args:
        res (ResourceBase): The resource

    Returns:
        List[API]: The APIs the resource serves
    """
    if isinstance(res, MultiAPIResource):
        return res.apis
    apis: List[API] = []
    for klass in type(res).mro():
        api = klass.__dict__.get("API")
        if isinstance(api, API) and api not in apis:
            apis.append(api)
    return sorted(apis, key=str)


def as_type(res: ResourceBase, api: Type[ResourceT]) -> ResourceT:
    """Get a resource as one of the APIs it serves.

    When ``res`` came from a machine connection and does not list the API, this still returns a client for it.
    Calls on that client fail if the machine does not serve the API for this name.

    ::

        res = named_from_provider(machine, "combo")
        cam = as_type(res, Camera)
        imu = as_type(res, Sensor)

    Args:
        res (ResourceBase): The resource
        api (Type[ResourceT]): The resource class of the API to get, for example ``Camera``

    Raises:
        TypeError: Raised if the resource does not serve the API and is not connected to a machine

    Returns:
        ResourceT: The resource as ``api``
    """
    served_api = api.API
    if isinstance(res, MultiAPIResource):
        sub = res.resource_for_api(served_api)
        if sub is not None:
            if not isinstance(sub, api):
                raise TypeError(f"Resource {res.name!r} serves {served_api} with a {type(sub).__name__}, which is not a {api.__name__}")
            return sub
        channel = res._channel
    else:
        if isinstance(res, api):
            return res
        channel = getattr(res, "channel", None)

    if isinstance(channel, Channel):
        from .registry import Registry

        return Registry.lookup_api(served_api).create_rpc_client(res.name, channel)  # type: ignore
    raise TypeError(f"Resource {res.name!r} does not serve {served_api}")


def named_from_provider(provider: Union["RobotClient", Mapping[ResourceName, ResourceBase]], name: str) -> ResourceBase:
    """Get a resource by name alone, without naming its API.

    A name served under one API returns that resource. A name served under several APIs returns one
    ``MultiAPIResource`` covering all of them.

    ::

        res = named_from_provider(machine, "combo")
        cam = as_type(res, Camera)

    Args:
        provider (RobotClient | Mapping[ResourceName, ResourceBase]): Where to look: a machine connection, or the
            dependencies passed to a resource
        name (str): The name of the resource

    Raises:
        ResourceNotFoundError: Raised if the provider has no resource with that name
        ViamError: Raised if ``name`` is a short name that resources of more than one remote share

    Returns:
        ResourceBase: The resource
    """
    if isinstance(provider, Mapping):
        found = resources_with_name(provider, name)
    else:
        found = provider._resources_by_name(name)
    if not found:
        raise ResourceNotFoundError("resource", name)
    if len(found) == 1:
        return next(iter(found.values()))

    # Use the name the resources are actually served under, which for a remote includes its prefix.
    full_name = next(iter(found)).name
    channel = next((ch for ch in (getattr(res, "channel", None) for res in found.values()) if isinstance(ch, Channel)), None)
    return MultiAPIResource(full_name, {API.from_resource_name(rn): res for rn, res in found.items()}, channel=channel)


def resources_with_name(resources: Mapping[ResourceName, ResourceBase], name: str) -> Dict[ResourceName, ResourceBase]:
    """Get every resource with the given name, one per API the name is served under.

    If nothing has that exact name, a remote resource is matched by its short name (``arm`` for ``remote:arm``),
    as long as the short name belongs to a single resource.

    Raises:
        ViamError: Raised if resources of more than one remote share the short name
    """
    found = {rn: res for rn, res in resources.items() if rn.name == name}
    if not found:
        short = {rn: res for rn, res in resources.items() if rn.name.split(":")[-1] == name}
        full_names = sorted({rn.name for rn in short})
        if len(full_names) > 1:
            raise ViamError(
                f"multiple resources share the simple name {name!r} ({', '.join(full_names)}); "
                "look it up by its fully qualified name instead"
            )
        found = short
    return found


def colliding_methods(resource_types: Sequence[type]) -> Dict[str, List[type]]:
    """Find the methods that two or more of the given resource classes define with different signatures.

    One class cannot serve two APIs that disagree about a method, so such a model has to be built with ``compose``.

    Args:
        resource_types (Sequence[type]): The resource classes of the APIs, for example ``[Camera, MovementSensor]``

    Returns:
        Dict[str, List[type]]: The classes that disagree, keyed by method name. Empty if there are none.
    """
    definitions: Dict[str, Dict[type, Tuple[Any, Any]]] = {}
    for resource_type in resource_types:
        for klass in resource_type.mro():
            # A class that every given type inherits (for example ComponentBase) defines the method once for all of them.
            if klass is object or all(klass in other.__mro__ for other in resource_types):
                continue
            for method_name, method in klass.__dict__.items():
                if method_name.startswith("_") or not inspect.isfunction(method):
                    continue
                # Every resource shares the ResourceBase methods (do_command, get_status, close) by contract.
                if method_name in _NON_API_METHODS or method_name in ResourceBase.__dict__:
                    continue
                definitions.setdefault(method_name, {}).setdefault(resource_type, _call_shape(method, klass))

    collisions: Dict[str, List[type]] = {}
    for method_name, by_type in definitions.items():
        shapes = list(by_type.values())
        if any(shape != shapes[0] for shape in shapes[1:]):
            collisions[method_name] = list(by_type.keys())
    return collisions


def _call_shape(method, owner: type) -> Tuple[Any, Any]:
    """Describe how a method is called and what it returns, ignoring parameter annotations and defaults.

    ``extra: Dict[str, Any]`` and ``extra: Mapping[str, Any]`` are the same call, but a different parameter list
    or a different return type is not.
    """
    signature = inspect.signature(method)
    parameters = tuple((parameter.name, parameter.kind.name) for parameter in signature.parameters.values())
    returns = signature.return_annotation
    if isinstance(returns, str):
        # A string annotation (for example under ``from __future__ import annotations``) names its type relative to the
        # module and class that define the method. Resolve it there, so the same text in two classes is not taken for
        # the same type, and a type spelled as a string still matches the same type spelled directly.
        module = sys.modules.get(method.__module__)
        try:
            returns = eval(returns, dict(vars(module)) if module else {}, dict(vars(owner)))
        except Exception:
            pass
    return parameters, returns


def kinematic_apis(apis: Sequence[API]) -> List[API]:
    """Get the APIs in ``apis`` that take part in the frame system as a kinematic chain (arm, gantry, gripper)."""
    return [api for api in apis if str(api) in _KINEMATIC_APIS]


def to_multi_api_resource(resource: ResourceBase, apis: Sequence[API], name: str, model: "Model") -> MultiAPIResource:
    """Turn what a model's creator returned into a ``MultiAPIResource`` serving exactly ``apis``.

    Args:
        resource (ResourceBase): What the creator returned: one object that implements every API,
            or the result of ``compose``
        apis (Sequence[API]): The APIs the model was registered with
        name (str): The configured name of the resource
        model (Model): The model, for error messages

    Raises:
        TypeError: Raised if the resource does not implement every declared API, serves an undeclared one, or is a
            single object whose APIs define a method differently

    Returns:
        MultiAPIResource: The resource serving every declared API
    """
    from .registry import Registry

    if isinstance(resource, MultiAPIResource):
        if resource.name != name:
            raise TypeError(f"Model {model} returned a resource named {resource.name!r} for the config named {name!r}")
        for api in apis:
            if resource.resource_for_api(api) is None:
                raise TypeError(f"Model {model} does not implement declared API {api}")
        for api in resource.apis:
            if api not in apis:
                raise TypeError(f"Model {model} serves {api}, which it was not registered with")
        return resource

    resource_types = [Registry.lookup_api(api).resource_type for api in apis]
    for api, resource_type in zip(apis, resource_types):
        if not isinstance(resource, resource_type):
            raise TypeError(
                f"Model {model} does not implement declared API {api}: {type(resource).__name__} is not a {resource_type.__name__}"
            )
    collisions = colliding_methods(resource_types)
    if collisions:
        raise TypeError(_collision_message(str(model), collisions))
    return MultiAPIResource(name, {api: resource for api in apis})


def _collision_message(what: str, collisions: Mapping[str, List[type]]) -> str:
    details = "; ".join(f"{method} ({', '.join(t.__name__ for t in types)})" for method, types in sorted(collisions.items()))
    return (
        f"{what} cannot serve its APIs from one class because they define these methods differently: {details}. "
        "Give each API its own object and combine them with viam.resource.compose"
    )
