import pytest
from grpclib.testing import ChannelFor

from viam.components.generic.service import GenericRPCService
from viam.components.gripper import Gripper, GripperClient, KinematicsFileFormat
from viam.components.gripper.service import GripperRPCService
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
    KinematicModel,
)
from viam.proto.component.gripper import (
    GetCurrentInputsRequest,
    GetCurrentInputsResponse,
    GetPercentOpenRequest,
    GetPercentOpenResponse,
    GetPropertiesRequest,
    GetPropertiesResponse,
    GoToInputsRequest,
    GrabRequest,
    GrabResponse,
    GripperServiceStub,
    IsMovingRequest,
    IsMovingResponse,
    OpenRequest,
    SetPercentOpenRequest,
    StopRequest,
)
from viam.resource.manager import ResourceManager
from viam.utils import dict_to_struct, struct_to_dict

from . import expected_grpc_timeout
from .mocks.components import GEOMETRIES, MODELS_3D, MockGripper


@pytest.fixture(scope="function")
def gripper() -> MockGripper:
    return MockGripper("gripper")


@pytest.fixture(scope="function")
def service(gripper: Gripper) -> GripperRPCService:
    rm = ResourceManager([gripper])
    return GripperRPCService(rm)


@pytest.fixture(scope="function")
def generic_service(gripper: Gripper) -> GenericRPCService:
    manager = ResourceManager([gripper])
    return GenericRPCService(manager)


class TestGripper:
    async def test_open(self, gripper: MockGripper):
        await gripper.open(timeout=1.82)
        assert gripper.opened is True
        assert gripper.timeout == expected_grpc_timeout(1.82)

    async def test_grab(self, gripper: MockGripper):
        grabbed = await gripper.grab()
        assert gripper.opened is False
        assert isinstance(grabbed, bool)
        assert gripper.timeout is None

    async def test_stop(self, gripper: MockGripper):
        assert gripper.is_stopped is True
        await gripper.open()
        assert gripper.is_stopped is False
        await gripper.stop(timeout=7.86)
        assert gripper.is_stopped is True
        assert gripper.timeout == expected_grpc_timeout(7.86)

    async def test_is_moving(self, gripper: MockGripper):
        await gripper.open()
        assert await gripper.is_moving()
        await gripper.stop()
        assert not await gripper.is_moving()

    async def test_do(self, gripper: MockGripper):
        command = {"command": "args"}
        resp = await gripper.do_command(command)
        assert resp == {"command": command}

    async def test_get_status(self, gripper: MockGripper):
        status = await gripper.get_status()
        assert status == {}

    async def test_extra(self, gripper: MockGripper):
        assert gripper.extra is None
        extra = {"foo": "bar", "baz": [1, 2, 3]}
        await gripper.open(timeout=1.1, extra=extra)
        assert gripper.extra == extra

    async def test_get_geometries(self, gripper: MockGripper):
        geometries = await gripper.get_geometries()
        assert geometries == GEOMETRIES

    async def test_get_3d_models(self, gripper: MockGripper):
        models = await gripper.get_3d_models()
        assert models == MODELS_3D

    async def test_get_kinematics(self, gripper: MockGripper):
        kinematics = (KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA, b"\x00\x01\x02", {})
        kd = await gripper.get_kinematics(include_collision_meshes=True, include_visual_meshes=True, extra={"1": "2"})
        assert kd == kinematics
        assert gripper.include_collision_meshes is True
        assert gripper.include_visual_meshes is True
        assert gripper.extra == {"1": "2"}

    async def test_get_current_inputs(self, gripper: MockGripper):
        inputs = await gripper.get_current_inputs(timeout=1.5)
        assert inputs == [0.5, 0.7]
        assert gripper.timeout == expected_grpc_timeout(1.5)

    async def test_go_to_inputs(self, gripper: MockGripper):
        new_inputs = [0.2, 0.9]
        await gripper.go_to_inputs(new_inputs, timeout=2.3)
        assert gripper.current_inputs == new_inputs
        assert gripper.timeout == expected_grpc_timeout(2.3)

    async def test_set_percent_open(self, gripper: MockGripper):
        await gripper.set_percent_open(0.5, timeout=1.23)
        assert gripper.percent_open == 0.5
        assert gripper.timeout == expected_grpc_timeout(1.23)

    async def test_get_percent_open(self, gripper: MockGripper):
        gripper.percent_open = 0.75
        percent_open = await gripper.get_percent_open(timeout=1.5)
        assert percent_open == 0.75
        assert gripper.timeout == expected_grpc_timeout(1.5)

    async def test_get_properties(self, gripper: MockGripper):
        properties = await gripper.get_properties(timeout=4.56)
        assert properties.percent_open_supported is True
        assert gripper.timeout == expected_grpc_timeout(4.56)


class TestService:
    async def test_open(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = OpenRequest(name=gripper.name)
            await client.Open(request, timeout=1.23)
            assert gripper.opened is True
            assert gripper.timeout == expected_grpc_timeout(1.23)

    async def test_grab(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = GrabRequest(name=gripper.name)
            response: GrabResponse = await client.Grab(request, timeout=4.56)
            assert gripper.opened is False
            assert isinstance(response.success, bool)
            assert gripper.timeout == expected_grpc_timeout(4.56)

    async def test_stop(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            assert gripper.is_stopped is True

            client = GripperServiceStub(channel)
            request = OpenRequest(name=gripper.name)
            await client.Open(request)
            assert gripper.is_stopped is False

            request = StopRequest(name=gripper.name)
            await client.Stop(request, timeout=7.89)
            assert gripper.is_stopped is True
            assert gripper.timeout == expected_grpc_timeout(7.89)

    async def test_is_moving(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            assert gripper.is_stopped is True
            gripper.is_stopped = False
            client = GripperServiceStub(channel)
            request = IsMovingRequest(name=gripper.name)
            response: IsMovingResponse = await client.IsMoving(request)
            assert response.is_moving is True

    async def test_extra(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            assert gripper.extra is None
            client = GripperServiceStub(channel)
            extra = {"foo": "bar", "baz": [1, 2, 3]}
            request = OpenRequest(name=gripper.name, extra=dict_to_struct(extra))
            await client.Open(request)
            assert gripper.extra == extra

    async def test_do(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            command = {"command": "args"}
            request = DoCommandRequest(name=gripper.name, command=dict_to_struct(command))
            response: DoCommandResponse = await client.DoCommand(request)
            result = struct_to_dict(response.result)
            assert result == {"command": command}

    async def test_get_status(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = GetStatusRequest(name=gripper.name)
            response: GetStatusResponse = await client.GetStatus(request)
            assert struct_to_dict(response.result) == {}

    async def test_get_geometries(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = GetGeometriesRequest(name=gripper.name)
            response: GetGeometriesResponse = await client.GetGeometries(request)
            assert [geometry for geometry in response.geometries] == GEOMETRIES

    async def test_get_3d_models(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = Get3DModelsRequest(name=gripper.name)
            response: Get3DModelsResponse = await client.Get3DModels(request)
            assert dict(response.models) == MODELS_3D

    async def test_get_kinematics(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            kinematics = (KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA, b"\x00\x01\x02", {})
            request = GetKinematicsRequest(name=gripper.name, include_collision_meshes=True, include_visual_meshes=True)
            response: GetKinematicsResponse = await client.GetKinematics(request)
            assert (response.format, response.kinematics_data, response.meshes_by_urdf_filepath) == kinematics
            assert gripper.include_collision_meshes is True
            assert gripper.include_visual_meshes is True

    async def test_get_current_inputs(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = GetCurrentInputsRequest(name=gripper.name)
            response: GetCurrentInputsResponse = await client.GetCurrentInputs(request, timeout=1.5)
            assert list(response.values) == [0.5, 0.7]
            assert gripper.timeout == expected_grpc_timeout(1.5)

    async def test_go_to_inputs(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            new_inputs = [0.2, 0.9]
            request = GoToInputsRequest(name=gripper.name, values=new_inputs)
            await client.GoToInputs(request, timeout=2.3)
            assert gripper.current_inputs == new_inputs
            assert gripper.timeout == expected_grpc_timeout(2.3)

    async def test_set_percent_open(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = SetPercentOpenRequest(name=gripper.name, percent_open=0.5)
            await client.SetPercentOpen(request, timeout=1.23)
            assert gripper.percent_open == 0.5
            assert gripper.timeout == expected_grpc_timeout(1.23)

    async def test_get_percent_open(self, gripper: MockGripper, service: GripperRPCService):
        gripper.percent_open = 0.75
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = GetPercentOpenRequest(name=gripper.name)
            response: GetPercentOpenResponse = await client.GetPercentOpen(request, timeout=1.5)
            assert response.percent_open == 0.75
            assert gripper.timeout == expected_grpc_timeout(1.5)

    async def test_get_properties(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperServiceStub(channel)
            request = GetPropertiesRequest(name=gripper.name)
            response: GetPropertiesResponse = await client.GetProperties(request, timeout=4.56)
            assert response.percent_open_supported is True
            assert gripper.timeout == expected_grpc_timeout(4.56)


class TestClient:
    async def test_open(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            await client.open(timeout=1.23)
            assert gripper.opened is True
            assert gripper.timeout == expected_grpc_timeout(1.23)

    async def test_grab(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            grabbed = await client.grab(timeout=2.34)
            assert gripper.opened is False
            assert isinstance(grabbed, bool)
            assert gripper.timeout == expected_grpc_timeout(2.34)

    async def test_stop(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)

            assert gripper.is_stopped is True
            await client.open()
            assert gripper.is_stopped is False
            await client.stop(timeout=3.45)
            assert gripper.is_stopped is True
            assert gripper.timeout == expected_grpc_timeout(3.45)

    async def test_is_moving(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            assert gripper.is_stopped is True
            gripper.is_stopped = False
            client = GripperClient(gripper.name, channel)
            assert await client.is_moving() is True

    async def test_do(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            command = {"command": "args"}
            resp = await client.do_command(command)
            assert resp == {"command": command}

    async def test_get_status(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            status = await client.get_status()
            assert status == {}

    async def test_extra(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            assert gripper.extra is None
            client = GripperClient(gripper.name, channel)
            extra = {"foo": "bar", "baz": [1, 2, 3]}
            await client.open(timeout=1.1, extra=extra)
            assert gripper.extra == extra

    async def test_get_geometries(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            geometries = await client.get_geometries()
            assert geometries == GEOMETRIES

    async def test_get_3d_models(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            models = await client.get_3d_models()
            assert models == MODELS_3D

    async def test_get_kinematics(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            kinematics = (KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA, b"\x00\x01\x02", {})
            kd = await client.get_kinematics(include_collision_meshes=True, include_visual_meshes=True, extra={"1": "2"})
            assert kd == kinematics
            assert gripper.include_collision_meshes is True
            assert gripper.include_visual_meshes is True
            assert gripper.extra == {"1": "2"}

    async def test_get_kinematics_with_model(self, gripper: MockGripper, service: GripperRPCService):
        model = KinematicModel(name="gripper", output_frames=["fingers"])
        gripper.kinematics = (*gripper.kinematics, model)
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            kd = await client.get_kinematics()
            assert len(kd) == 4
            assert kd[3] == model

    async def test_get_current_inputs(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            inputs = await client.get_current_inputs(timeout=1.5)
            assert inputs == [0.5, 0.7]
            assert gripper.timeout == expected_grpc_timeout(1.5)

    async def test_go_to_inputs(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            new_inputs = [0.2, 0.9]
            await client.go_to_inputs(new_inputs, timeout=2.3)
            assert gripper.current_inputs == new_inputs
            assert gripper.timeout == expected_grpc_timeout(2.3)

    async def test_set_percent_open(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            await client.set_percent_open(0.5, timeout=1.23)
            assert gripper.percent_open == 0.5
            assert gripper.timeout == expected_grpc_timeout(1.23)

    async def test_get_percent_open(self, gripper: MockGripper, service: GripperRPCService):
        gripper.percent_open = 0.75
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            percent_open = await client.get_percent_open(timeout=1.5)
            assert percent_open == 0.75
            assert gripper.timeout == expected_grpc_timeout(1.5)

    async def test_get_properties(self, gripper: MockGripper, service: GripperRPCService):
        async with ChannelFor([service]) as channel:
            client = GripperClient(gripper.name, channel)
            properties = await client.get_properties(timeout=4.56)
            assert properties.percent_open_supported is True
            assert gripper.timeout == expected_grpc_timeout(4.56)
