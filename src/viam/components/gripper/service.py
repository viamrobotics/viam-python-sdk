from grpclib.server import Stream

from viam.kinematics import kinematics_response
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
from viam.proto.component.gripper import (
    GetCurrentInputsRequest,
    GetCurrentInputsResponse,
    GetPercentOpenRequest,
    GetPercentOpenResponse,
    GetPropertiesRequest,
    GetPropertiesResponse,
    GoToInputsRequest,
    GoToInputsResponse,
    GrabRequest,
    GrabResponse,
    GripperServiceBase,
    IsHoldingSomethingRequest,
    IsHoldingSomethingResponse,
    IsMovingRequest,
    IsMovingResponse,
    OpenRequest,
    OpenResponse,
    SetPercentOpenRequest,
    SetPercentOpenResponse,
    StopRequest,
    StopResponse,
)
from viam.resource.rpc_service_base import ResourceRPCServiceBase
from viam.utils import dict_to_struct, struct_to_dict

from .gripper import Gripper


class GripperRPCService(GripperServiceBase, ResourceRPCServiceBase[Gripper]):
    """
    gRPC Service for a Gripper
    """

    RESOURCE_TYPE = Gripper

    async def Open(self, stream: Stream[OpenRequest, OpenResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        name = request.name
        gripper = self.get_resource(name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        await gripper.open(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        response = OpenResponse()
        await stream.send_message(response)

    async def Grab(self, stream: Stream[GrabRequest, GrabResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        name = request.name
        gripper = self.get_resource(name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        grabbed = await gripper.grab(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        response = GrabResponse(success=grabbed)
        await stream.send_message(response)

    async def Stop(self, stream: Stream[StopRequest, StopResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        await gripper.stop(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(StopResponse())

    async def IsMoving(self, stream: Stream[IsMovingRequest, IsMovingResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        name = request.name
        gripper = self.get_resource(name)
        is_moving = await gripper.is_moving()
        response = IsMovingResponse(is_moving=is_moving)
        await stream.send_message(response)

    async def IsHoldingSomething(self, stream: Stream[IsHoldingSomethingRequest, IsHoldingSomethingResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        name = request.name
        gripper = self.get_resource(name)
        holding_status = await gripper.is_holding_something()
        response = IsHoldingSomethingResponse(
            is_holding_something=holding_status.is_holding_something, meta=dict_to_struct(holding_status.meta)
        )
        await stream.send_message(response)

    async def DoCommand(self, stream: Stream[DoCommandRequest, DoCommandResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        result = await gripper.do_command(command=struct_to_dict(request.command), timeout=timeout, metadata=stream.metadata)
        response = DoCommandResponse(result=dict_to_struct(result))
        await stream.send_message(response)

    async def GetGeometries(self, stream: Stream[GetGeometriesRequest, GetGeometriesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        geometries = await gripper.get_geometries(extra=struct_to_dict(request.extra), timeout=timeout)
        response = GetGeometriesResponse(geometries=geometries)
        await stream.send_message(response)

    async def Get3DModels(self, stream: Stream[Get3DModelsRequest, Get3DModelsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        models = await gripper.get_3d_models(extra=struct_to_dict(request.extra), timeout=timeout)
        response = Get3DModelsResponse(models=models)
        await stream.send_message(response)

    async def GetStatus(self, stream: Stream[GetStatusRequest, GetStatusResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        result = await gripper.get_status(timeout=timeout, metadata=stream.metadata)
        response = GetStatusResponse(result=dict_to_struct(result))
        await stream.send_message(response)

    async def GetKinematics(self, stream: Stream[GetKinematicsRequest, GetKinematicsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        response = await kinematics_response(gripper, request, timeout=timeout)
        await stream.send_message(response)

    async def GetCurrentInputs(self, stream: Stream[GetCurrentInputsRequest, GetCurrentInputsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        values = await gripper.get_current_inputs(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        response = GetCurrentInputsResponse(values=values)
        await stream.send_message(response)

    async def GoToInputs(self, stream: Stream[GoToInputsRequest, GoToInputsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        await gripper.go_to_inputs(list(request.values), extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(GoToInputsResponse())

    async def SetPercentOpen(self, stream: Stream[SetPercentOpenRequest, SetPercentOpenResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        await gripper.set_percent_open(request.percent_open, extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(SetPercentOpenResponse())

    async def GetPercentOpen(self, stream: Stream[GetPercentOpenRequest, GetPercentOpenResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        percent_open = await gripper.get_percent_open(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(GetPercentOpenResponse(percent_open=percent_open))

    async def GetProperties(self, stream: Stream[GetPropertiesRequest, GetPropertiesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        gripper = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        properties = await gripper.get_properties(extra=struct_to_dict(request.extra), timeout=timeout, metadata=stream.metadata)
        await stream.send_message(properties)
