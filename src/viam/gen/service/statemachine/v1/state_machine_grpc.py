import abc
import typing
import grpclib.const
import grpclib.client
import grpclib.exceptions
if typing.TYPE_CHECKING:
    import grpclib.server
from .... import common
import google.api.annotations_pb2
import google.protobuf.duration_pb2
import google.protobuf.struct_pb2
import google.protobuf.timestamp_pb2
from .... import service

class StateMachineServiceBase(abc.ABC):

    @abc.abstractmethod
    async def GetState(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.GetStateRequest, service.statemachine.v1.state_machine_pb2.GetStateResponse]') -> None:
        pass

    @abc.abstractmethod
    async def SendEvent(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.SendEventRequest, service.statemachine.v1.state_machine_pb2.SendEventResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetHistory(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.GetHistoryRequest, service.statemachine.v1.state_machine_pb2.GetHistoryResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetDefinition(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.GetDefinitionRequest, service.statemachine.v1.state_machine_pb2.GetDefinitionResponse]') -> None:
        pass

    @abc.abstractmethod
    async def Stop(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.StopRequest, service.statemachine.v1.state_machine_pb2.StopResponse]') -> None:
        pass

    @abc.abstractmethod
    async def Reset(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.ResetRequest, service.statemachine.v1.state_machine_pb2.ResetResponse]') -> None:
        pass

    @abc.abstractmethod
    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        pass

    def __mapping__(self) -> typing.Dict[str, grpclib.const.Handler]:
        return {'/viam.service.statemachine.v1.StateMachineService/GetState': grpclib.const.Handler(self.GetState, grpclib.const.Cardinality.UNARY_UNARY, service.statemachine.v1.state_machine_pb2.GetStateRequest, service.statemachine.v1.state_machine_pb2.GetStateResponse), '/viam.service.statemachine.v1.StateMachineService/SendEvent': grpclib.const.Handler(self.SendEvent, grpclib.const.Cardinality.UNARY_UNARY, service.statemachine.v1.state_machine_pb2.SendEventRequest, service.statemachine.v1.state_machine_pb2.SendEventResponse), '/viam.service.statemachine.v1.StateMachineService/GetHistory': grpclib.const.Handler(self.GetHistory, grpclib.const.Cardinality.UNARY_UNARY, service.statemachine.v1.state_machine_pb2.GetHistoryRequest, service.statemachine.v1.state_machine_pb2.GetHistoryResponse), '/viam.service.statemachine.v1.StateMachineService/GetDefinition': grpclib.const.Handler(self.GetDefinition, grpclib.const.Cardinality.UNARY_UNARY, service.statemachine.v1.state_machine_pb2.GetDefinitionRequest, service.statemachine.v1.state_machine_pb2.GetDefinitionResponse), '/viam.service.statemachine.v1.StateMachineService/Stop': grpclib.const.Handler(self.Stop, grpclib.const.Cardinality.UNARY_UNARY, service.statemachine.v1.state_machine_pb2.StopRequest, service.statemachine.v1.state_machine_pb2.StopResponse), '/viam.service.statemachine.v1.StateMachineService/Reset': grpclib.const.Handler(self.Reset, grpclib.const.Cardinality.UNARY_UNARY, service.statemachine.v1.state_machine_pb2.ResetRequest, service.statemachine.v1.state_machine_pb2.ResetResponse), '/viam.service.statemachine.v1.StateMachineService/DoCommand': grpclib.const.Handler(self.DoCommand, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse), '/viam.service.statemachine.v1.StateMachineService/GetStatus': grpclib.const.Handler(self.GetStatus, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse)}

class UnimplementedStateMachineServiceBase(StateMachineServiceBase):

    async def GetState(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.GetStateRequest, service.statemachine.v1.state_machine_pb2.GetStateResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def SendEvent(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.SendEventRequest, service.statemachine.v1.state_machine_pb2.SendEventResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetHistory(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.GetHistoryRequest, service.statemachine.v1.state_machine_pb2.GetHistoryResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetDefinition(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.GetDefinitionRequest, service.statemachine.v1.state_machine_pb2.GetDefinitionResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def Stop(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.StopRequest, service.statemachine.v1.state_machine_pb2.StopResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def Reset(self, stream: 'grpclib.server.Stream[service.statemachine.v1.state_machine_pb2.ResetRequest, service.statemachine.v1.state_machine_pb2.ResetResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

class StateMachineServiceStub:

    def __init__(self, channel: grpclib.client.Channel) -> None:
        self.GetState = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/GetState', service.statemachine.v1.state_machine_pb2.GetStateRequest, service.statemachine.v1.state_machine_pb2.GetStateResponse)
        self.SendEvent = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/SendEvent', service.statemachine.v1.state_machine_pb2.SendEventRequest, service.statemachine.v1.state_machine_pb2.SendEventResponse)
        self.GetHistory = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/GetHistory', service.statemachine.v1.state_machine_pb2.GetHistoryRequest, service.statemachine.v1.state_machine_pb2.GetHistoryResponse)
        self.GetDefinition = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/GetDefinition', service.statemachine.v1.state_machine_pb2.GetDefinitionRequest, service.statemachine.v1.state_machine_pb2.GetDefinitionResponse)
        self.Stop = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/Stop', service.statemachine.v1.state_machine_pb2.StopRequest, service.statemachine.v1.state_machine_pb2.StopResponse)
        self.Reset = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/Reset', service.statemachine.v1.state_machine_pb2.ResetRequest, service.statemachine.v1.state_machine_pb2.ResetResponse)
        self.DoCommand = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/DoCommand', common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse)
        self.GetStatus = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.statemachine.v1.StateMachineService/GetStatus', common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse)