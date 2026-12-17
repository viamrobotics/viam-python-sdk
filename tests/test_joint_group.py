import pytest
from grpclib import GRPCError, Status
from grpclib.testing import ChannelFor

from viam.components.joint_group import JointGroup, JointGroupClient, JointPositions, KinematicsFileFormat, MoveOptions
from viam.components.joint_group.service import JointGroupRPCService
from viam.errors import MethodNotImplementedError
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
    JointGroupServiceStub,
    MoveThroughJointPositionsRequest,
    MoveThroughJointPositionsStreamedRequest,
    MoveToJointPositionsRequest,
    StopRequest,
)
from viam.resource.manager import ResourceManager
from viam.resource.types import API, RESOURCE_NAMESPACE_RDK, RESOURCE_TYPE_COMPONENT
from viam.utils import dict_to_struct, struct_to_dict

from . import expected_grpc_timeout
from .mocks.components import GEOMETRIES, MODELS_3D, MockJointGroup
from .test_kinematics import bounded_arm


class TestJointGroup:
    jg = MockJointGroup(name="head")
    positions = JointPositions(values=[10, -5])

    def test_api(self):
        assert JointGroup.API == API(RESOURCE_NAMESPACE_RDK, RESOURCE_TYPE_COMPONENT, "joint_group")

    async def test_move_to_joint_positions(self):
        options = MoveOptions(max_vel_degs_per_sec=20.0)
        await self.jg.move_to_joint_positions(self.positions, options)
        assert self.jg.joint_positions == self.positions
        assert self.jg.move_options == options

    async def test_get_joint_positions(self):
        self.jg.joint_positions = self.positions
        assert await self.jg.get_joint_positions() == self.positions

    async def test_move_through_joint_positions(self):
        waypoints = [JointPositions(values=[1, 2]), JointPositions(values=[3, 4])]
        await self.jg.move_through_joint_positions(waypoints)
        assert self.jg.waypoints == waypoints
        assert self.jg.joint_positions == waypoints[-1]

    async def test_stop_and_is_moving(self):
        await self.jg.move_to_joint_positions(self.positions)
        assert await self.jg.is_moving()
        await self.jg.stop()
        assert not await self.jg.is_moving()

    async def test_get_kinematics(self):
        kd = await self.jg.get_kinematics(extra={"1": "2"})
        assert kd == self.jg.kinematics
        assert self.jg.extra == {"1": "2"}

    def test_move_through_joint_positions_streamed_unimplemented(self):
        with pytest.raises(MethodNotImplementedError):
            self.jg.move_through_joint_positions_streamed(None)

    async def test_get_geometries(self):
        assert await self.jg.get_geometries() == GEOMETRIES

    async def test_get_3d_models(self):
        assert await self.jg.get_3d_models() == MODELS_3D

    async def test_do(self):
        command = {"command": "args"}
        assert await self.jg.do_command(command) == {"command": command}

    async def test_get_status(self):
        assert await self.jg.get_status() == {}


class TestService:
    @classmethod
    def setup_class(cls):
        cls.name = "head"
        cls.jg = MockJointGroup(name=cls.name)
        cls.manager = ResourceManager([cls.jg])
        cls.service = JointGroupRPCService(cls.manager)
        cls.positions = JointPositions(values=[10, -5])

    async def test_get_joint_positions(self):
        self.jg.joint_positions = self.positions
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            response: GetJointPositionsResponse = await client.GetJointPositions(GetJointPositionsRequest(name=self.name))
            assert response.positions == self.positions

    async def test_move_to_joint_positions(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            options = MoveOptions(max_vel_degs_per_sec=20.0, max_vel_degs_per_sec_joints=[1.0, 2.0])
            await client.MoveToJointPositions(MoveToJointPositionsRequest(name=self.name, positions=self.positions, options=options))
            assert self.jg.joint_positions == self.positions
            assert self.jg.move_options == options

    async def test_move_to_joint_positions_without_options(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            await client.MoveToJointPositions(MoveToJointPositionsRequest(name=self.name, positions=self.positions))
            # None, not a zeroed MoveOptions, as on arm's move_through_joint_positions
            assert self.jg.move_options is None

    async def test_move_through_joint_positions(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            waypoints = [JointPositions(values=[1, 2]), JointPositions(values=[3, 4])]
            options = MoveOptions(max_acc_degs_per_sec2=30.0)
            await client.MoveThroughJointPositions(MoveThroughJointPositionsRequest(name=self.name, positions=waypoints, options=options))
            assert self.jg.waypoints == waypoints
            assert self.jg.move_options == options

    async def test_move_through_joint_positions_streamed_unimplemented(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            with pytest.raises(GRPCError) as excinfo:
                async with client.MoveThroughJointPositionsStreamed.open() as stream:
                    await stream.send_message(MoveThroughJointPositionsStreamedRequest(name=self.name), end=True)
                    await stream.recv_message()
            assert excinfo.value.status == Status.UNIMPLEMENTED

    async def test_stop(self):
        self.jg.is_stopped = False
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            await client.Stop(StopRequest(name=self.name), timeout=4.4)
            assert self.jg.is_stopped is True
            assert self.jg.timeout == expected_grpc_timeout(4.4)

    async def test_is_moving(self):
        self.jg.is_stopped = False
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            response: IsMovingResponse = await client.IsMoving(IsMovingRequest(name=self.name))
            assert response.is_moving is True

    async def test_get_kinematics(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            request = GetKinematicsRequest(name=self.name, include_collision_meshes=True)
            response: GetKinematicsResponse = await client.GetKinematics(request)
            assert (response.format, response.kinematics_data) == self.jg.kinematics[:2]
            assert response.HasField("model")
            assert response.model == self.jg.kinematics[3]
            assert [j.id for j in response.model.joints] == ["pan", "tilt"]
            assert self.jg.include_collision_meshes is True

    async def test_get_geometries(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            response: GetGeometriesResponse = await client.GetGeometries(GetGeometriesRequest(name=self.name))
            assert list(response.geometries) == GEOMETRIES

    async def test_get_3d_models(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            response: Get3DModelsResponse = await client.Get3DModels(Get3DModelsRequest(name=self.name))
            assert dict(response.models) == MODELS_3D

    async def test_do(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            command = {"command": "args"}
            response: DoCommandResponse = await client.DoCommand(DoCommandRequest(name=self.name, command=dict_to_struct(command)))
            assert struct_to_dict(response.result) == {"command": command}

    async def test_get_status(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            response: GetStatusResponse = await client.GetStatus(GetStatusRequest(name=self.name))
            assert struct_to_dict(response.result) == {}

    async def test_extra(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupServiceStub(channel)
            await client.GetJointPositions(GetJointPositionsRequest(name=self.name, extra=dict_to_struct({"foo": "bar"})))
            assert self.jg.extra == {"foo": "bar"}


class TestClient:
    @classmethod
    def setup_class(cls):
        cls.name = "head"
        cls.jg = MockJointGroup(name=cls.name)
        cls.manager = ResourceManager([cls.jg])
        cls.service = JointGroupRPCService(cls.manager)
        cls.positions = JointPositions(values=[10, -5])

    async def test_get_joint_positions(self):
        self.jg.joint_positions = self.positions
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            assert await client.get_joint_positions() == self.positions

    async def test_move_to_joint_positions(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            options = MoveOptions(max_vel_degs_per_sec=20.0)
            await client.move_to_joint_positions(self.positions, options, extra={"foo": "bar"}, timeout=1.23)
            assert self.jg.joint_positions == self.positions
            assert self.jg.move_options == options
            assert self.jg.extra == {"foo": "bar"}
            assert self.jg.timeout == expected_grpc_timeout(1.23)

    async def test_move_to_joint_positions_without_options(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            await client.move_to_joint_positions(self.positions)
            assert self.jg.move_options is None

    async def test_move_through_joint_positions(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            waypoints = [JointPositions(values=[1, 2]), JointPositions(values=[3, 4])]
            await client.move_through_joint_positions(waypoints)
            assert self.jg.waypoints == waypoints
            assert self.jg.move_options is None

    async def test_move_through_joint_positions_streamed_unimplemented(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            with pytest.raises(MethodNotImplementedError):
                client.move_through_joint_positions_streamed(None)

    async def test_stop(self):
        self.jg.is_stopped = False
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            await client.stop(timeout=1.82)
            assert self.jg.is_stopped is True
            assert self.jg.timeout == expected_grpc_timeout(1.82)

    async def test_is_moving(self):
        self.jg.is_stopped = False
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            assert await client.is_moving() is True

    async def test_get_kinematics(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            kd = await client.get_kinematics(extra={"1": "2"})
            assert len(kd) == 4
            assert kd == self.jg.kinematics
            assert list(kd[3].output_frames) == ["end"]
            assert self.jg.extra == {"1": "2"}

    async def test_get_geometries(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            assert await client.get_geometries() == GEOMETRIES

    async def test_get_3d_models(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            models = await client.get_3d_models()
            assert models == MODELS_3D
            with pytest.raises(KeyError):
                models["does_not_exist"]

    async def test_do(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            command = {"command": "args"}
            assert await client.do_command(command) == {"command": command}

    async def test_get_status(self):
        async with ChannelFor([self.service]) as channel:
            client = JointGroupClient(self.name, channel)
            assert await client.get_status() == {}


class ModelOnlyJointGroup(MockJointGroup):
    """A group written against the typed model, which leaves the deprecated get_kinematics alone."""

    get_kinematics = JointGroup.get_kinematics


class TestKinematicModel:
    @staticmethod
    def make() -> ModelOnlyJointGroup:
        jg = ModelOnlyJointGroup("head")
        jg.kinematic_model = bounded_arm()
        return jg

    async def test_base_class_raises(self):
        with pytest.raises(MethodNotImplementedError):
            await JointGroup.get_kinematic_model(self.make())

    async def test_service_fills_name_and_file(self):
        jg = self.make()
        async with ChannelFor([JointGroupRPCService(ResourceManager([jg]))]) as channel:
            response = await JointGroupServiceStub(channel).GetKinematics(GetKinematicsRequest(name="head"))
        assert response.model.name == "head"
        assert response.format == KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA
        assert response.kinematics_data

    async def test_flags_strip_unrequested_meshes(self):
        jg = self.make()
        async with ChannelFor([JointGroupRPCService(ResourceManager([jg]))]) as channel:
            client = JointGroupClient("head", channel)
            model = await client.get_kinematic_model(include_collision_meshes=True, extra={"1": "2"})
            assert model.links[0].collision[0].mesh.mesh == b"ply"
            assert model.links[0].visual[0].mesh.mesh == b""
            assert jg.extra == {"1": "2"}
            kd = await client.get_kinematics()
            assert len(kd) == 4
