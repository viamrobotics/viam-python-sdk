import asyncio
import socket
import subprocess
import sys
from threading import Thread
from typing import Any, Dict, List, Optional
from unittest import mock

import pytest
from grpclib import GRPCError, Status
from grpclib.server import Server, Stream

from viam import logging
from viam.proto.robot import LogRequest, LogResponse, ResourceNamesRequest, ResourceNamesResponse
from viam.robot.client import RobotClient
from viam.rpc.dial import DialOptions

from .mocks.robot import MockRobot

CRASHING_MODULE = """
import asyncio, os, sys
from viam import logging
from viam.robot.client import RobotClient
from viam.rpc.dial import DialOptions

async def main():
    options = RobotClient.Options(dial_options=DialOptions(disable_webrtc=True, insecure=True))
    logging.setParent(await RobotClient.at_address(sys.argv[1], options))
    logging.getLogger("crashing_module").info("last words")
    os._exit(42)

asyncio.run(main())
"""


class Parent(MockRobot):
    """A module's parent. It serves from its own thread because a log call blocks the event loop it is made on."""

    def __init__(self):
        super().__init__()
        self.logs: List[str] = []
        self.peers: Dict[str, Any] = {}
        self.failure: Optional[str] = None
        self._loop = asyncio.new_event_loop()
        self._thread = Thread(target=self._loop.run_forever, daemon=True)
        self._thread.start()
        # asyncio only sets TCP_NODELAY when the protocol is explicit, and without it each log takes 40ms on Linux
        sock = socket.socket(proto=socket.IPPROTO_TCP)
        sock.bind(("127.0.0.1", 0))
        self.address = f"127.0.0.1:{sock.getsockname()[1]}"
        asyncio.run_coroutine_threadsafe(self._serve(sock), self._loop).result(timeout=10)

    async def _serve(self, sock: socket.socket):
        self._server = Server([self])
        await self._server.start(sock=sock)

    async def _close(self):
        self._server.close()

    def close(self):
        asyncio.run_coroutine_threadsafe(self._close(), self._loop).result(timeout=10)

    def stop(self):
        self.close()
        self._loop.call_soon_threadsafe(self._loop.stop)
        self._thread.join()
        self._loop.close()

    async def ResourceNames(self, stream: Stream[ResourceNamesRequest, ResourceNamesResponse]) -> None:
        await stream.recv_message()
        self.peers["ResourceNames"] = stream.peer.addr()
        await stream.send_message(ResourceNamesResponse())

    async def Log(self, stream: Stream[LogRequest, LogResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.peers["Log"] = stream.peer.addr()
        if self.failure == "rejects":
            raise GRPCError(Status.RESOURCE_EXHAUSTED)
        if self.failure == "hangs":
            await asyncio.sleep(60)
        self.logs.append(request.logs[0].message.split("\t")[-1])
        await stream.send_message(LogResponse())


@pytest.fixture
def parent():
    parent = Parent()
    yield parent
    parent.stop()


@pytest.fixture
async def client(parent: Parent):
    with (
        mock.patch.object(logging, "LOGGERS", {}),
        mock.patch.object(logging, "LOG_LEVEL", logging.INFO),
        mock.patch.object(logging, "_MODULE_PARENT", None),
        mock.patch.object(logging._SingletonEventLoopThread, "_instance", None),
    ):
        options = RobotClient.Options(dial_options=DialOptions(disable_webrtc=True, insecure=True))
        client = await RobotClient.at_address(parent.address, options)
        logging.setParent(client)
        yield client
        logging._SingletonEventLoopThread().stop()
        await client.close()


async def test_log_call_returns_after_the_parent_has_the_log(client: RobotClient, parent: Parent):
    logging.getLogger("test_logging").info("hello")
    assert parent.logs == ["hello"]


async def test_log_survives_an_immediate_exit(parent: Parent):
    process = await asyncio.to_thread(subprocess.run, [sys.executable, "-c", CRASHING_MODULE, parent.address], timeout=60)
    assert process.returncode == 42
    assert parent.logs == ["last words"]


async def test_logs_have_their_own_connection(client: RobotClient, parent: Parent):
    logging.getLogger("test_logging").info("hello")
    assert parent.peers["Log"] != parent.peers["ResourceNames"]


@pytest.fixture
def frequent_thread_switches():
    interval = sys.getswitchinterval()
    sys.setswitchinterval(1e-6)
    yield
    sys.setswitchinterval(interval)


async def test_logging_does_not_disturb_other_calls(client: RobotClient, parent: Parent, frequent_thread_switches):
    loop = asyncio.get_running_loop()
    if sys.platform == "win32":
        assert isinstance(loop, asyncio.ProactorEventLoop), "modules on Windows run ProactorEventLoop"
    errors: List[Dict[str, Any]] = []
    loop.set_exception_handler(lambda _, context: errors.append(context))
    logger = logging.getLogger("test_logging")

    def log_many():
        for i in range(100):
            logger.info(f"log {i}")

    async def call_until_logged():
        while len(parent.logs) < 400:
            await asyncio.gather(*(client.refresh() for _ in range(10)))

    try:
        await asyncio.wait_for(asyncio.gather(call_until_logged(), *(asyncio.to_thread(log_many) for _ in range(4))), timeout=30)
    finally:
        assert errors == []


@pytest.mark.parametrize("failure", ["rejects", "hangs", "is unreachable"])
async def test_log_goes_to_the_console_when_the_parent(failure: str, client: RobotClient, parent: Parent, capsys):
    parent.failure = failure
    if failure == "is unreachable":
        parent.close()
    logger = logging.getLogger("test_logging")

    logger.info("some info")
    logger.error("some error")

    out, err = capsys.readouterr()
    assert "some info" in out
    assert "some error" not in out
    assert "some error" in err
    assert parent.logs == []


async def test_log_goes_to_the_console_after_shutdown(client: RobotClient, parent: Parent, capsys):
    logger = logging.getLogger("test_logging")
    logging.update_log_level(logger, "DEBUG")
    logger.handlers[0].close()

    logger.debug("more verbose than the global level")

    assert "more verbose than the global level" in capsys.readouterr().out
    assert parent.logs == []


async def test_log_from_the_sending_thread_goes_to_the_console(client: RobotClient, parent: Parent, capsys):
    logger = logging.getLogger("test_logging")
    worker = logging._SingletonEventLoopThread()

    worker._loop.call_soon_threadsafe(logger.info, "from the sending thread")
    worker.stop()

    assert "from the sending thread" in capsys.readouterr().out
    assert parent.logs == []
