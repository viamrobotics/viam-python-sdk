import inspect
import re
from abc import ABCMeta
from typing import Callable, ClassVar, List, Mapping, Optional, Sequence, Tuple, Union

from viam.proto.app.robot import ComponentConfig
from viam.proto.common import ResourceName

from .. import logging
from ..errors import MethodNotImplementedError
from .base import ResourceBase
from .multi_api import _collision_message, colliding_methods
from .registry import Registry, ResourceCreatorRegistration
from .types import API, Model, ModelFamily

modelRegex = re.compile(r"^([^:]+):([^:]+):([^:]+)$")

logger = logging.getLogger(__name__)

# EasyResource has an attribute named API, so the type cannot be spelled inside the class body.
_APIs = List[API]


def _parse_model(orig: Union[str, Model]) -> Model:
    "take a model or string and turn it into a Model"
    if isinstance(orig, Model):
        return orig
    match = modelRegex.match(orig)
    if not match:
        raise ValueError(f"MODEL {orig} doesn't match expected format 'org:type:name'")
    *family, name = match.groups()
    return Model(ModelFamily(*family), name)


def _create_stub_fn(name: str, is_async: bool) -> Callable:
    """
    This creates a sync or async stub function which returns a MethodNotImplementedError.
    The stub_model decorator uses these to stub out an abstract base class.
    """
    if is_async:
        # note: this is a pyright bug https://github.com/microsoft/pyright/issues/2136
        async def stub_fn(*args, **kwargs):  # pyright: ignore [reportRedeclaration]
            logger.info(f"{name} not implemented")
            raise MethodNotImplementedError(name)

    else:

        def stub_fn(*args, **kwargs):
            logger.info(f"{name} not implemented")
            raise MethodNotImplementedError(name)

    stub_fn.__name__ = f"{name}_stub"
    return stub_fn


def stub_model(cls: ABCMeta) -> ABCMeta:
    """
    Class decorator which adds error implementations of abstract functions. This means they will fail
    when called, rather than the default where they fail when instantiated. This is intended for developers
    who want to build and test incrementally, not for production use.

    Example:

        @stub_model
        class MyMotor(Motor, EasyResource):
            MODEL = 'viam:motor:easy-resource-example'

    Normally this class would fail to instantiate. With the decorator, it will succeed but the unimplemented
    methods will throw errors at runtime.
    """
    for attr in list(cls.__abstractmethods__):
        val = getattr(cls, attr)
        is_async = inspect.iscoroutinefunction(val)
        stub_fn = _create_stub_fn(attr, is_async)
        setattr(cls, attr, stub_fn)
        logger.debug("patched %s.%s with %s", cls, attr, stub_fn)
        cls.__abstractmethods__ -= {attr}
    return cls


class EasyResource:
    """
    EasyResource is a mixin that simplifies the process of creating Viam modules (extension programs)
    and resources (the resource classes provided by those extension programs).

    Basic usage:

    ::

        class MyModel(Sensor, EasyResource):
            MODEL = "my-org:sensor:my-sensor"

            async def get_readings(self, **kwargs):
                return {"ok": True}

    See examples/easy_resource/main.py for extended usage.

    A model is registered under one API: that of the first resource class it inherits. To serve several APIs as one
    resource, inherit each of them and pass ``multi_api=True``:

    ::

        class CamSensor(Sensor, Camera, EasyResource, multi_api=True):
            MODEL = "my-org:camera:cam-sensor"

    See examples/multi_api_module/main.py.
    """

    API: ClassVar[API]
    MODEL: ClassVar[Model]
    _multi_api: ClassVar[bool] = False

    def __init_subclass__(cls, register=True, multi_api: Optional[bool] = None, **kwargs):
        """
        When you subclass this mixin, it parses cls.MODEL and registers cls in global registry.

        Pass ``multi_api=True`` to register the model under every API it inherits, as one resource. A subclass keeps
        its parent's choice unless it passes its own.
        """
        super().__init_subclass__(**kwargs)
        if multi_api is not None:
            cls._multi_api = multi_api
        if not hasattr(cls, "MODEL"):
            raise ValueError("Please define a MODEL with the format 'org:type:name' on your class, for example 'viam:camera:IMX219'")
        cls.MODEL = _parse_model(cls.MODEL)
        if register:
            cls.register()

    def __init__(self, name: str):
        # note: this mirrors the constructor for ComponentBase and ServiceBase.
        self.name = name

    @classmethod
    def new(cls, config: ComponentConfig, dependencies: Mapping[ResourceName, ResourceBase]):
        """
        This is passed to register_resource_creator. The default implementation only sets the resource name
        when an instance of your model is instantiated. You can override this in your subclass.
        """
        self = cls(config.name)
        logger.debug("created %s %s %s", cls.API, cls.MODEL, config.name)
        return self

    @classmethod
    def validate_config(cls, config: ComponentConfig) -> Tuple[Sequence[str], Sequence[str]]:
        """This method allows you to validate the configuration object received from the machine,
        as well as to return any implicit dependencies based on that `config`.

        Args:
            config (ComponentConfig): The configuration for this resource

        Returns:
            Tuple[Sequence[str], Sequence[str]]: One list of required implicit dependencies and one of optional deps.
        """
        return [], []

    @classmethod
    def _inherited_apis(cls) -> _APIs:
        "the API of every resource class this model inherits, in inheritance order"
        apis: _APIs = []
        for klass in cls.mro():
            api = klass.__dict__.get("API")
            if isinstance(api, API) and api not in apis:
                apis.append(api)
        return apis

    @classmethod
    def register(cls):
        """
        This adds the model to the global registry. It is called by __init_subclass__ and you typically
        won't call it directly.
        """
        # note: We could fix this pyright-ignore if EasyResource inherited ResourceBase, but that crashes in the mro()
        # walk in ResourceManager.register.
        registration = ResourceCreatorRegistration(cls.new, cls.validate_config)  # pyright: ignore [reportArgumentType]
        apis = cls._inherited_apis()

        if cls._multi_api and len(apis) > 1:
            collisions = colliding_methods([Registry.lookup_api(api).resource_type for api in apis])
            if collisions:
                raise TypeError(_collision_message(cls.__name__, collisions))
            logger.debug("registering %s %s", [str(api) for api in apis], cls.MODEL)
            Registry.register_multi_api(apis, cls.MODEL, registration)
            return

        logger.debug("registering %s %s", cls.API, cls.MODEL)
        if len(apis) > 1:
            logger.debug(
                "%s inherits %s but is registered under %s only. Pass multi_api=True to serve every API as one resource",
                cls.__name__,
                [str(api) for api in apis],
                cls.API,
            )
        Registry.register_resource_creator(cls.API, cls.MODEL, registration)
