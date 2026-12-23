import logging
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

import pytest
from grpclib.testing import ChannelFor

from viam.components.arm import Arm
from viam.components.camera import Camera
from viam.components.camera.client import CameraClient
from viam.components.camera.service import CameraRPCService
from viam.components.component_base import ComponentBase
from viam.components.gripper import Gripper
from viam.components.motor import Motor
from viam.components.motor.client import MotorClient
from viam.components.movement_sensor import MovementSensor
from viam.components.movement_sensor.client import MovementSensorClient
from viam.components.movement_sensor.service import MovementSensorRPCService
from viam.components.sensor import Sensor
from viam.components.sensor.client import SensorClient
from viam.components.sensor.service import SensorRPCService
from viam.errors import DuplicateResourceError, ResourceNotFoundError, ValidationError, ViamError
from viam.media.video import NamedImage
from viam.module import Module
from viam.proto.app.robot import ComponentConfig
from viam.proto.common import GeoPoint, Orientation, ResourceName, ResponseMetadata, Vector3
from viam.proto.module import AddResourceRequest, ReadyRequest, ReconfigureResourceRequest, RemoveResourceRequest
from viam.resource import MultiAPIResource, apis_of, as_type, compose, named_from_provider
from viam.resource.base import ResourceBase
from viam.resource.easy_resource import EasyResource
from viam.resource.manager import ResourceManager
from viam.resource.multi_api import colliding_methods
from viam.resource.registry import Registry, ResourceCreatorRegistration
from viam.resource.types import API, Model, ModelFamily
from viam.robot.client import RobotClient
from viam.robot.service import RobotService
from viam.utils import SensorReading

from .test_robot import service as robot_service  # noqa: F401

CAM_SENSOR_MODEL = Model(ModelFamily("acme", "demo"), "camsensor")
CAM_IMU_MODEL = Model(ModelFamily("acme", "demo"), "camimu")

CAMERA_PROPERTIES = Camera.Properties(supports_pcd=True, mime_types=["image/jpeg"])
IMU_PROPERTIES = MovementSensor.Properties(
    linear_velocity_supported=False,
    angular_velocity_supported=True,
    orientation_supported=False,
    position_supported=False,
    compass_heading_supported=False,
    linear_acceleration_supported=True,
)


class CamSensor(Sensor, Camera):
    """One class serving two APIs that share no conflicting methods."""

    def __init__(self, name: str):
        super().__init__(name)
        self.closed = 0
        self.stopped = 0

    async def get_readings(
        self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, SensorReading]:
        return {"temperature": 21.5}

    async def get_images(
        self,
        *,
        filter_source_names: Optional[Sequence[str]] = None,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Tuple[Sequence[NamedImage], ResponseMetadata]:
        return [], ResponseMetadata()

    async def get_point_cloud(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[bytes, str]:
        return b"", "pointcloud/pcd"

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Camera.Properties:
        return CAMERA_PROPERTIES

    def stop(self):
        self.stopped += 1

    async def close(self):
        self.closed += 1


class Device:
    """The shared state behind a camera and a movement sensor, which both define get_properties."""

    def __init__(self, name: str):
        self.name = name
        self.closed = 0

    async def do_command(self, command: Mapping[str, Any], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, Any]:
        # uses what both APIs know, which neither side could do alone
        return {"supports_pcd": CAMERA_PROPERTIES.supports_pcd, "angular_velocity": IMU_PROPERTIES.angular_velocity_supported}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, Any]:
        return {"closed": self.closed}

    async def close(self):
        self.closed += 1


class DeviceSide:
    """What both sides share: each forwards do_command, get_status and close to the one device."""

    device: Device

    async def do_command(self, command: Mapping[str, Any], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, Any]:
        return await self.device.do_command(command, timeout=timeout, **kwargs)

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, Any]:
        return await self.device.get_status(timeout=timeout, **kwargs)

    async def close(self):
        await self.device.close()


class CameraSide(DeviceSide, Camera):
    def __init__(self, device: Device):
        super().__init__(device.name)
        self.device = device

    async def get_images(
        self,
        *,
        filter_source_names: Optional[Sequence[str]] = None,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Tuple[Sequence[NamedImage], ResponseMetadata]:
        return [], ResponseMetadata()

    async def get_point_cloud(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[bytes, str]:
        return b"", "pointcloud/pcd"

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Camera.Properties:
        return CAMERA_PROPERTIES


class MovementSensorSide(DeviceSide, MovementSensor):
    def __init__(self, device: Device):
        super().__init__(device.name)
        self.device = device

    async def get_position(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[GeoPoint, float]:
        return GeoPoint(), 0

    async def get_linear_velocity(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Vector3:
        return Vector3()

    async def get_angular_velocity(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Vector3:
        return Vector3()

    async def get_linear_acceleration(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Vector3:
        return Vector3()

    async def get_compass_heading(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        return 0

    async def get_orientation(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Orientation:
        return Orientation()

    async def get_properties(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Properties:
        return IMU_PROPERTIES

    async def get_accuracy(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Accuracy:
        return MovementSensor.Accuracy()


def new_cam_sensor(config: ComponentConfig, dependencies: Mapping[ResourceName, Any]) -> CamSensor:
    return CamSensor(config.name)


def new_cam_imu(config: ComponentConfig, dependencies: Mapping[ResourceName, Any]) -> MultiAPIResource:
    device = Device(config.name)
    return compose(Camera.as_sub(CameraSide(device)), MovementSensor.as_sub(MovementSensorSide(device)))


def config(name: str, model: Model, api: str) -> ComponentConfig:
    return ComponentConfig(name=name, model=str(model), api=api)


@pytest.fixture
def registry(monkeypatch):
    "let a test register models without leaking them into other tests"
    monkeypatch.setattr(Registry, "_RESOURCES", dict(Registry._RESOURCES))
    monkeypatch.setattr(Registry, "_MULTI_API_MODELS", dict(Registry._MULTI_API_MODELS))


@pytest.fixture
async def module(registry):
    Registry.register_multi_api([Sensor.API, Camera.API], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))
    Registry.register_multi_api([Camera.API, MovementSensor.API], CAM_IMU_MODEL, ResourceCreatorRegistration(new_cam_imu))
    module = Module("some_fake_address")
    yield module
    await module.stop()


class TestRegistry:
    def test_registers_under_every_api(self, registry):
        registration = ResourceCreatorRegistration(new_cam_sensor)
        Registry.register_multi_api([Sensor.API, Camera.API], CAM_SENSOR_MODEL, registration)

        assert Registry.lookup_resource_creator(Sensor.API, CAM_SENSOR_MODEL) is new_cam_sensor
        assert Registry.lookup_resource_creator(Camera.API, CAM_SENSOR_MODEL) is new_cam_sensor
        assert Registry.apis_for_model(CAM_SENSOR_MODEL) == [Camera.API, Sensor.API]

    def test_single_api_is_an_ordinary_registration(self, registry):
        Registry.register_multi_api([Sensor.API, Sensor.API], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))

        assert Registry.lookup_resource_creator(Sensor.API, CAM_SENSOR_MODEL) is new_cam_sensor
        assert Registry.apis_for_model(CAM_SENSOR_MODEL) == []

    def test_requires_an_api(self, registry):
        with pytest.raises(ValueError):
            Registry.register_multi_api([], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))

    def test_rejects_two_kinematic_apis(self, registry):
        with pytest.raises(ValueError, match="kinematic"):
            Registry.register_multi_api([Arm.API, Gripper.API], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))
        assert Registry.apis_for_model(CAM_SENSOR_MODEL) == []

    def test_duplicate_registers_nothing(self, registry):
        Registry.register_resource_creator(Camera.API, CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))
        with pytest.raises(DuplicateResourceError):
            Registry.register_multi_api([Sensor.API, Camera.API], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))

        assert f"{Sensor.API}/{CAM_SENSOR_MODEL}" not in Registry.REGISTERED_RESOURCE_CREATORS()
        assert Registry.apis_for_model(CAM_SENSOR_MODEL) == []

    def test_rejects_model_already_registered_under_another_api(self, registry):
        Registry.register_resource_creator(Motor.API, CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))
        with pytest.raises(ValueError, match="already registered under rdk:component:motor"):
            Registry.register_multi_api([Sensor.API, Camera.API], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))

        assert f"{Sensor.API}/{CAM_SENSOR_MODEL}" not in Registry.REGISTERED_RESOURCE_CREATORS()
        assert Registry.apis_for_model(CAM_SENSOR_MODEL) == []

    def test_rejects_another_api_after_multi_api_registration(self, registry):
        Registry.register_multi_api([Sensor.API, Camera.API], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))
        with pytest.raises(ValueError, match="cannot also be registered separately under rdk:component:motor"):
            Registry.register_resource_creator(Motor.API, CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))

        assert f"{Motor.API}/{CAM_SENSOR_MODEL}" not in Registry.REGISTERED_RESOURCE_CREATORS()

    def test_model_name_with_a_slash(self, registry):
        slashed = Model(ModelFamily("acme", "demo"), "left/right")
        Registry.register_resource_creator(Motor.API, slashed, ResourceCreatorRegistration(new_cam_sensor))

        # an unrelated model can still be registered with several APIs
        Registry.register_multi_api([Sensor.API, Camera.API], CAM_SENSOR_MODEL, ResourceCreatorRegistration(new_cam_sensor))
        assert Registry.apis_for_model(CAM_SENSOR_MODEL) == [Camera.API, Sensor.API]

        # and the slashed model itself is still checked
        with pytest.raises(ValueError, match="already registered under rdk:component:motor"):
            Registry.register_multi_api([Sensor.API, Camera.API], slashed, ResourceCreatorRegistration(new_cam_sensor))


class TestCollidingMethods:
    def test_no_collision(self):
        assert colliding_methods([Sensor, Camera]) == {}
        # get_readings is the same call on both
        assert colliding_methods([Sensor, MovementSensor]) == {}

    def test_collision(self):
        assert colliding_methods([Camera, MovementSensor]) == {"get_properties": [Camera, MovementSensor]}
        assert set(colliding_methods([Motor, MovementSensor]).keys()) == {"get_position", "get_properties"}

    def test_string_annotations(self):
        # what a custom API looks like when its module uses ``from __future__ import annotations``
        class Thermometer(ComponentBase):
            API = API("acme", "component", "thermometer")

            class Properties:
                pass

            async def get_readings(
                self, *, extra: "Optional[Mapping[str, Any]]" = None, timeout: "Optional[float]" = None, **kwargs
            ) -> "Mapping[str, SensorReading]": ...

            async def get_properties(self) -> "Properties": ...

        class Barometer(ComponentBase):
            API = API("acme", "component", "barometer")

            class Properties:
                pass

            async def get_properties(self) -> "Properties": ...

        # the same return type as Sensor.get_readings, spelled as a string
        assert colliding_methods([Sensor, Thermometer]) == {}
        # the same text, but each names its own Properties class
        assert colliding_methods([Thermometer, Barometer]) == {"get_properties": [Thermometer, Barometer]}


class TestCompose:
    def test_compose(self):
        device = Device("combo")
        camera, imu = CameraSide(device), MovementSensorSide(device)
        resource = compose(Camera.as_sub(camera), MovementSensor.as_sub(imu))

        assert resource.name == "combo"
        assert resource.apis == [Camera.API, MovementSensor.API]
        assert resource.resource_for_api(Camera.API) is camera
        assert resource.resource_for_api(MovementSensor.API) is imu
        assert resource.resource_for_api(Sensor.API) is None

        # it is a resource in its own right, under the first of its APIs
        assert isinstance(resource, ResourceBase)
        assert resource.API == Camera.API
        # it logs under its own name, not under one of its APIs
        assert resource.logger.name == "composite/combo"

    def test_rejects_bad_input(self):
        device = Device("combo")
        with pytest.raises(ValueError):
            compose()
        # a type checker flags this while it is being written; without one it fails here
        with pytest.raises(TypeError, match="not a Camera"):
            compose(Camera.as_sub(MovementSensorSide(device)))  # pyright: ignore [reportArgumentType]
        with pytest.raises(ValueError, match="different names"):
            compose(Camera.as_sub(CameraSide(device)), MovementSensor.as_sub(MovementSensorSide(Device("other"))))
        with pytest.raises(ValueError, match="more than one"):
            compose(Camera.as_sub(CameraSide(device)), Camera.as_sub(CameraSide(device)))

    async def test_do_command_and_status_reach_the_shared_device(self):
        device = Device("combo")
        camera, imu = CameraSide(device), MovementSensorSide(device)
        resource = compose(Camera.as_sub(camera), MovementSensor.as_sub(imu))
        expected = {"supports_pcd": True, "angular_velocity": True}

        # the same answer through the resource and through either API, drawing on both APIs
        assert await resource.do_command({}) == expected
        assert await camera.do_command({}) == expected
        assert await imu.do_command({}) == expected
        assert await resource.get_status() == await imu.get_status() == {"closed": 0}

    async def test_close_closes_each_object_once(self):
        cam_sensor = CamSensor("combo")
        resource = MultiAPIResource("combo", {Sensor.API: cam_sensor, Camera.API: cam_sensor})
        assert resource.subresources == [cam_sensor]
        await resource.close()
        assert cam_sensor.closed == 1

    async def test_close_closes_every_object_when_one_fails(self):
        class FailingCamera(CameraSide):
            async def close(self):
                raise RuntimeError("camera close failed")

        device = Device("combo")
        resource = compose(Camera.as_sub(FailingCamera(device)), MovementSensor.as_sub(MovementSensorSide(device)))

        with pytest.raises(RuntimeError, match="camera close failed"):
            await resource.close()
        # the movement sensor side was still closed
        assert device.closed == 1


class TestHelpers:
    def test_apis_of(self):
        assert apis_of(CamSensor("combo")) == [Camera.API, Sensor.API]
        assert apis_of(CameraSide(Device("cam"))) == [Camera.API]
        device = Device("combo")
        assert apis_of(compose(Camera.as_sub(CameraSide(device)), MovementSensor.as_sub(MovementSensorSide(device)))) == [
            Camera.API,
            MovementSensor.API,
        ]

    def test_as_type(self):
        cam_sensor = CamSensor("combo")
        assert as_type(cam_sensor, Camera) is cam_sensor
        assert as_type(cam_sensor, api=Sensor) is cam_sensor
        with pytest.raises(TypeError):
            as_type(cam_sensor, Motor)

        device = Device("combo")
        camera, imu = CameraSide(device), MovementSensorSide(device)
        resource = compose(Camera.as_sub(camera), MovementSensor.as_sub(imu))
        assert as_type(resource, Camera) is camera
        assert as_type(resource, MovementSensor) is imu
        with pytest.raises(TypeError):
            as_type(resource, Sensor)

    def test_named_from_dependencies(self):
        cam_sensor = CamSensor("combo")
        other = CameraSide(Device("cam"))
        dependencies = {
            Sensor.get_resource_name("combo"): cam_sensor,
            Camera.get_resource_name("combo"): cam_sensor,
            Camera.get_resource_name("cam"): other,
        }

        assert named_from_provider(dependencies, "cam") is other
        combo = named_from_provider(dependencies, "combo")
        assert isinstance(combo, MultiAPIResource)
        assert apis_of(combo) == [Camera.API, Sensor.API]
        assert as_type(combo, Sensor) is cam_sensor
        with pytest.raises(ResourceNotFoundError):
            named_from_provider(dependencies, "missing")

    def test_named_from_provider_matches_a_remote_by_short_name(self):
        cam_sensor = CamSensor("remote:combo")
        dependencies = {
            Sensor.get_resource_name("remote:combo"): cam_sensor,
            Camera.get_resource_name("remote:combo"): cam_sensor,
            Camera.get_resource_name("other:cam"): CameraSide(Device("other:cam")),
            Camera.get_resource_name("another:cam"): CameraSide(Device("another:cam")),
        }

        combo = named_from_provider(dependencies, "combo")
        assert isinstance(combo, MultiAPIResource)
        # the resource keeps the name it is served under, so a client built from it addresses the remote
        assert combo.name == "remote:combo"
        assert apis_of(combo) == [Camera.API, Sensor.API]

        # a short name shared by two remotes is ambiguous, and the error says which names to use
        with pytest.raises(ViamError, match="multiple resources share the simple name 'cam' \\(another:cam, other:cam\\)"):
            named_from_provider(dependencies, "cam")
        # each is still reachable by its full name
        assert named_from_provider(dependencies, "other:cam").name == "other:cam"
        with pytest.raises(ResourceNotFoundError):
            named_from_provider(dependencies, "missing")

    async def test_named_from_robot(self):
        service = RobotService(ResourceManager([CamSensor("combo"), CameraSide(Device("cam"))]))
        async with ChannelFor([service, SensorRPCService(service.manager), CameraRPCService(service.manager)]) as channel:
            async with await RobotClient.with_channel(channel, RobotClient.Options()) as machine:
                cam = named_from_provider(machine, "cam")
                assert isinstance(cam, CameraClient)
                assert apis_of(cam) == [Camera.API]

                combo = named_from_provider(machine, "combo")
                assert isinstance(combo, MultiAPIResource)
                assert apis_of(combo) == [Camera.API, Sensor.API]

                sensor = as_type(combo, Sensor)
                assert isinstance(sensor, SensorClient)
                assert await sensor.get_readings() == {"temperature": 21.5}
                camera = as_type(combo, Camera)
                assert isinstance(camera, CameraClient)
                assert (await camera.get_properties()).supports_pcd is True

                assert MultiAPIResource.from_robot(machine, "combo").apis == [Camera.API, Sensor.API]
                # a name served under one API is not a multi-API resource, as a sensor is not a camera
                with pytest.raises(ResourceNotFoundError, match="multi-API resource"):
                    MultiAPIResource.from_robot(machine, "cam")

                # the per-API getters return the same clients
                assert Sensor.from_robot(machine, "combo") is sensor
                assert Camera.from_robot(machine, "combo") is camera

                # an API the name is not served under still gives a client; the failure comes from calling it
                motor = as_type(combo, Motor)
                assert isinstance(motor, MotorClient)
                assert motor.name == "combo"
                motor = as_type(cam, Motor)
                assert isinstance(motor, MotorClient)

                with pytest.raises(ResourceNotFoundError):
                    named_from_provider(machine, "missing")


class TestResourceManager:
    def test_registers_each_api(self):
        device = Device("combo")
        camera, imu = CameraSide(device), MovementSensorSide(device)
        manager = ResourceManager()
        resource = compose(Camera.as_sub(camera), MovementSensor.as_sub(imu))
        manager.register(resource)

        assert manager.get_resource(Camera, Camera.get_resource_name("combo")) is camera
        assert manager.get_resource(MovementSensor, MovementSensor.get_resource_name("combo")) is imu
        assert manager.owner_of(Camera.get_resource_name("combo")) is resource
        assert manager.owner_of(MovementSensor.get_resource_name("combo")) is resource

    def test_rejects_object_that_does_not_implement_its_api(self):
        device = Device("combo")
        manager = ResourceManager()
        with pytest.raises(TypeError):
            manager.register(MultiAPIResource("combo", {Camera.API: MovementSensorSide(device)}))
        assert manager.resources == {}

    async def test_remove_removes_every_name_and_closes_once(self):
        cam_sensor = CamSensor("combo")
        manager = ResourceManager([cam_sensor])
        assert set(manager.resources.keys()) == {Sensor.get_resource_name("combo"), Camera.get_resource_name("combo")}

        await manager.remove_resource(Camera.get_resource_name("combo"))
        assert manager.resources == {}
        assert cam_sensor.closed == 1

        # the name is free again
        manager.register(CamSensor("combo"))

    async def test_close_closes_once(self):
        cam_sensor = CamSensor("combo")
        manager = ResourceManager([cam_sensor, CameraSide(Device("cam"))])
        await manager.close()
        assert manager.resources == {}
        assert cam_sensor.closed == 1


class TestModule:
    async def test_add_resource_serves_every_api(self, module: Module):
        # viam-server sends one request, with the API from the config
        await module.add_resource(AddResourceRequest(config=config("combo", CAM_SENSOR_MODEL, "rdk:component:camera")))

        assert set(module.server.resources.keys()) == {Sensor.get_resource_name("combo"), Camera.get_resource_name("combo")}
        async with ChannelFor([SensorRPCService(module.server), CameraRPCService(module.server)]) as channel:
            assert await SensorClient("combo", channel).get_readings() == {"temperature": 21.5}
            assert (await CameraClient("combo", channel).get_properties()).supports_pcd is True

    async def test_add_composed_resource(self, module: Module):
        await module.add_resource(AddResourceRequest(config=config("combo", CAM_IMU_MODEL, "rdk:component:movement_sensor")))

        async with ChannelFor([MovementSensorRPCService(module.server), CameraRPCService(module.server)]) as channel:
            # each API answers get_properties with its own type
            assert (await CameraClient("combo", channel).get_properties()).supports_pcd is True
            assert (await MovementSensorClient("combo", channel).get_properties()).angular_velocity_supported is True

    async def test_resource_logs_under_one_name(self, module: Module):
        request = AddResourceRequest(config=config("combo", CAM_IMU_MODEL, "rdk:component:camera"))
        request.config.log_configuration.level = "debug"
        await module.add_resource(request)
        await module.add_resource(AddResourceRequest(config=config("single", CAM_SENSOR_MODEL, "rdk:component:sensor")))

        # separate objects per API, and one class serving two APIs, each log as the one resource
        for name in ("combo", "single"):
            resource = module.server.owner_of(Camera.get_resource_name(name))
            assert resource.logger.name == f"composite/{name}"
            assert all(sub.logger is resource.logger for sub in resource.subresources)
        assert module.server.get_resource(Camera, Camera.get_resource_name("combo")).logger.level == logging.DEBUG

    async def test_reconfigure_resource(self, module: Module):
        await module.add_resource(AddResourceRequest(config=config("combo", CAM_SENSOR_MODEL, "rdk:component:camera")))
        first = module.server.get_resource(CamSensor, Sensor.get_resource_name("combo"))

        await module.reconfigure_resource(ReconfigureResourceRequest(config=config("combo", CAM_SENSOR_MODEL, "rdk:component:camera")))

        second = module.server.get_resource(CamSensor, Sensor.get_resource_name("combo"))
        assert second is not first
        assert module.server.get_resource(CamSensor, Camera.get_resource_name("combo")) is second
        assert (first.stopped, first.closed) == (1, 1)
        assert (second.stopped, second.closed) == (0, 0)

    async def test_remove_resource(self, module: Module):
        await module.add_resource(AddResourceRequest(config=config("combo", CAM_SENSOR_MODEL, "rdk:component:camera")))
        cam_sensor = module.server.get_resource(CamSensor, Sensor.get_resource_name("combo"))

        await module.remove_resource(RemoveResourceRequest(name="rdk:component:camera/combo"))

        assert module.server.resources == {}
        assert (cam_sensor.stopped, cam_sensor.closed) == (1, 1)

    async def test_remove_composed_resource(self, module: Module):
        await module.add_resource(AddResourceRequest(config=config("combo", CAM_IMU_MODEL, "rdk:component:camera")))
        device = module.server.get_resource(CameraSide, Camera.get_resource_name("combo")).device

        await module.remove_resource(RemoveResourceRequest(name="rdk:component:camera/combo"))

        assert module.server.resources == {}
        # each object behind the resource is closed once, and both of these close the shared device
        assert device.closed == 2

    async def test_stop_stops_every_object_when_one_fails(self, module: Module):
        stopped = []

        class FailingCamera(CameraSide):
            def stop(self):
                raise RuntimeError("camera stop failed")

        class StoppableIMU(MovementSensorSide):
            async def stop(self):
                stopped.append(self.name)

        def new_stoppable(config: ComponentConfig, dependencies: Mapping[ResourceName, Any]) -> MultiAPIResource:
            device = Device(config.name)
            return compose(Camera.as_sub(FailingCamera(device)), MovementSensor.as_sub(StoppableIMU(device)))

        model = Model(ModelFamily("acme", "demo"), "stoppable")
        Registry.register_multi_api([Camera.API, MovementSensor.API], model, ResourceCreatorRegistration(new_stoppable))
        await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:camera")))
        resource = module.server.owner_of(Camera.get_resource_name("combo"))

        # the camera is stopped first and fails; the movement sensor is still stopped, and the failure is reported
        with pytest.raises(RuntimeError, match="camera stop failed"):
            await module._stop_resource(resource)
        assert stopped == ["combo"]

        # removing the resource stops and removes it despite the failure
        await module.remove_resource(RemoveResourceRequest(name="rdk:component:camera/combo"))
        assert stopped == ["combo", "combo"]
        assert module.server.resources == {}

    async def test_ready_lists_the_model_under_every_api(self, module: Module, monkeypatch):
        monkeypatch.setattr("viam.module.module.NO_MODULE_PARENT", True)
        response = await module.ready(ReadyRequest(parent_address="some_fake_address"))

        models_by_api: Dict[str, List[str]] = {
            handler.subtype.subtype.subtype: list(handler.models) for handler in response.handlermap.handlers
        }
        assert str(CAM_SENSOR_MODEL) in models_by_api["sensor"]
        assert str(CAM_SENSOR_MODEL) in models_by_api["camera"]
        assert str(CAM_IMU_MODEL) in models_by_api["camera"]
        assert str(CAM_IMU_MODEL) in models_by_api["movement_sensor"]

    async def test_rejects_model_registered_separately_under_several_apis(self, registry):
        model = Model(ModelFamily("acme", "demo"), "undeclared")
        Registry.register_resource_creator(Sensor.API, model, ResourceCreatorRegistration(new_cam_sensor))
        Registry.register_resource_creator(Camera.API, model, ResourceCreatorRegistration(new_cam_sensor))
        module = Module("some_fake_address")

        with pytest.raises(ValidationError, match="register_multi_api"):
            await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:camera")))
        assert module.server.resources == {}

    async def test_rejects_resource_that_does_not_implement_a_declared_api(self, registry):
        model = Model(ModelFamily("acme", "demo"), "notamotor")
        Registry.register_multi_api([Sensor.API, Motor.API], model, ResourceCreatorRegistration(new_cam_sensor))
        module = Module("some_fake_address")

        with pytest.raises(TypeError, match="does not implement declared API rdk:component:motor"):
            await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:sensor")))
        assert module.server.resources == {}

    async def test_rejects_one_class_for_apis_with_a_colliding_method(self, registry):
        class CamImu(CameraSide, MovementSensorSide):
            def __init__(self, name: str):
                Camera.__init__(self, name)
                self.device = Device(name)

        model = Model(ModelFamily("acme", "demo"), "collides")
        Registry.register_multi_api(
            [Camera.API, MovementSensor.API], model, ResourceCreatorRegistration(lambda config, dependencies: CamImu(config.name))
        )
        module = Module("some_fake_address")

        with pytest.raises(TypeError, match="get_properties.*compose"):
            await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:camera")))
        assert module.server.resources == {}

    async def test_rejects_composed_resource_missing_a_declared_api(self, registry):
        model = Model(ModelFamily("acme", "demo"), "halfcomposed")
        Registry.register_multi_api(
            [Camera.API, MovementSensor.API],
            model,
            ResourceCreatorRegistration(lambda config, dependencies: compose(Camera.as_sub(CameraSide(Device(config.name))))),  # type: ignore
        )
        module = Module("some_fake_address")

        with pytest.raises(TypeError, match="does not implement declared API rdk:component:movement_sensor"):
            await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:camera")))

    async def test_rejection_is_reported_when_the_creator_returns_nothing(self, registry):
        model = Model(ModelFamily("acme", "demo"), "returnsnone")
        Registry.register_multi_api(
            [Sensor.API, Camera.API],
            model,
            ResourceCreatorRegistration(lambda config, dependencies: None),  # type: ignore
        )
        module = Module("some_fake_address")

        with pytest.raises(TypeError, match="does not implement declared API"):
            await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:sensor")))

    async def test_rejection_is_reported_when_closing_the_rejected_resource_fails(self, registry):
        class FailingCamera(CameraSide):
            async def close(self):
                raise RuntimeError("camera close failed")

        model = Model(ModelFamily("acme", "demo"), "failingclose")
        Registry.register_multi_api(
            [Camera.API, MovementSensor.API],
            model,
            ResourceCreatorRegistration(lambda config, dependencies: compose(Camera.as_sub(FailingCamera(Device(config.name))))),  # type: ignore
        )
        module = Module("some_fake_address")

        with pytest.raises(TypeError, match="does not implement declared API rdk:component:movement_sensor"):
            await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:camera")))

    async def test_dependency_serving_an_api_without_a_client(self, robot_service: RobotService):  # noqa: F811
        # viam-server lists a dependency that serves several APIs once per API
        module = Module("some_fake_address")
        async with ChannelFor([robot_service]) as channel:
            module.parent = await RobotClient.with_channel(channel, RobotClient.Options())

            dependencies = await module._get_dependencies(["rdk:component:arm/arm1", "acme:component:gizmo-without-a-client/arm1"])
            assert [API.from_resource_name(rn) for rn in dependencies] == [Arm.API]

            # a dependency this module cannot reach under any API is still an error
            with pytest.raises(ResourceNotFoundError):
                await module._get_dependencies(["acme:component:gizmo-without-a-client/arm1"])
            with pytest.raises(ResourceNotFoundError):
                await module._get_dependencies(
                    ["acme:component:gizmo-without-a-client/arm1", "acme:component:another-without-a-client/arm1"]
                )
            # and so is a missing resource under an API it does have a client for
            with pytest.raises(ResourceNotFoundError):
                await module._get_dependencies(["rdk:component:arm/arm1", "rdk:component:camera/arm1"])

            await module.parent.close()


class TestEasyResource:
    def test_inheriting_two_apis_registers_under_the_first_only(self, registry):
        class EasyCamSensor(CamSensor, EasyResource):
            MODEL = "acme:demo:easycamsensor"

        # APIs with a colliding method are no obstacle either, since only one is served
        class EasyCamImu(CameraSide, MovementSensorSide, EasyResource):
            MODEL = "acme:demo:easycamimu"

        registered = Registry.REGISTERED_RESOURCE_CREATORS()
        assert {key for key in registered if "easycam" in key} == {
            f"{Sensor.API}/{EasyCamSensor.MODEL}",
            f"{Camera.API}/{EasyCamImu.MODEL}",
        }
        assert Registry.apis_for_model(EasyCamSensor.MODEL) == []  # type: ignore
        assert Registry.apis_for_model(EasyCamImu.MODEL) == []  # type: ignore

    async def test_multi_api_registers_every_inherited_api(self, registry):
        class EasyCamSensor(CamSensor, EasyResource, multi_api=True):
            MODEL = "acme:demo:easycamsensor"

        model: Model = EasyCamSensor.MODEL  # type: ignore
        assert Registry.apis_for_model(model) == [Camera.API, Sensor.API]
        assert Registry.lookup_resource_creator(Sensor.API, model) == EasyCamSensor.new
        assert Registry.lookup_resource_creator(Camera.API, model) == EasyCamSensor.new

        module = Module("some_fake_address")
        await module.add_resource(AddResourceRequest(config=config("combo", model, "rdk:component:sensor")))
        assert set(module.server.resources.keys()) == {Sensor.get_resource_name("combo"), Camera.get_resource_name("combo")}
        assert isinstance(module.server.get_resource(Camera, Camera.get_resource_name("combo")), EasyCamSensor)

    def test_multi_api_is_kept_by_subclasses(self, registry):
        class Base(CamSensor, EasyResource, register=False, multi_api=True):
            MODEL = "acme:demo:base"

        class Derived(Base):
            MODEL = "acme:demo:derived"

        assert Registry.apis_for_model(Derived.MODEL) == [Camera.API, Sensor.API]  # type: ignore
        assert not any("acme:demo:base" in key for key in Registry.REGISTERED_RESOURCE_CREATORS())

    def test_multi_api_with_one_api_is_an_ordinary_registration(self, registry):
        class EasyCamera(CameraSide, EasyResource, multi_api=True):
            MODEL = "acme:demo:easycamera"

        assert Registry.apis_for_model(EasyCamera.MODEL) == []  # type: ignore
        assert f"{Camera.API}/{EasyCamera.MODEL}" in Registry.REGISTERED_RESOURCE_CREATORS()

    def test_multi_api_rejects_apis_with_a_colliding_method(self, registry):
        with pytest.raises(TypeError, match="get_properties.*compose"):

            class EasyCamImu(CameraSide, MovementSensorSide, EasyResource, multi_api=True):
                MODEL = "acme:demo:easycamimu"

        assert not any("easycamimu" in key for key in Registry.REGISTERED_RESOURCE_CREATORS())
