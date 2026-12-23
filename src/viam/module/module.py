import argparse
import io
import logging as pylogging
import os
import sys
from collections.abc import Iterable
from inspect import isawaitable, iscoroutinefunction
from threading import Lock
from typing import List, Mapping, Optional, Sequence, Tuple

from grpclib.metadata import Deadline
from grpclib.utils import _service_name
from typing_extensions import Self

from viam import logging
from viam.errors import ResourceNotFoundError, ValidationError
from viam.logging import update_log_level
from viam.proto.app.robot import ComponentConfig
from viam.proto.module import (
    AddResourceRequest,
    HandlerDefinition,
    HandlerMap,
    ReadyRequest,
    ReadyResponse,
    ReconfigureResourceRequest,
    RemoveResourceRequest,
    ValidateConfigRequest,
    ValidateConfigResponse,
)
from viam.proto.robot import ResourceRPCSubtype
from viam.resource.base import ResourceBase
from viam.resource.multi_api import MultiAPIResource, to_multi_api_resource
from viam.resource.registry import Registry
from viam.resource.types import API, RESOURCE_TYPE_COMPONENT, RESOURCE_TYPE_SERVICE, Model, ResourceName, resource_name_from_string
from viam.robot.client import RobotClient
from viam.rpc.dial import DialOptions, _host_port_from_url
from viam.rpc.server import Server
from viam.rpc.tracing import install_parent_send_exporter

# These imports are required to register built-in resources with the registry
from ..components.arm import Arm  # noqa: F401
from ..components.base import Base  # noqa: F401
from ..components.board import Board  # noqa: F401
from ..components.button import Button  # noqa: F401
from ..components.camera import Camera  # noqa: F401
from ..components.encoder import Encoder  # noqa: F401
from ..components.gantry import Gantry  # noqa: F401
from ..components.generic import Generic as GenericComponent  # noqa: F401
from ..components.gripper import Gripper  # noqa: F401
from ..components.input import Controller  # noqa: F401
from ..components.motor import Motor  # noqa: F401
from ..components.movement_sensor import MovementSensor  # noqa: F401
from ..components.pose_tracker import PoseTracker  # noqa: F401
from ..components.power_sensor import PowerSensor  # noqa: F401
from ..components.sensor import Sensor  # noqa: F401
from ..components.servo import Servo  # noqa: F401
from ..components.switch import Switch  # noqa: F401
from ..services.discovery import Discovery  # noqa: F401
from ..services.generic import Generic as GenericService  # noqa: F401
from ..services.motion import Motion  # noqa: F401
from ..services.navigation import Navigation  # noqa: F401
from ..services.slam import SLAM  # noqa: F401
from ..services.vision import Vision  # noqa: F401
from .service import ModuleRPCService
from .types import Stoppable

NO_MODULE_PARENT = os.environ.get("VIAM_NO_MODULE_PARENT", "").lower() == "true"
MODULE_ADDRESS_ENV_VAR = "VIAM_MODULE_ADDRESS"


def _parse_module_args() -> argparse.Namespace:
    """
    Parse command-line args. Used by the various `Module` entrypoints.
    """
    p = argparse.ArgumentParser(description="Start this viam python module")
    p.add_argument("socket_path", nargs="?", help="path where this module will serve a unix socket")
    p.add_argument("--log-level", type=lambda name: pylogging._nameToLevel[name.upper()], default=logging.INFO)
    p.add_argument("--tcp-mode", action="store_true")
    args = p.parse_known_args()[0]
    # viam-server passes the unprocessed address here; the positional arg may be a legacy "cleaned" Windows path
    args.socket_path = os.environ.get(MODULE_ADDRESS_ENV_VAR) or args.socket_path
    if not args.socket_path:
        p.error(f"need socket path as command line argument or {MODULE_ADDRESS_ENV_VAR} environment variable")
    return args


class Module:
    _address: str
    _parent_address: Optional[str] = None
    _ready: bool
    _log_level: int
    _lock: Lock
    _tcp_mode: bool
    parent: Optional[RobotClient] = None
    server: Server
    logger: pylogging.Logger

    @classmethod
    def from_args(cls) -> Self:
        """Create a new Module with the args provided in the command line. The first argument after the command must be
        the socket path, unless the ``VIAM_MODULE_ADDRESS`` environment variable is set, in which case it takes
        precedence. If the second argument after the command is "--log-level=debug", the Module's logger will be
        DEBUG level. Otherwise, it will be INFO level. See LogLevel documentation in the RDK for more information on how
        to start modules with a "log-level" commandline argument.

        Raises:
            Exception: If there is no socket path provided in the command line argument or environment

        Returns:
            Module: a new Module instance
        """
        args = _parse_module_args()
        return cls(args.socket_path, log_level=args.log_level, tcp_mode=args.tcp_mode)

    @classmethod
    async def run_with_models(cls, *models: ResourceBase):
        """
        Module entrypoint that takes a list of ResourceBase implementations.
        In most cases you'll want to use run_from_registry instead (see below).
        """
        module = cls.from_args()
        for model in models:
            if not hasattr(model, "MODEL"):
                raise TypeError(f"missing MODEL field on {model}. Resource implementations must define MODEL")
            module.add_model_from_registry(model.API, model.MODEL)  # pyright: ignore [reportAttributeAccessIssue]
        await module.start()

    @classmethod
    async def run_from_registry(cls):
        """
        Module entrypoint that automatically includes all the resources you've created in your program.

        Example:

        if __name__ == '__main__':
            asyncio.run(Module.run_from_registry())

        Full example at examples/easy_resource/main.py.
        """
        module = cls.from_args()
        for key in Registry.REGISTERED_RESOURCE_CREATORS().keys():
            module.add_model_from_registry(*key.split("/"))  # pyright: ignore [reportArgumentType]
        await module.start()

    def __init__(self, address: str, *, log_level: int = logging.INFO, tcp_mode: bool = False) -> None:
        # When a module is launched by viam-server, its stdout is not connected to a tty.  In
        # response, python disables line buffering, which prevents `print` statements from being
        # immediately flushed to viam-server. This behavior can be confusing, interfere with
        # debugging, and is non-standard when compared to other languages.  Here, stdout and stderr
        # are reconfigured to immediately flush.
        if isinstance(sys.stdout, io.TextIOWrapper):
            sys.stdout.reconfigure(line_buffering=True)
        if isinstance(sys.stderr, io.TextIOWrapper):
            sys.stderr.reconfigure(line_buffering=True)
        self._address = address
        self._tcp_mode = tcp_mode
        self.server = Server(resources=[], module_service=ModuleRPCService(self))
        self._log_level = log_level

        module_name = os.environ.get("VIAM_MODULE_NAME")
        # this can happen if the user is running an old version of viam-server that doesn't set `VIAM_MODULE_NAME`
        if module_name is None:
            module_name = __name__
        self.logger = logging.getLogger(module_name)
        self._ready = True
        self._lock = Lock()

    async def _connect_to_parent(self):
        if NO_MODULE_PARENT:
            return
        if self.parent is None:
            if self._parent_address is None:
                raise ValueError("Parent address not found")
            self.parent = await RobotClient.at_address(
                self._parent_address,
                RobotClient.Options(
                    dial_options=DialOptions(disable_webrtc=True, insecure=True),
                    log_level=self._log_level,
                ),
            )
            self.logger.debug("Starting module logging")
            logging.setParent(self.parent)
            install_parent_send_exporter(self.parent)

    async def _get_resource(self, name: ResourceName) -> ResourceBase:
        await self._connect_to_parent()
        assert self.parent is not None
        await self.parent.refresh()
        if name.type == RESOURCE_TYPE_COMPONENT:
            return self.parent.get_component(name)
        elif name.type == RESOURCE_TYPE_SERVICE:
            return self.parent.get_service(name)
        raise ValueError("Dependency does not describe a component nor a service")

    async def _get_dependencies(self, dependencies: Sequence[str]) -> Mapping[ResourceName, ResourceBase]:
        names = [resource_name_from_string(dep) for dep in dependencies]
        deps: Mapping[ResourceName, ResourceBase] = {}
        skipped: Mapping[ResourceName, ResourceNotFoundError] = {}
        for rn in names:
            try:
                deps[rn] = await self._get_resource(rn)
            except ResourceNotFoundError as e:
                # viam-server lists a dependency that serves several APIs once per API. This module may have no client
                # for one of them (a custom API, say), and the resource does not need it to use the others.
                listed_under_another_api = any(other.name == rn.name and other != rn for other in names)
                if listed_under_another_api and not self._has_client_for(rn):
                    skipped[rn] = e
                    continue
                raise
        for rn, error in skipped.items():
            if not any(found.name == rn.name for found in deps):
                raise error
            self.logger.debug(f"Skipping dependency {rn.name} under {API.from_resource_name(rn)}: no client for that API")
        return deps

    def _has_client_for(self, name: ResourceName) -> bool:
        try:
            Registry.lookup_api(API.from_resource_name(name))
            return True
        except ResourceNotFoundError:
            return False

    async def start(self):
        """Start the module service and gRPC server"""
        try:
            if self._tcp_mode:
                host, port = _host_port_from_url(self._address)
                await self.server.serve(log_level=self._log_level, host=host, port=port)
            else:
                await self.server.serve(log_level=self._log_level, path=self._address)
        finally:
            await self.stop()

    async def stop(self):
        """Stop the module service and gRPC server"""
        self.logger.debug("Shutting down module")
        try:
            logging.shutdown()
            if self.parent is not None:
                await self.parent.close()
        except Exception as e:
            self.logger.error("Encountered error while shutting down module", exc_info=e)

    def set_ready(self, ready: bool):
        """Set the module's ready state. The module automatically sets to READY on load. Setting to False can be useful
        in instances where the module is not instantly ready (for example waiting on hardware)

        Args:
            ready (bool): Whether the module is ready
        """
        with self._lock:
            self._ready = ready

    def _validate_multi_api_declaration(self, model: Model):
        """Reject a model registered under several APIs without ``Registry.register_multi_api``.

        viam-server treats a model advertised under more than one API as one resource and asks for it to be built once,
        so the other APIs of a model registered separately would never be served.
        """
        registered = [key for key in Registry.REGISTERED_RESOURCE_CREATORS().keys() if key.partition("/")[2] == str(model)]
        if len(registered) > 1 and len(Registry.apis_for_model(model)) < 2:
            raise ValidationError(
                f"Model {model} is registered under multiple APIs but was not declared as one resource; "
                "serve one model under several APIs with Registry.register_multi_api"
            )

    async def _stop_resource(self, resource: ResourceBase):
        """Stop the resource. Each object behind a multi-API resource is stopped even if an earlier one fails;
        the first error is raised once all have been tried."""
        subs = resource.subresources if isinstance(resource, MultiAPIResource) else [resource]
        first_error: Optional[Exception] = None
        for sub in subs:
            if not isinstance(sub, Stoppable):
                continue
            try:
                if iscoroutinefunction(sub.stop):
                    await sub.stop()
                else:
                    sub.stop()
            except Exception as e:
                if first_error is None:
                    first_error = e
                else:
                    self.logger.error(f"Error while stopping {resource.name}", exc_info=e)
        if first_error is not None:
            raise first_error

    async def _close_rejected_resource(self, resource: object):
        """Close whatever a creator returned after it was rejected, without hiding the error that rejected it."""
        close = getattr(resource, "close", None)
        if not callable(close):
            return
        try:
            result = close()
            if isawaitable(result):
                await result
        except Exception as e:
            self.logger.warning("Could not close a resource that failed to be added", exc_info=e)

    async def add_resource(self, request: AddResourceRequest, *, deadline: Optional[Deadline] = None):
        dependencies = await self._get_dependencies(request.dependencies)
        config: ComponentConfig = request.config
        api = API.from_string(config.api)
        model = Model.from_string(config.model, ignore_errors=True)
        self._validate_multi_api_declaration(model)
        creator = Registry.lookup_resource_creator(api, model)
        resource = creator(config, dependencies)
        if deadline is not None and deadline.time_remaining() <= 0:
            raise TimeoutError("Deadline expired")

        # viam-server asks for a model serving several APIs once, under the API in its config. Build it once and serve
        # it under every API it was registered with.
        apis = Registry.apis_for_model(model)
        if len(apis) > 1:
            try:
                resource = to_multi_api_resource(resource, apis, config.name, model)
                # Everything the resource logs goes under its one name, whichever of its APIs' objects logs it.
                for sub in resource.subresources:
                    sub.logger = resource.logger
                update_log_level(resource.logger, config.log_configuration.level.upper())
                self.server.register(resource)
            except Exception:
                await self._close_rejected_resource(resource)
                raise
            return

        update_log_level(resource.logger, config.log_configuration.level.upper())
        self.server.register(resource)

    async def reconfigure_resource(self, request: ReconfigureResourceRequest):
        config: ComponentConfig = request.config
        api = API.from_string(config.api)
        name = config.name
        rn = ResourceName(namespace=api.namespace, type=api.resource_type, subtype=api.resource_subtype, name=name)
        resource = self.server.owner_of(rn)
        await self._stop_resource(resource)
        add_request = AddResourceRequest(config=request.config, dependencies=request.dependencies)
        await self.server.remove_resource(rn)
        await self.add_resource(add_request)

    async def remove_resource(self, request: RemoveResourceRequest):
        rn = resource_name_from_string(request.name)
        resource = self.server.owner_of(rn)
        try:
            await self._stop_resource(resource)
        except Exception as e:
            self.logger.warning(f"Could not remove resource named {resource.name}", exc_info=e)
        await self.server.remove_resource(rn)

    async def ready(self, request: ReadyRequest) -> ReadyResponse:
        # parent_address is the legacy "cleaned" path, which breaks on Windows drives other than C:
        self._parent_address = request.raw_parent_address or request.parent_address
        await self._connect_to_parent()

        svcname_to_models: Mapping[Tuple[str, API], List[Model]] = {}
        for api_model_str in Registry.REGISTERED_RESOURCE_CREATORS().keys():
            api_str, model_str = api_model_str.split("/")
            api = API.from_string(api_str)
            model = Model.from_string(model_str)

            registration = Registry.lookup_api(api)
            service = registration.rpc_service(self.server)
            service_name = _service_name(service)

            models = svcname_to_models.get((service_name, api), [])
            models.append(model)
            svcname_to_models[(service_name, api)] = models

        handlers: List[HandlerDefinition] = []
        for key, value in svcname_to_models.items():
            svc_name, api = key
            rpc_subtype = ResourceRPCSubtype(
                subtype=ResourceName(
                    namespace=api.namespace,
                    type=api.resource_type,
                    subtype=api.resource_subtype,
                    name="",
                ),
                proto_service=svc_name,
            )
            handler_def = HandlerDefinition(subtype=rpc_subtype, models=[str(model) for model in value])
            handlers.append(handler_def)

        return ReadyResponse(ready=self._ready, handlermap=HandlerMap(handlers=handlers))

    def add_model_from_registry(self, api: API, model: Model):
        """Add a pre-registered model to this Module"""

        # All we need to do is double check that the model has already been registered
        try:
            Registry.lookup_resource_creator(api, model)
        except ResourceNotFoundError:
            raise ValueError(f"Cannot add model because it has not been registered. API: {api}. Model: {model}")

    async def validate_config(self, request: ValidateConfigRequest) -> ValidateConfigResponse:
        config: ComponentConfig = request.config
        api = API.from_string(config.api)
        model = Model.from_string(config.model)
        validator = Registry.lookup_validator(api, model)
        try:
            # backwards compatibility. Support both ([], []) or [] with deprecation warning.
            # If user's validate returns [str], it will be treated as required dependencies only.
            # Incorect formats, e.g. int, will raise ValidationError.
            _validator_return_test = validator(config)
            if not (isinstance(_validator_return_test, tuple) and len(_validator_return_test) == 2):
                msg = f"Your validate function {validator.__name__} did not return \
                        type tuple[Sequence[str], Sequence[str]]. Got {_validator_return_test}."
                self.logger.warning(msg)
                if (isinstance(_validator_return_test, Iterable) and not isinstance(_validator_return_test, str)) and all(
                    isinstance(e, str)
                    for e in _validator_return_test  # type: ignore
                ):
                    self.logger.warning(
                        f"Detected deprecated validate function signature. \
                                        Treating all dependencies {_validator_return_test} as required dependencies. \
                                        Please update to new signature Tuple[Sequence[str], Sequence[str]] soon."
                    )
                    return ValidateConfigResponse(dependencies=_validator_return_test)
                else:
                    raise ValidationError(msg)

            dependencies, optional_dependencies = _validator_return_test
            return ValidateConfigResponse(dependencies=dependencies, optional_dependencies=optional_dependencies)
        except Exception as e:
            raise ValidationError(f"{type(Exception)}: {e}").grpc_error
