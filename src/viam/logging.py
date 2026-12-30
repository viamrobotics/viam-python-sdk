import asyncio
import logging
import sys
from copy import copy
from datetime import datetime
from logging import DEBUG, ERROR, FATAL, INFO, WARN, WARNING  # noqa: F401
from threading import Lock, Thread, current_thread
from typing import TYPE_CHECKING, Dict, Iterable, List, Optional, Tuple, Union

if TYPE_CHECKING:
    from .proto.robot import LogRequest
    from .robot.client import RobotClient
    from .rpc.dial import ViamChannel


LOG_LEVEL = INFO
LOGGERS: Dict[str, logging.Logger] = {}
_MODULE_PARENT: Optional["RobotClient"] = None
# A log call blocks its caller for up to this long, which can be the module's whole event loop
_SEND_TIMEOUT_SEC = 1


class _SingletonEventLoopThread:
    """Sends logs to the module's parent over its own connection.

    The parent ``RobotClient``'s channel belongs to another event loop, and asyncio transports are not thread-safe.
    """

    _instance = None
    _lock = Lock()
    _loop: asyncio.AbstractEventLoop
    _thread: Thread
    _dial_lock: asyncio.Lock
    _channel: Optional["ViamChannel"] = None

    def __new__(cls):
        # Ensure singleton precondition
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(_SingletonEventLoopThread, cls).__new__(cls)
                    cls._instance._loop = asyncio.new_event_loop()
                    cls._instance._dial_lock = asyncio.Lock()
                    cls._instance._thread = Thread(target=cls._instance._run)
                    cls._instance._thread.start()
        return cls._instance

    def _run(self):
        asyncio.set_event_loop(self._loop)
        try:
            self._loop.run_forever()
            self._loop.run_until_complete(self._finish())
        finally:
            self._loop.close()

    async def _finish(self):
        sends = asyncio.all_tasks() - {asyncio.current_task()}
        if sends:
            await asyncio.wait(sends, timeout=_SEND_TIMEOUT_SEC)
        if self._channel is not None:
            self._channel.close()

    def stop(self):
        if self._thread.is_alive():
            self._loop.call_soon_threadsafe(self._loop.stop)
            self._thread.join()

    def can_send(self) -> bool:
        """False on the sending thread, which cannot wait on itself, after ``stop()``, and in a forked child."""
        return self._thread.is_alive() and current_thread() is not self._thread

    def send(self, parent: "RobotClient", request: "LogRequest"):
        """Block until ``parent`` accepts the log. Raises if it does not do so within ``_SEND_TIMEOUT_SEC``."""
        send = self._send(parent, request)
        try:
            future = asyncio.run_coroutine_threadsafe(send, self._loop)
        except RuntimeError:
            send.close()
            raise
        try:
            future.result(_SEND_TIMEOUT_SEC)
        finally:
            future.cancel()

    async def _send(self, parent: "RobotClient", request: "LogRequest"):
        from .proto.robot import RobotServiceStub
        from .rpc.dial import _dial_inner

        async with self._dial_lock:
            if self._channel is None:
                self._channel = await _dial_inner(parent._address, parent._options.dial_options)
        await RobotServiceStub(self._channel.channel).Log(request)


class _ModuleHandler(logging.Handler):
    """Sends logs to the module's parent, or to stdout/stderr when the parent does not accept them."""

    _parent: "RobotClient"
    _worker: _SingletonEventLoopThread

    def __init__(self, parent: "RobotClient"):
        super().__init__()
        self._parent = parent
        self._stdout, self._stderr = _console_handlers()
        self._worker = _SingletonEventLoopThread()

    def handle(self, record: logging.LogRecord) -> bool:
        # Checked before taking this handler's lock, because a send that is waiting on the worker holds it
        if self._worker.can_send():
            return super().handle(record)
        self._log_to_console(record)
        return True

    def emit(self, record: logging.LogRecord):
        assert isinstance(record, logging.LogRecord)
        # Fully qualified name of form "{API triplet}/{name}", e.g. "rdk:component:arm/myarm"
        name = record.name.replace(".", "/")
        message = f"{record.filename}:{record.lineno}\t{record.getMessage()}"
        stack = f"exc_info: {record.exc_info}, exc_text: {record.exc_text}, stack_info: {record.stack_info}"
        time = datetime.fromtimestamp(record.created)

        try:
            self._worker.send(self._parent, self._parent._log_request(name, record.levelname, time, message, stack))
        except Exception:
            self._log_to_console(record)

    def _log_to_console(self, record: logging.LogRecord):
        # Handler.handle skips the level check, which the record has already passed on its own logger
        (self._stderr if record.levelno >= ERROR else self._stdout).handle(record)

    def close(self):
        self._worker.stop()
        super().close()


class _ColorFormatter(logging.Formatter):
    MAPPING = {
        "DEBUG": 37,  # white
        "INFO": 36,  # cyan
        "WARNING": 33,  # yellow
        "ERROR": 31,  # red
        "CRITICAL": 41,  # white on red bg
    }

    def __init__(self, pattern):
        logging.Formatter.__init__(self, pattern)

    def format(self, record):
        colored_record = copy(record)
        levelname = colored_record.levelname
        seq = self.MAPPING.get(levelname, 37)  # default white
        colored_levelname = f"\x1b[33;{seq}m{levelname}\x1b[0m"
        colored_record.levelname = colored_levelname
        return super().format(colored_record)


def getLogger(name: str) -> logging.Logger:
    logger = LOGGERS.get(name)
    if logger:
        return logger

    logger = logging.getLogger(name)
    logger.setLevel(LOG_LEVEL)

    addHandlers(logger)

    LOGGERS[name] = logger
    return logger


def addHandlers(logger: logging.Logger, use_default_handlers=False):
    _addHandlers([logger], use_default_handlers)


def update_log_level(logger: logging.Logger, level: Union[int, str]):
    if level == "":
        level = LOG_LEVEL
    logger.setLevel(level)
    for handler in logger.handlers:
        handler.setLevel(level)


def _console_handlers() -> Tuple[logging.Handler, logging.Handler]:
    format = _ColorFormatter("%(asctime)s\t\t" + "%(levelname)s\t" + "%(name)s (%(filename)s:%(lineno)d)\t" + "%(message)s\t")

    std_handler = logging.StreamHandler(stream=sys.stdout)
    std_handler.setFormatter(format)
    # filter out logs at error level or above
    std_handler.setLevel(LOG_LEVEL)
    std_handler.addFilter(filter=lambda record: record.levelno < ERROR)

    err_handler = logging.StreamHandler(stream=sys.stderr)
    err_handler.setFormatter(format)
    # filter out logs below error level
    err_handler.setLevel(max(ERROR, LOG_LEVEL))

    return std_handler, err_handler


def _addHandlers(loggers: Iterable[logging.Logger], use_default_handlers=False):
    std_handler, err_handler = _console_handlers()
    handlers: List[logging.Handler] = []

    if _MODULE_PARENT is not None and not use_default_handlers:
        mod_handler = _ModuleHandler(_MODULE_PARENT)
        mod_handler.setLevel(LOG_LEVEL)
        handlers = [mod_handler]
    else:
        handlers = [std_handler, err_handler]

    for logger in loggers:
        logger.handlers.clear()
        if "viam.sessions_client" in LOGGERS and LOGGERS["viam.sessions_client"] == logger:
            logger.addHandler(std_handler)
            logger.addHandler(err_handler)
        else:
            for h in handlers:
                logger.addHandler(h)


def setParent(parent: "RobotClient"):
    global _MODULE_PARENT
    _MODULE_PARENT = parent
    _addHandlers(LOGGERS.values())


def setLevel(level: int):
    global LOG_LEVEL
    LOG_LEVEL = level
    for logger in LOGGERS.values():
        logger.setLevel(LOG_LEVEL)
    _addHandlers(LOGGERS.values())


def silence():
    setLevel(FATAL + 1)


def shutdown():
    logging.shutdown()
