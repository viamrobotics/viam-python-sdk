import sys
import weakref
from typing import TYPE_CHECKING, Callable, List, Optional

from grpclib import GRPCError, Status
from grpclib._typing import IServable
from grpclib.const import Handler
from grpclib.events import RecvRequest, listen
from grpclib.protocol import H2Protocol
from grpclib.reflection.service import ServerReflection
from grpclib.server import Server as GRPCServer
from grpclib.server import Stream
from grpclib.utils import graceful_exit

from viam import logging
from viam.errors import ViamGRPCError
from viam.resource.base import ResourceBase
from viam.resource.manager import ResourceManager
from viam.resource.registry import Registry
from viam.resource.rpc_service_base import ResourceRPCServiceBase
from viam.robot.service import RobotService
from viam.rpc.tracing import start_server_span

from .signaling import SignalingService

if TYPE_CHECKING:
    from viam.module.service import ModuleRPCService

LOGGER = logging.getLogger(__name__)


class _GRPCServer(GRPCServer):
    """A grpclib server that also drops open client connections on close.

    Since Python 3.12, asyncio's ``Server.wait_closed()`` waits for every accepted connection to close, not just the
    listener. viam-server keeps its connection to a module open until after the module has exited (or been killed),
    so without this a module ignores SIGTERM until it is SIGKILLed.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._protocols: "weakref.WeakSet[H2Protocol]" = weakref.WeakSet()

    def _protocol_factory(self) -> H2Protocol:
        protocol = super()._protocol_factory()
        self._protocols.add(protocol)
        return protocol

    def close(self) -> None:
        super().close()
        for protocol in self._protocols:
            if hasattr(protocol, "connection"):
                protocol.connection.close()


class Server(ResourceManager):
    """
    gRPC Server
    """

    def __init__(self, resources: List[ResourceBase], *, module_service: Optional["ModuleRPCService"] = None):
        """
        Initialize the Server with a list of resources
        to be managed.

        Args:
            resources (List[ComponentBase]): List of resources to be managed
        """
        super().__init__(resources)

        services = [SignalingService(), RobotService(manager=self)]
        for registration in Registry.REGISTERED_APIS().values():
            if issubclass(registration.rpc_service, ResourceRPCServiceBase):
                services.append(registration.rpc_service(manager=self))
            else:
                services.append(registration.rpc_service())

        if module_service is not None:
            services.append(module_service)
        services = ServerReflection.extend(services)
        services = _patch_mappings(services)

        self._server = _GRPCServer(services)

    async def _grpc_recvrequest_handler(self, event: RecvRequest):
        host = None
        port = None
        address = event.peer.addr()
        if address:
            host = address[0]
            port = address[1]
        method_func = event.method_func
        method_name = event.method_name

        async def log_resource_name(stream: Stream):
            recv_msg = stream.recv_message

            async def rcv_and_log_msg():
                msg = await recv_msg()
                log_msg = f"[gRPC] Received message from {host or 'xxxx'}:{port or 'xxxx'} - {method_name}"
                if msg and hasattr(msg, "name"):
                    log_msg += f" for resource named: {msg.name}"
                LOGGER.debug(log_msg)
                return msg

            stream.recv_message = rcv_and_log_msg
            with start_server_span(method_name, stream.metadata or {}):
                try:
                    return await method_func(stream)
                finally:
                    LOGGER.debug(f"[gRPC] Finished call from {host or 'xxxx'}:{port or 'xxxx'} - {method_name}")

        event.method_func = log_resource_name

    async def _serve(
        self,
        host: Optional[str] = "localhost",
        port: Optional[int] = 9090,
        log_level: Optional[int] = logging.INFO,
        *,
        path: Optional[str] = None,
    ):
        if path:
            await self._server.start(path=path)
            LOGGER.info(f"Serving on {path}")
        else:
            await self._server.start(host, port)
            LOGGER.info(f"Serving on {host}:{port}")
        await self._server.wait_closed()
        await self.close()
        LOGGER.debug("gRPC server closed")

    async def serve(
        self,
        host: Optional[str] = "localhost",
        port: Optional[int] = 9090,
        log_level: Optional[int] = logging.INFO,
        *,
        path: Optional[str] = None,
    ):
        """
        Server the gRPC server on the provided host and port

        Args:
            host (Optional[str], optional): Desired hostname of the server. Defaults to "localhost".
            port (Optional[int], optional): Desired port of the server. Defaults to 9090.
            log_level (Optional[int], optional): The minimum log level. To not receive any logs, set to None. Defaults to logging.INFO.
            path (Optional[str], optional): UNIX socket path. Takes precedence over `host` and `port` if set. Defaults to None.
        """
        if log_level is None:
            logging.silence()
        else:
            logging.setLevel(log_level)
        listen(self._server, RecvRequest, self._grpc_recvrequest_handler)

        if sys.platform != "win32":
            with graceful_exit([self._server]):
                await self._serve(host=host, port=port, log_level=log_level, path=path)
        else:
            await self._serve(host=host, port=port, log_level=log_level, path=path)

    @classmethod
    async def create_and_serve(
        cls,
        components: List[ResourceBase],
        host: Optional[str] = "localhost",
        port: Optional[int] = 9090,
        log_level: int = logging.INFO,
        *,
        path: Optional[str] = None,
    ):
        """
        Convenience method to create and start the server.

        Args:
            components (List[ComponentBase]): List of components to manage
            host (str, optional): Desired hostname. Defaults to "localhost".
            port (int, optional): Desired port. Defaults to 9090.
            log_level(int, optional): The minimum log level.
                To not receive any logs, set to None.
                Defaults to logging.INFO
            path (Optional[str], optional): UNIX socket path. Takes precedence over `host` and `port` if set. Defaults to None.
        """
        server = cls(components)
        await server.serve(host, port, log_level, path=path)


def _grpc_error_wrapper(func: Callable):
    """
    Wrap a function so that any exceptions get raised as GRPCErrors to the client.

    Args:
        func (Callable): The function that should be wrapped

    Returns:
        The method that is now wrapped to raise GRPCErrors
    """

    async def interceptor(*args, **kwargs):
        try:
            new_func = await func(*args, **kwargs)
            return new_func
        except GRPCError:
            raise
        except ViamGRPCError as e:
            raise e.grpc_error
        except Exception as e:
            tb = e.__traceback__
            file_name = None
            func_name = None
            line_num = None
            # only print the last entry in the stacktrace - not perfect but gives users a starting point
            while tb is not None:
                file_name = tb.tb_frame.f_code.co_filename
                func_name = tb.tb_frame.f_code.co_name
                line_num = tb.tb_lineno
                tb = tb.tb_next
            raise GRPCError(Status.UNKNOWN, f"{e.__class__.__name__} - {e} - {file_name=} {func_name=} {line_num=}")

    return interceptor


def _patch_mappings(services: List[IServable]) -> List[IServable]:
    """Replace the methods of all given services with a wrapped method that has error handling

    Args:
        services (List[IServable]): The services that should be patched

    Returns:
        services (List[IServable]): The patched services with new mapping functions
    """
    for service in services:

        def patch_mapping():
            mapping = service.__mapping__()
            new_mapping = {}
            for method, handler in mapping.items():
                new_method = _grpc_error_wrapper(handler[0])
                new_mapping[method] = Handler(new_method, *handler[1:])

            return lambda: new_mapping

        service.__mapping__ = patch_mapping()
    return services
