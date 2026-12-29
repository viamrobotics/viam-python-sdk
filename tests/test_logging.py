import asyncio
import logging as pylogging
import threading
from typing import List, Tuple
from unittest import mock

import pytest

from viam import logging


class FakeParent:
    """Stands in for the parent ``RobotClient``, recording which loop and thread each log is sent from."""

    def __init__(self):
        self.sent: List[Tuple[str, asyncio.AbstractEventLoop, threading.Thread]] = []

    async def log(self, name, level, time, message, stack):
        self.sent.append((message.split("\t")[-1], asyncio.get_running_loop(), threading.current_thread()))


@pytest.fixture
def restore_logging():
    with (
        mock.patch.object(logging, "LOGGERS", {}),
        mock.patch.object(logging, "_MODULE_PARENT", None),
        mock.patch.object(logging, "_MODULE_PARENT_LOOP", None),
    ):
        yield


async def _wait_for(parent: FakeParent, count: int):
    async def poll():
        while len(parent.sent) < count:
            await asyncio.sleep(0.01)

    await asyncio.wait_for(poll(), timeout=5)


async def test_logs_are_sent_on_the_loop_that_owns_the_parent(restore_logging):
    parent = FakeParent()
    logger = logging.getLogger("test_logging_owning_loop")
    logging.setParent(parent)  # pyright: ignore [reportArgumentType]

    logger.info("from loop")
    await asyncio.to_thread(logger.info, "from thread")
    await _wait_for(parent, 2)

    assert {message for message, _, _ in parent.sent} == {"from loop", "from thread"}
    assert all(loop is asyncio.get_running_loop() for _, loop, _ in parent.sent)
    assert all(thread is threading.current_thread() for _, _, thread in parent.sent)


async def test_logger_created_off_loop_uses_the_parent_loop(restore_logging):
    parent = FakeParent()
    logging.setParent(parent)  # pyright: ignore [reportArgumentType]

    def create_and_log():
        logging.getLogger("test_logging_off_loop").info("hello")

    await asyncio.to_thread(create_and_log)
    await _wait_for(parent, 1)

    assert parent.sent[0][1] is asyncio.get_running_loop()


async def test_closed_handler_does_not_use_the_parent():
    parent = FakeParent()
    handler = logging._ModuleHandler(parent, asyncio.get_running_loop())  # pyright: ignore [reportArgumentType]
    handler.close()

    record = pylogging.LogRecord("name", logging.INFO, __file__, 1, "after close", None, None)
    with mock.patch.object(handler._logger, "handle") as handle:
        handler.emit(record)
    await asyncio.sleep(0.05)

    handle.assert_called_once_with(record)
    assert parent.sent == []


def test_falls_back_when_the_parent_loop_is_closed():
    loop = asyncio.new_event_loop()
    loop.close()
    parent = FakeParent()
    handler = logging._ModuleHandler(parent, loop)  # pyright: ignore [reportArgumentType]

    record = pylogging.LogRecord("name", logging.INFO, __file__, 1, "loop closed", None, None)
    with mock.patch.object(handler._logger, "error") as error, mock.patch.object(handler._logger, "log") as log:
        handler.emit(record)

    error.assert_called_once()
    log.assert_called_once()
    assert parent.sent == []
