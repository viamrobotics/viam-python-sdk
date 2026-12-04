from grpclib.server import Stream

from viam.proto.common import (
    DoCommandRequest,
    DoCommandResponse,
    Get3DModelsRequest,
    Get3DModelsResponse,
    GetGeometriesRequest,
    GetGeometriesResponse,
    GetKinematicsRequest,
    GetKinematicsResponse,
    GetStatusRequest,
    GetStatusResponse,
)
from viam.proto.component.jointgroup import (
    GetJointPositionsRequest,
    GetJointPositionsResponse,
    IsMovingRequest,
    IsMovingResponse,
    MoveThroughJointPositionsRequest,
    MoveThroughJointPositionsResponse,
    MoveToJointPositionsRequest,
    MoveToJointPositionsResponse,
    StopRequest,
    StopResponse,
    UnimplementedJointGroupServiceBase,
)
from viam.resource.rpc_service_base import ResourceRPCServiceBase
from viam.utils import dict_to_struct, struct_to_dict

from .joint_group import JointGroup


class JointGroupRPCService(UnimplementedJointGroupServiceBase, ResourceRPCServiceBase[JointGroup]):
    """
    gRPC Service for a JointGroup.

    MoveThroughJointPositionsStreamed is not overridden, so UnimplementedJointGroupServiceBase
    answers it with UNIMPLEMENTED.
    """

    RESOURCE_TYPE = JointGroup

    async def GetJointPositions(self, stream: Stream[GetJointPositionsRequest, GetJointPositionsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        positions = await group.get_joint_positions(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(GetJointPositionsResponse(positions=positions))

    async def MoveToJointPositions(self, stream: Stream[MoveToJointPositionsRequest, MoveToJointPositionsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        # `options` has explicit presence; a zeroed message would read as a real zero limit.
        options = request.options if request.HasField("options") else None
        await group.move_to_joint_positions(
            request.positions,
            options=options,
            extra=struct_to_dict(request.extra),
            timeout=timeout,
            metadata=stream.metadata,
        )
        await stream.send_message(MoveToJointPositionsResponse())

    async def MoveThroughJointPositions(self, stream: Stream[MoveThroughJointPositionsRequest, MoveThroughJointPositionsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        options = request.options if request.HasField("options") else None
        await group.move_through_joint_positions(
            list(request.positions),
            options=options,
            extra=struct_to_dict(request.extra),
            timeout=timeout,
            metadata=stream.metadata,
        )
        await stream.send_message(MoveThroughJointPositionsResponse())

    async def Stop(self, stream: Stream[StopRequest, StopResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        await group.stop(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(StopResponse())

    async def IsMoving(self, stream: Stream[IsMovingRequest, IsMovingResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        is_moving = await group.is_moving()
        await stream.send_message(IsMovingResponse(is_moving=is_moving))

    async def DoCommand(self, stream: Stream[DoCommandRequest, DoCommandResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        result = await group.do_command(command=struct_to_dict(request.command), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(DoCommandResponse(result=dict_to_struct(result)))

    async def GetStatus(self, stream: Stream[GetStatusRequest, GetStatusResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        result = await group.get_status(timeout=timeout, metadata=stream.metadata)
        await stream.send_message(GetStatusResponse(result=dict_to_struct(result)))

    async def GetKinematics(self, stream: Stream[GetKinematicsRequest, GetKinematicsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        kinematics = await group.get_kinematics(
            include_collision_meshes=request.include_collision_meshes,
            include_visual_meshes=request.include_visual_meshes,
            extra=struct_to_dict(request.extra),
            timeout=timeout,
            metadata=stream.metadata,
        )
        model = None
        if len(kinematics) == 2:
            format, kinematics_data = kinematics
            meshes = {}
        elif len(kinematics) == 3:
            format, kinematics_data, meshes = kinematics
        else:
            format, kinematics_data, meshes, model = kinematics
        response = GetKinematicsResponse(format=format, kinematics_data=kinematics_data, meshes_by_urdf_filepath=meshes, model=model)
        await stream.send_message(response)

    async def Get3DModels(self, stream: Stream[Get3DModelsRequest, Get3DModelsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        models = await group.get_3d_models(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(Get3DModelsResponse(models=models))

    async def GetGeometries(self, stream: Stream[GetGeometriesRequest, GetGeometriesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        group = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        geometries = await group.get_geometries(extra=struct_to_dict(request.extra), timeout=timeout)
        await stream.send_message(GetGeometriesResponse(geometries=geometries))
