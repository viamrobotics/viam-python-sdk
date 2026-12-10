import abc
import typing
import grpclib.const
import grpclib.client
import grpclib.exceptions
if typing.TYPE_CHECKING:
    import grpclib.server
from .... import common
import google.api.annotations_pb2
import google.protobuf.struct_pb2
import google.protobuf.timestamp_pb2
from .... import service

class TaskServiceBase(abc.ABC):

    @abc.abstractmethod
    async def Run(self, stream: 'grpclib.server.Stream[service.task.v1.task_pb2.RunRequest, service.task.v1.task_pb2.RunResponse]') -> None:
        pass

    @abc.abstractmethod
    async def Stop(self, stream: 'grpclib.server.Stream[service.task.v1.task_pb2.StopRequest, service.task.v1.task_pb2.StopResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetTaskStatus(self, stream: 'grpclib.server.Stream[service.task.v1.task_pb2.GetTaskStatusRequest, service.task.v1.task_pb2.GetTaskStatusResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        pass

    @abc.abstractmethod
    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        pass

    def __mapping__(self) -> typing.Dict[str, grpclib.const.Handler]:
        return {'/viam.service.task.v1.TaskService/Run': grpclib.const.Handler(self.Run, grpclib.const.Cardinality.UNARY_UNARY, service.task.v1.task_pb2.RunRequest, service.task.v1.task_pb2.RunResponse), '/viam.service.task.v1.TaskService/Stop': grpclib.const.Handler(self.Stop, grpclib.const.Cardinality.UNARY_UNARY, service.task.v1.task_pb2.StopRequest, service.task.v1.task_pb2.StopResponse), '/viam.service.task.v1.TaskService/GetTaskStatus': grpclib.const.Handler(self.GetTaskStatus, grpclib.const.Cardinality.UNARY_UNARY, service.task.v1.task_pb2.GetTaskStatusRequest, service.task.v1.task_pb2.GetTaskStatusResponse), '/viam.service.task.v1.TaskService/GetStatus': grpclib.const.Handler(self.GetStatus, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse), '/viam.service.task.v1.TaskService/DoCommand': grpclib.const.Handler(self.DoCommand, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse)}

class UnimplementedTaskServiceBase(TaskServiceBase):

    async def Run(self, stream: 'grpclib.server.Stream[service.task.v1.task_pb2.RunRequest, service.task.v1.task_pb2.RunResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def Stop(self, stream: 'grpclib.server.Stream[service.task.v1.task_pb2.StopRequest, service.task.v1.task_pb2.StopResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetTaskStatus(self, stream: 'grpclib.server.Stream[service.task.v1.task_pb2.GetTaskStatusRequest, service.task.v1.task_pb2.GetTaskStatusResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

class TaskServiceStub:

    def __init__(self, channel: grpclib.client.Channel) -> None:
        self.Run = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.task.v1.TaskService/Run', service.task.v1.task_pb2.RunRequest, service.task.v1.task_pb2.RunResponse)
        self.Stop = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.task.v1.TaskService/Stop', service.task.v1.task_pb2.StopRequest, service.task.v1.task_pb2.StopResponse)
        self.GetTaskStatus = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.task.v1.TaskService/GetTaskStatus', service.task.v1.task_pb2.GetTaskStatusRequest, service.task.v1.task_pb2.GetTaskStatusResponse)
        self.GetStatus = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.task.v1.TaskService/GetStatus', common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse)
        self.DoCommand = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.task.v1.TaskService/DoCommand', common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse)