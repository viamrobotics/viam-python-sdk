from typing import Any, Dict, List, Mapping, Optional

from grpclib.client import Channel

from viam.components import KinematicsReturn
from viam.errors import NotSupportedError
from viam.proto.common import (
    DoCommandRequest,
    DoCommandResponse,
    Geometry,
    Get3DModelsRequest,
    Get3DModelsResponse,
    GetKinematicsRequest,
    GetKinematicsResponse,
    GetStatusRequest,
    GetStatusResponse,
    KinematicModel,
    Mesh,
)
from viam.proto.component.jointgroup import (
    GetJointPositionsRequest,
    GetJointPositionsResponse,
    IsMovingRequest,
    IsMovingResponse,
    JointGroupServiceStub,
    JointPositions,
    MoveOptions,
    MoveThroughJointPositionsRequest,
    MoveToJointPositionsRequest,
    StopRequest,
)
from viam.resource.rpc_client_base import ReconfigurableResourceRPCClientBase
from viam.utils import ValueTypes, dict_to_struct, get_geometries, struct_to_dict

from .joint_group import JointGroup


class JointGroupClient(JointGroup, ReconfigurableResourceRPCClientBase):
    """
    gRPC client for a JointGroup component.

    Used to communicate with an existing ``JointGroup`` implementation over gRPC.
    ``move_through_joint_positions_streamed`` is inherited from ``JointGroup`` and raises
    ``MethodNotImplementedError`` without contacting the server.
    """

    def __init__(self, name: str, channel: Channel):
        self.channel = channel
        self.client = JointGroupServiceStub(channel)
        super().__init__(name)

    async def get_joint_positions(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> JointPositions:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetJointPositionsRequest(name=self.name, extra=dict_to_struct(extra))
        response: GetJointPositionsResponse = await self.client.GetJointPositions(request, timeout=timeout, metadata=md)
        return response.positions

    async def move_to_joint_positions(
        self,
        positions: JointPositions,
        options: Optional[MoveOptions] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        md = kwargs.get("metadata", self.Metadata()).proto
        # Passing options=None leaves the optional field genuinely unset.
        request = MoveToJointPositionsRequest(name=self.name, positions=positions, options=options, extra=dict_to_struct(extra))
        await self.client.MoveToJointPositions(request, timeout=timeout, metadata=md)

    async def move_through_joint_positions(
        self,
        positions: List[JointPositions],
        options: Optional[MoveOptions] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        md = kwargs.get("metadata", self.Metadata()).proto
        # Passing options=None leaves the optional field genuinely unset.
        request = MoveThroughJointPositionsRequest(name=self.name, positions=positions, options=options, extra=dict_to_struct(extra))
        await self.client.MoveThroughJointPositions(request, timeout=timeout, metadata=md)

    async def stop(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        md = kwargs.get("metadata", self.Metadata()).proto
        request = StopRequest(name=self.name, extra=dict_to_struct(extra))
        await self.client.Stop(request, timeout=timeout, metadata=md)

    async def is_moving(self, *, timeout: Optional[float] = None, **kwargs) -> bool:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = IsMovingRequest(name=self.name)
        response: IsMovingResponse = await self.client.IsMoving(request, timeout=timeout, metadata=md)
        return response.is_moving

    async def do_command(
        self,
        command: Mapping[str, Any],
        *,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Mapping[str, ValueTypes]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = DoCommandRequest(name=self.name, command=dict_to_struct(command))
        response: DoCommandResponse = await self.client.DoCommand(request, timeout=timeout, metadata=md)
        return struct_to_dict(response.result)

    async def get_status(
        self,
        *,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Mapping[str, ValueTypes]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetStatusRequest(name=self.name)
        response: GetStatusResponse = await self.client.GetStatus(request, timeout=timeout, metadata=md)
        return struct_to_dict(response.result)

    async def get_kinematics(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicsReturn:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetKinematicsRequest(
            name=self.name,
            include_collision_meshes=include_collision_meshes,
            include_visual_meshes=include_visual_meshes,
            extra=dict_to_struct(extra),
        )
        response: GetKinematicsResponse = await self.client.GetKinematics(request, timeout=timeout, metadata=md)
        if response.HasField("model"):
            return (response.format, response.kinematics_data, response.meshes_by_urdf_filepath, response.model)
        return (response.format, response.kinematics_data, response.meshes_by_urdf_filepath)

    async def get_kinematic_model(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicModel:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetKinematicsRequest(
            name=self.name,
            include_collision_meshes=include_collision_meshes,
            include_visual_meshes=include_visual_meshes,
            extra=dict_to_struct(extra),
        )
        response: GetKinematicsResponse = await self.client.GetKinematics(request, timeout=timeout, metadata=md)
        if not response.HasField("model"):
            raise NotSupportedError(
                f"joint group {self.name} sent no kinematic model, only the kinematics file that get_kinematics returns"
            )
        return response.model

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = Get3DModelsRequest(name=self.name, extra=dict_to_struct(extra))
        response: Get3DModelsResponse = await self.client.Get3DModels(request, timeout=timeout, metadata=md)
        # Copy out of the protobuf map container, as ArmClient does, so a missing key raises KeyError.
        return dict(response.models)

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> List[Geometry]:
        md = kwargs.get("metadata", self.Metadata())
        return await get_geometries(self.client, self.name, extra, timeout, md)
