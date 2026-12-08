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
from .... import component

class JointGroupServiceBase(abc.ABC):

    @abc.abstractmethod
    async def GetJointPositions(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.GetJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.GetJointPositionsResponse]') -> None:
        pass

    @abc.abstractmethod
    async def MoveToJointPositions(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsResponse]') -> None:
        pass

    @abc.abstractmethod
    async def MoveThroughJointPositions(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsResponse]') -> None:
        pass

    @abc.abstractmethod
    async def MoveThroughJointPositionsStreamed(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedResponse]') -> None:
        pass

    @abc.abstractmethod
    async def Stop(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.StopRequest, component.jointgroup.v1.joint_group_pb2.StopResponse]') -> None:
        pass

    @abc.abstractmethod
    async def IsMoving(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.IsMovingRequest, component.jointgroup.v1.joint_group_pb2.IsMovingResponse]') -> None:
        pass

    @abc.abstractmethod
    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetKinematics(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetKinematicsRequest, common.v1.common_pb2.GetKinematicsResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetGeometries(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetGeometriesRequest, common.v1.common_pb2.GetGeometriesResponse]') -> None:
        pass

    @abc.abstractmethod
    async def Get3DModels(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.Get3DModelsRequest, common.v1.common_pb2.Get3DModelsResponse]') -> None:
        pass

    def __mapping__(self) -> typing.Dict[str, grpclib.const.Handler]:
        return {'/viam.component.jointgroup.v1.JointGroupService/GetJointPositions': grpclib.const.Handler(self.GetJointPositions, grpclib.const.Cardinality.UNARY_UNARY, component.jointgroup.v1.joint_group_pb2.GetJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.GetJointPositionsResponse), '/viam.component.jointgroup.v1.JointGroupService/MoveToJointPositions': grpclib.const.Handler(self.MoveToJointPositions, grpclib.const.Cardinality.UNARY_UNARY, component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsResponse), '/viam.component.jointgroup.v1.JointGroupService/MoveThroughJointPositions': grpclib.const.Handler(self.MoveThroughJointPositions, grpclib.const.Cardinality.UNARY_UNARY, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsResponse), '/viam.component.jointgroup.v1.JointGroupService/MoveThroughJointPositionsStreamed': grpclib.const.Handler(self.MoveThroughJointPositionsStreamed, grpclib.const.Cardinality.STREAM_STREAM, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedResponse), '/viam.component.jointgroup.v1.JointGroupService/Stop': grpclib.const.Handler(self.Stop, grpclib.const.Cardinality.UNARY_UNARY, component.jointgroup.v1.joint_group_pb2.StopRequest, component.jointgroup.v1.joint_group_pb2.StopResponse), '/viam.component.jointgroup.v1.JointGroupService/IsMoving': grpclib.const.Handler(self.IsMoving, grpclib.const.Cardinality.UNARY_UNARY, component.jointgroup.v1.joint_group_pb2.IsMovingRequest, component.jointgroup.v1.joint_group_pb2.IsMovingResponse), '/viam.component.jointgroup.v1.JointGroupService/DoCommand': grpclib.const.Handler(self.DoCommand, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse), '/viam.component.jointgroup.v1.JointGroupService/GetStatus': grpclib.const.Handler(self.GetStatus, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse), '/viam.component.jointgroup.v1.JointGroupService/GetKinematics': grpclib.const.Handler(self.GetKinematics, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.GetKinematicsRequest, common.v1.common_pb2.GetKinematicsResponse), '/viam.component.jointgroup.v1.JointGroupService/GetGeometries': grpclib.const.Handler(self.GetGeometries, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.GetGeometriesRequest, common.v1.common_pb2.GetGeometriesResponse), '/viam.component.jointgroup.v1.JointGroupService/Get3DModels': grpclib.const.Handler(self.Get3DModels, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.Get3DModelsRequest, common.v1.common_pb2.Get3DModelsResponse)}

class UnimplementedJointGroupServiceBase(JointGroupServiceBase):

    async def GetJointPositions(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.GetJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.GetJointPositionsResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def MoveToJointPositions(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def MoveThroughJointPositions(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def MoveThroughJointPositionsStreamed(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def Stop(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.StopRequest, component.jointgroup.v1.joint_group_pb2.StopResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def IsMoving(self, stream: 'grpclib.server.Stream[component.jointgroup.v1.joint_group_pb2.IsMovingRequest, component.jointgroup.v1.joint_group_pb2.IsMovingResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetKinematics(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetKinematicsRequest, common.v1.common_pb2.GetKinematicsResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetGeometries(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetGeometriesRequest, common.v1.common_pb2.GetGeometriesResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def Get3DModels(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.Get3DModelsRequest, common.v1.common_pb2.Get3DModelsResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

class JointGroupServiceStub:

    def __init__(self, channel: grpclib.client.Channel) -> None:
        self.GetJointPositions = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/GetJointPositions', component.jointgroup.v1.joint_group_pb2.GetJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.GetJointPositionsResponse)
        self.MoveToJointPositions = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/MoveToJointPositions', component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveToJointPositionsResponse)
        self.MoveThroughJointPositions = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/MoveThroughJointPositions', component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsResponse)
        self.MoveThroughJointPositionsStreamed = grpclib.client.StreamStreamMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/MoveThroughJointPositionsStreamed', component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedRequest, component.jointgroup.v1.joint_group_pb2.MoveThroughJointPositionsStreamedResponse)
        self.Stop = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/Stop', component.jointgroup.v1.joint_group_pb2.StopRequest, component.jointgroup.v1.joint_group_pb2.StopResponse)
        self.IsMoving = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/IsMoving', component.jointgroup.v1.joint_group_pb2.IsMovingRequest, component.jointgroup.v1.joint_group_pb2.IsMovingResponse)
        self.DoCommand = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/DoCommand', common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse)
        self.GetStatus = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/GetStatus', common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse)
        self.GetKinematics = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/GetKinematics', common.v1.common_pb2.GetKinematicsRequest, common.v1.common_pb2.GetKinematicsResponse)
        self.GetGeometries = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/GetGeometries', common.v1.common_pb2.GetGeometriesRequest, common.v1.common_pb2.GetGeometriesResponse)
        self.Get3DModels = grpclib.client.UnaryUnaryMethod(channel, '/viam.component.jointgroup.v1.JointGroupService/Get3DModels', common.v1.common_pb2.Get3DModelsRequest, common.v1.common_pb2.Get3DModelsResponse)