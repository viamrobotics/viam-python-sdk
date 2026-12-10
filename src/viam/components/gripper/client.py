from typing import Any, Dict, List, Mapping, Optional

from grpclib.client import Channel

from viam.components import KinematicsReturn
from viam.errors import NotSupportedError
from viam.proto.common import (
    DoCommandRequest,
    DoCommandResponse,
    Geometry,
    GetKinematicsRequest,
    GetKinematicsResponse,
    GetStatusRequest,
    GetStatusResponse,
    KinematicModel,
    Mesh,
)
from viam.proto.component.gripper import (
    GetCurrentInputsRequest,
    GetCurrentInputsResponse,
    GetPercentOpenRequest,
    GetPercentOpenResponse,
    GetPropertiesRequest,
    GoToInputsRequest,
    GrabRequest,
    GrabResponse,
    GripperServiceStub,
    IsHoldingSomethingRequest,
    IsHoldingSomethingResponse,
    IsMovingRequest,
    IsMovingResponse,
    OpenRequest,
    SetPercentOpenRequest,
    StopRequest,
)
from viam.resource.rpc_client_base import ReconfigurableResourceRPCClientBase
from viam.utils import ValueTypes, dict_to_struct, get_3d_models, get_geometries, struct_to_dict

from .gripper import Gripper


class GripperClient(Gripper, ReconfigurableResourceRPCClientBase):
    """
    gRPC client for the Gripper component
    """

    def __init__(self, name: str, channel: Channel):
        self.channel = channel
        self.client = GripperServiceStub(channel)
        super().__init__(name)

    async def open(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        md = kwargs.get("metadata", self.Metadata()).proto
        request = OpenRequest(name=self.name, extra=dict_to_struct(extra))
        await self.client.Open(request, timeout=timeout, metadata=md)

    async def grab(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> bool:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GrabRequest(name=self.name, extra=dict_to_struct(extra))
        response: GrabResponse = await self.client.Grab(request, timeout=timeout, metadata=md)
        return response.success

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

    async def is_holding_something(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Gripper.HoldingStatus:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = IsHoldingSomethingRequest(name=self.name, extra=dict_to_struct(extra))
        response: IsHoldingSomethingResponse = await self.client.IsHoldingSomething(request, timeout=timeout, metadata=md)
        return Gripper.HoldingStatus(response.is_holding_something, meta=struct_to_dict(response.meta))

    async def is_moving(self, *, timeout: Optional[float] = None, **kwargs) -> bool:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = IsMovingRequest(name=self.name)
        response: IsMovingResponse = await self.client.IsMoving(request, timeout=timeout, metadata=md)
        return response.is_moving

    async def do_command(
        self,
        command: Mapping[str, ValueTypes],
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

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> List[Geometry]:
        md = kwargs.get("metadata", self.Metadata())
        return await get_geometries(self.client, self.name, extra, timeout, md)

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        md = kwargs.get("metadata", self.Metadata())
        return await get_3d_models(self.client, self.name, extra, timeout, md)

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
            raise NotSupportedError(f"gripper {self.name} sent no kinematic model, only the kinematics file that get_kinematics returns")
        return response.model

    async def get_current_inputs(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> List[float]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetCurrentInputsRequest(name=self.name, extra=dict_to_struct(extra))
        response: GetCurrentInputsResponse = await self.client.GetCurrentInputs(request, timeout=timeout, metadata=md)
        return list(response.values)

    async def go_to_inputs(
        self,
        values: List[float],
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GoToInputsRequest(name=self.name, values=values, extra=dict_to_struct(extra))
        await self.client.GoToInputs(request, timeout=timeout, metadata=md)

    async def set_percent_open(
        self,
        percent_open: float,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        md = kwargs.get("metadata", self.Metadata()).proto
        request = SetPercentOpenRequest(name=self.name, percent_open=percent_open, extra=dict_to_struct(extra))
        await self.client.SetPercentOpen(request, timeout=timeout, metadata=md)

    async def get_percent_open(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> float:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetPercentOpenRequest(name=self.name, extra=dict_to_struct(extra))
        response: GetPercentOpenResponse = await self.client.GetPercentOpen(request, timeout=timeout, metadata=md)
        return response.percent_open

    async def get_properties(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Gripper.Properties:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetPropertiesRequest(name=self.name, extra=dict_to_struct(extra))
        return await self.client.GetProperties(request, timeout=timeout, metadata=md)
