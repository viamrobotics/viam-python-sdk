import sys

if sys.version_info >= (3, 9):
    from collections.abc import AsyncIterator
else:
    from typing import AsyncIterator

from dataclasses import dataclass
from datetime import datetime, timedelta
from secrets import choice
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from google.protobuf.timestamp_pb2 import Timestamp

from viam.components import KinematicsReturn
from viam.components.arm import Arm, JointPositions, KinematicsFileFormat
from viam.components.audio_in import AudioIn
from viam.components.audio_out import AudioOut
from viam.components.base import Base
from viam.components.board import Board, Tick
from viam.components.button import Button
from viam.components.camera import Camera, DistortionParameters, IntrinsicParameters
from viam.components.encoder import Encoder
from viam.components.gantry import Gantry
from viam.components.generic import Generic as GenericComponent
from viam.components.gripper import Gripper
from viam.components.joint_group import JointGroup
from viam.components.input import Control, ControlFunction, Controller, Event, EventType
from viam.components.motor import Motor
from viam.components.movement_sensor import MovementSensor
from viam.components.pose_tracker import PoseTracker
from viam.components.power_sensor import PowerSensor
from viam.components.sensor import Sensor
from viam.components.servo import Servo
from viam.components.switch import Switch
from viam.errors import MethodNotImplementedError, ResourceNotFoundError
from viam.media.video import CameraMimeType, NamedImage, ViamImage
from viam.proto.common import (
    AudioInfo,
    Capsule,
    Geometry,
    GeoPoint,
    KinematicJoint,
    KinematicModel,
    Mesh,
    Orientation,
    Pose,
    PoseInFrame,
    ResponseMetadata,
    Sphere,
    Vector3,
)
from viam.proto.component.arm import MoveOptions
from viam.proto.component.audioin import AudioChunk, GetAudioResponse
from viam.proto.component.board import PowerMode
from viam.proto.component.encoder import PositionType
from viam.proto.component.jointgroup import JointPositions as JointGroupPositions
from viam.proto.component.jointgroup import MoveOptions as JointGroupMoveOptions
from viam.streams import StreamWithIterator
from viam.utils import SensorReading, ValueTypes

GEOMETRIES = [
    Geometry(center=Pose(x=1, y=2, z=3, o_x=2, o_y=3, o_z=4, theta=20), sphere=Sphere(radius_mm=2)),
    Geometry(center=Pose(x=1, y=2, z=3, o_x=2, o_y=3, o_z=4, theta=20), capsule=Capsule(radius_mm=3, length_mm=8)),
]

MODELS_3D = {
    "base_link": Mesh(content_type="ply", mesh=b"\x00\x01"),
    "link_1": Mesh(content_type="ply", mesh=b"\x02\x03"),
}


class MockArm(Arm):
    def __init__(self, name: str):
        self.position = Pose(x=1, y=2, z=3, o_x=2, o_y=3, o_z=4, theta=20)
        self.joint_positions = JointPositions(values=[0, 0, 0, 0, 0, 0])
        self.is_stopped = True
        self.kinematics = (KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA, b"\x00\x01\x02", {})
        self.geometries = GEOMETRIES
        self.extra = None
        self.timeout: Optional[float] = None
        self.waypoints: List[JointPositions] = []
        self.move_options: Optional[MoveOptions] = None
        self.streamed_points: List[Arm.TrajectoryPoint] = []
        self.models_3d = MODELS_3D
        super().__init__(name)

    async def get_end_position(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Pose:
        self.extra = extra
        self.timeout = timeout
        return self.position

    async def move_to_position(
        self,
        pose: Pose,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.position = pose
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout

    async def get_joint_positions(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> JointPositions:
        self.extra = extra
        self.timeout = timeout
        return self.joint_positions

    async def move_to_joint_positions(
        self, positions: JointPositions, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ):
        self.joint_positions = positions
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout

    async def move_through_joint_positions(
        self,
        positions: List[JointPositions],
        options: Optional[MoveOptions] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.waypoints = list(positions)
        self.move_options = options
        if self.waypoints:
            self.joint_positions = self.waypoints[-1]
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout

    async def move_through_joint_positions_streamed(  # type: ignore
        self,
        batches: AsyncIterator[List[Arm.TrajectoryPoint]],
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> AsyncIterator[Arm.TrajectoryUpdate]:
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout
        self.streamed_points = []
        async for batch in batches:
            for point in batch:
                self.streamed_points.append(point)
                self.joint_positions = JointPositions(values=point.positions)
            # Acknowledge each batch with one update, as a real driver would.
            yield Arm.TrajectoryUpdate()
        self.is_stopped = True

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def stop(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.is_stopped = True
        self.extra = extra
        self.timeout = timeout

    async def is_moving(self) -> bool:
        return not self.is_stopped

    async def get_kinematics(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicsReturn:
        self.include_collision_meshes = include_collision_meshes
        self.include_visual_meshes = include_visual_meshes
        self.extra = extra
        self.timeout = timeout
        return self.kinematics

    async def get_kinematic_model(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicModel:
        model = getattr(self, "kinematic_model", None)
        if model is None:
            raise MethodNotImplementedError("get_kinematic_model")
        self.include_collision_meshes = include_collision_meshes
        self.include_visual_meshes = include_visual_meshes
        self.extra = extra
        self.timeout = timeout
        return model

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def set_manual_mode(
        self, manual_mode: bool, enabled_for: int = 0, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ):
        raise NotImplementedError()

    async def get_manual_mode(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> bool:
        raise NotImplementedError()

    async def get_properties(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Arm.Properties:
        self.extra = extra
        self.timeout = timeout
        return Arm.Properties(support_manual_mode=False, support_cartesian_commands=True)

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockJointGroup(JointGroup):
    def __init__(self, name: str):
        self.joint_positions = JointGroupPositions(values=[0, 0])
        self.is_stopped = True
        self.kinematics = (
            KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA,
            b"\x00\x01\x02",
            {},
            KinematicModel(name=name, joints=[KinematicJoint(id="pan"), KinematicJoint(id="tilt")], output_frames=["end"]),
        )
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.extra: Optional[Dict[str, Any]] = None
        self.timeout: Optional[float] = None
        self.waypoints: List[JointGroupPositions] = []
        self.move_options: Optional[JointGroupMoveOptions] = None
        self.include_collision_meshes = False
        self.include_visual_meshes = False
        self.kinematic_model: Optional[KinematicModel] = None
        super().__init__(name)

    async def get_joint_positions(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> JointGroupPositions:
        self.extra = extra
        self.timeout = timeout
        return self.joint_positions

    async def move_to_joint_positions(
        self,
        positions: JointGroupPositions,
        options: Optional[JointGroupMoveOptions] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.joint_positions = positions
        self.move_options = options
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout

    async def move_through_joint_positions(
        self,
        positions: List[JointGroupPositions],
        options: Optional[JointGroupMoveOptions] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.waypoints = list(positions)
        self.move_options = options
        if self.waypoints:
            self.joint_positions = self.waypoints[-1]
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout

    async def stop(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.is_stopped = True
        self.extra = extra
        self.timeout = timeout

    async def is_moving(self) -> bool:
        return not self.is_stopped

    async def get_kinematics(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Tuple[KinematicsFileFormat.ValueType, bytes, Mapping[str, Mesh], KinematicModel]:
        self.include_collision_meshes = include_collision_meshes
        self.extra = extra
        self.timeout = timeout
        return self.kinematics

    async def get_kinematic_model(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicModel:
        if self.kinematic_model is None:
            raise MethodNotImplementedError("get_kinematic_model")
        self.include_collision_meshes = include_collision_meshes
        self.include_visual_meshes = include_visual_meshes
        self.extra = extra
        self.timeout = timeout
        return self.kinematic_model

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockAudioIn(AudioIn):
    def __init__(self, name: str, properties: AudioIn.Properties):
        super().__init__(name)
        self.properties = properties
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.timeout: Optional[float] = None
        self.extra: Optional[Dict[str, Any]] = None

    async def get_audio(
        self, codec: str, duration_seconds: float, previous_timestamp_ns: int, *, timeout: Optional[float] = None, **kwargs
    ) -> StreamWithIterator[GetAudioResponse]:
        self.timeout = timeout

        async def read() -> AsyncIterator[GetAudioResponse]:
            for sequence in range(2):
                start_ts = previous_timestamp_ns + (sequence + 1) * 1_000_000_000
                end_ts = start_ts + 1_000_000_000
                yield GetAudioResponse(
                    audio=AudioChunk(
                        audio_data=b"mock-audio-data",
                        audio_info=AudioInfo(
                            codec=codec,
                            sample_rate_hz=self.properties.sample_rate_hz,
                            num_channels=self.properties.num_channels,
                        ),
                        start_timestamp_nanoseconds=start_ts,
                        end_timestamp_nanoseconds=end_ts,
                        sequence=sequence,
                    )
                )

        return StreamWithIterator(read())

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> AudioIn.Properties:
        self.timeout = timeout
        return self.properties

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d


class MockAudioOut(AudioOut):
    def __init__(self, name: str, properties: AudioOut.Properties):
        super().__init__(name)
        self.play_called = False
        self.play_stream_called = False
        self.properties = properties
        self.last_audio_data = None
        self.last_audio_info = None
        self.streamed_chunks: List[bytes] = []
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.timeout: Optional[float] = None
        self.extra: Optional[Dict[str, Any]] = None
        self.last_streamed_info: Optional[AudioInfo] = None

    async def play(
        self,
        data: bytes,
        info: Optional[AudioInfo] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> None:
        self.play_called = True
        self.last_audio_data = data
        self.last_audio_info = info

    async def play_stream(
        self,
        info: AudioInfo,
        chunks,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> None:
        self.play_stream_called = True
        self.last_streamed_info = info
        self.streamed_chunks = []
        async for chunk in chunks:
            self.streamed_chunks.append(chunk)

    async def get_properties(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.timeout = timeout
        return self.properties

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return command

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d


class MockBase(Base):
    def __init__(self, name: str):
        self.position = 0
        self.angle = 0
        self.stopped = True
        self.linear_pwr = Vector3(x=0, y=0, z=0)
        self.angular_pwr = Vector3(x=0, y=0, z=0)
        self.linear_vel = Vector3(x=0, y=0, z=0)
        self.angular_vel = Vector3(x=0, y=0, z=0)
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.extra: Optional[Dict[str, Any]] = None
        self.timeout: Optional[float] = None
        self.props = Base.Properties(1.0, 2.0, 3.0)
        super().__init__(name)

    async def move_straight(
        self, distance: int, velocity: float, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ):
        if distance == 0 or velocity == 0:
            return await self.stop()

        if velocity > 0:
            self.position += distance
        else:
            self.position -= distance

        self.stopped = False
        self.extra = extra
        self.timeout = timeout

    async def spin(
        self, angle: float, velocity: float, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ):
        if angle == 0 or velocity == 0:
            return await self.stop()

        if velocity > 0:
            self.angle += angle
        else:
            self.angle -= angle

        self.stopped = False
        self.extra = extra
        self.timeout = timeout

    async def set_velocity(
        self, linear: Vector3, angular: Vector3, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ):
        self.linear_vel = linear
        self.angular_vel = angular
        self.extra = extra
        self.timeout = timeout

    async def set_power(
        self, linear: Vector3, angular: Vector3, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ):
        self.linear_pwr = linear
        self.angular_pwr = angular
        self.extra = extra

    async def stop(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.stopped = True
        self.extra = extra
        self.timeout = timeout

    async def is_moving(self) -> bool:
        return not self.stopped

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Base.Properties:
        self.timeout = timeout
        return self.props

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockAnalog(Board.Analog):
    def __init__(self, name: str, value: int, min_range: float, max_range: float, step_size: float):
        self.value = self.Value(value=value, min_range=min_range, max_range=max_range, step_size=step_size)
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def read(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Board.Analog.Value:
        self.extra = extra
        self.timeout = timeout
        return self.value

    async def write(self, value: int, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.extra = extra
        self.timeout = timeout
        self.value.value = value


class MockDigitalInterrupt(Board.DigitalInterrupt):
    def __init__(self, name: str):
        self.high = False
        self.val = 182
        super().__init__(name)

    async def value(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> int:
        return self.val


class MockGPIOPin(Board.GPIOPin):
    def __init__(self, name: str):
        self.high = False
        self.pwm = 0.0
        self.pwm_freq = 0
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def get(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> bool:
        self.extra = extra
        self.timeout = timeout
        return self.high

    async def set(self, high: bool, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.high = high
        self.extra = extra
        self.timeout = timeout

    async def get_pwm(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        self.extra = extra
        self.timeout = timeout
        return self.pwm

    async def set_pwm(self, duty_cycle: float, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.pwm = duty_cycle
        self.extra = extra
        self.timeout = timeout

    async def get_pwm_frequency(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> int:
        self.extra = extra
        self.timeout = timeout
        return self.pwm_freq

    async def set_pwm_frequency(self, frequency: int, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.pwm_freq = frequency
        self.extra = extra
        self.timeout = timeout


class MockBoard(Board):
    def __init__(
        self,
        name: str,
        analogs: Dict[str, Board.Analog],
        digital_interrupts: Dict[str, Board.DigitalInterrupt],
        gpio_pins: Dict[str, Board.GPIOPin],
    ):
        self.analogs = analogs
        self.digital_interrupts = digital_interrupts
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.gpios = gpio_pins
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def analog_by_name(self, name: str) -> Board.Analog:
        try:
            return self.analogs[name]
        except KeyError:
            raise ResourceNotFoundError("Board.Analog", name)

    async def digital_interrupt_by_name(self, name: str) -> Board.DigitalInterrupt:
        try:
            return self.digital_interrupts[name]
        except KeyError:
            raise ResourceNotFoundError("Board.DigitalInterrupt", name)

    async def gpio_pin_by_name(self, name: str) -> Board.GPIOPin:
        try:
            return self.gpios[name]
        except KeyError:
            raise ResourceNotFoundError("Board.GPIOPin", name)

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}

    async def set_power_mode(
        self,
        mode: PowerMode.ValueType,
        duration: Optional[timedelta] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.extra = extra
        self.timeout = timeout
        self.power_mode = mode
        self.power_mode_duration = duration

    async def stream_ticks(self, interrupts: List[Board.DigitalInterrupt], *, timeout: Optional[float] = None, **kwargs):
        async def read() -> AsyncIterator[Tick]:
            yield Tick(pin_name=interrupts[0].name, high=True, time=1000)

        return StreamWithIterator(read())


class MockCamera(Camera):
    def __init__(self, name: str):
        self.image = ViamImage(b"data", CameraMimeType.PNG)
        self.geometries = GEOMETRIES
        self.point_cloud = b"THIS IS A POINT CLOUD"
        self.extra = None
        self.props = Camera.Properties(
            supports_pcd=False,
            intrinsic_parameters=IntrinsicParameters(width_px=1, height_px=2, focal_x_px=3, focal_y_px=4, center_x_px=5, center_y_px=6),
            distortion_parameters=DistortionParameters(model="no_distortion"),
            mime_types=[CameraMimeType.PNG, CameraMimeType.JPEG],
            frame_rate=10.0,
        )
        self.timeout: Optional[float] = None
        ts = Timestamp()
        ts.FromDatetime(datetime(1970, 1, 1))
        self.metadata = ResponseMetadata(captured_at=ts)
        super().__init__(name)

    async def get_images(self, timeout: Optional[float] = None, **kwargs) -> Tuple[List[NamedImage], ResponseMetadata]:
        self.timeout = timeout
        return [NamedImage(self.name, self.image.data, self.image.mime_type)], self.metadata

    async def get_point_cloud(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[bytes, str]:
        self.extra = extra
        self.timeout = timeout
        return self.point_cloud, CameraMimeType.PCD

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Camera.Properties:
        self.timeout = timeout
        return self.props

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Dict[str, Any]:
        return {}


class MockEncoder(Encoder):
    def __init__(self, name: str):
        self.position: float = 0
        self.position_type = PositionType.POSITION_TYPE_TICKS_COUNT
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.extra = None
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def reset_position(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.position = 0
        self.extra = extra
        self.timeout = timeout

    async def get_position(
        self,
        position_type: Optional[PositionType.ValueType] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Tuple[float, PositionType.ValueType]:
        self.extra = extra
        self.timeout = timeout
        return self.position, self.position_type

    async def get_properties(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Encoder.Properties:
        self.extra = extra
        self.timeout = timeout
        return Encoder.Properties(ticks_count_supported=True, angle_degrees_supported=False)

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockGantry(Gantry):
    def __init__(self, name: str, position: List[float], lengths: List[float]):
        self.position = position
        self.lengths = lengths
        self.is_stopped = True
        self.kinematics = (KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA, b"\x00\x01\x02", {})
        self.extra = None
        self.homed = True
        self.speeds = Optional[List[float]]
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def get_position(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> List[float]:
        self.extra = extra
        self.timeout = timeout
        return self.position

    async def move_to_position(
        self,
        positions: List[float],
        speeds: List[float],
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.position = positions
        self.speeds = speeds
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout

    async def home(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> bool:
        self.homed = True
        self.extra = extra
        self.timeout = timeout
        return self.homed

    async def get_lengths(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> List[float]:
        self.extra = extra
        self.timeout = timeout
        return self.lengths

    async def stop(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.extra = extra
        self.is_stopped = True
        self.timeout = timeout

    async def is_moving(self) -> bool:
        return not self.is_stopped

    async def get_kinematics(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicsReturn:
        self.include_collision_meshes = include_collision_meshes
        self.include_visual_meshes = include_visual_meshes
        self.extra = extra
        self.timeout = timeout
        return self.kinematics

    async def get_kinematic_model(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicModel:
        model = getattr(self, "kinematic_model", None)
        if model is None:
            raise MethodNotImplementedError("get_kinematic_model")
        self.include_collision_meshes = include_collision_meshes
        self.include_visual_meshes = include_visual_meshes
        self.extra = extra
        self.timeout = timeout
        return model

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockGenericComponent(GenericComponent):
    timeout: Optional[float] = None
    geometries = GEOMETRIES
    models_3d = MODELS_3D

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        self.timeout = timeout
        return {key: True for key in command.keys()}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockGripper(Gripper):
    def __init__(self, name: str):
        self.opened = False
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.kinematics = (KinematicsFileFormat.KINEMATICS_FILE_FORMAT_SVA, b"\x00\x01\x02", {})
        self.holding_something = False
        self.extra = None
        self.is_stopped = True
        self.timeout: Optional[float] = None
        self.current_inputs = [0.5, 0.7]
        self.percent_open = 0.0
        self.percent_open_supported = True
        super().__init__(name)

    async def open(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.opened = True
        self.is_stopped = False
        self.extra = extra
        self.timeout = timeout

    async def grab(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> bool:
        self.opened = False
        self.is_stopped = False
        self.timeout = timeout
        self.extra = extra
        self.holding_something = choice([True, False])
        return self.holding_something

    async def is_holding_something(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Gripper.HoldingStatus:
        self.timeout = timeout
        self.extra = extra
        return Gripper.HoldingStatus(self.holding_something)

    async def stop(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.is_stopped = True
        self.extra = extra
        self.timeout = timeout

    async def is_moving(self) -> bool:
        return not self.is_stopped

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def get_kinematics(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicsReturn:
        self.include_collision_meshes = include_collision_meshes
        self.include_visual_meshes = include_visual_meshes
        self.extra = extra
        self.timeout = timeout
        return self.kinematics

    async def get_kinematic_model(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> KinematicModel:
        model = getattr(self, "kinematic_model", None)
        if model is None:
            raise MethodNotImplementedError("get_kinematic_model")
        self.include_collision_meshes = include_collision_meshes
        self.include_visual_meshes = include_visual_meshes
        self.extra = extra
        self.timeout = timeout
        return model

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}

    async def get_current_inputs(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> List[float]:
        self.extra = extra
        self.timeout = timeout
        return self.current_inputs

    async def go_to_inputs(self, values: List[float], *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.current_inputs = values
        self.extra = extra
        self.timeout = timeout

    async def set_percent_open(
        self, percent_open: float, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ):
        self.percent_open = percent_open
        self.extra = extra
        self.timeout = timeout

    async def get_percent_open(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        self.extra = extra
        self.timeout = timeout
        return self.percent_open

    async def get_properties(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Gripper.Properties:
        self.extra = extra
        self.timeout = timeout
        return Gripper.Properties(percent_open_supported=self.percent_open_supported)


class MockInputController(Controller):
    def __init__(self, name: str):
        super().__init__(name)
        self.events: Dict[Control, Event] = {}
        self.callbacks: Dict[Control, Dict[EventType, Optional[ControlFunction]]] = {}
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.timeout: Optional[float] = None
        self.extra = None
        self.reg_extra = None

    async def get_controls(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> List[Control]:
        self.extra = extra
        self.timeout = timeout
        return [
            Control.ABSOLUTE_X,
            Control.ABSOLUTE_Y,
            Control.ABSOLUTE_Z,
            Control.ABSOLUTE_RX,
            Control.ABSOLUTE_RY,
            Control.ABSOLUTE_RZ,
            Control.ABSOLUTE_HAT0_X,
            Control.ABSOLUTE_HAT0_Y,
            Control.BUTTON_SOUTH,
            Control.BUTTON_EAST,
            Control.BUTTON_WEST,
            Control.BUTTON_NORTH,
            Control.BUTTON_LT,
            Control.BUTTON_RT,
            Control.BUTTON_L_THUMB,
            Control.BUTTON_R_THUMB,
            Control.BUTTON_SELECT,
            Control.BUTTON_START,
            Control.BUTTON_MENU,
            Control.BUTTON_RECORD,
            Control.BUTTON_E_STOP,
        ]

    async def get_events(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Dict[Control, Event]:
        self.extra = extra
        self.timeout = timeout
        return self.events

    def register_control_callback(
        self,
        control: Control,
        triggers: List[EventType],
        function: Optional[ControlFunction],
        extra: Optional[Dict[str, Any]] = None,
        **kwargs,
    ):
        self.callbacks[control] = {trigger: function for trigger in triggers}
        self.reg_extra = extra

    async def trigger_event(self, event: Event, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.events[event.control] = event
        self.extra = extra
        self.timeout = timeout
        callback = self.callbacks.get(event.control, {}).get(event.event)
        if callback:
            callback(event)

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockMotor(Motor):
    def __init__(self, name: str):
        self.position: float = 0
        self.power = 0
        self.powered = False
        self.geometries = GEOMETRIES
        self.extra = None
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def set_power(
        self,
        power: float,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.power = power
        self.powered = power != 0
        self.extra = extra
        self.timeout = timeout

    async def go_for(
        self,
        rpm: float,
        revolutions: float,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        if rpm > 0:
            self.position += revolutions
        if rpm < 0:
            self.position -= revolutions
        self.powered = False
        self.extra = extra
        self.timeout = timeout

    async def go_to(
        self,
        rpm: float,
        position_revolutions: float,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        if rpm != 0:
            self.position = position_revolutions
        self.powered = False
        self.extra = extra
        self.timeout = timeout

    async def set_rpm(
        self,
        rpm: float,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.powered = True
        self.extra = extra
        self.timeout = timeout

    async def reset_zero_position(
        self,
        offset: float,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        self.offset = offset
        self.powered = False
        self.extra = extra
        self.timeout = timeout

    async def get_position(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> float:
        self.extra = extra
        self.timeout = timeout
        return self.position

    async def get_properties(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Motor.Properties:
        self.extra = extra
        self.timeout = timeout
        return Motor.Properties(position_reporting=True)

    async def stop(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ):
        await self.set_power(0)
        self.timeout = timeout
        self.extra = extra

    async def is_powered(
        self,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Tuple[bool, float]:
        self.extra = extra
        self.timeout = timeout
        return self.powered, self.power

    async def is_moving(self) -> bool:
        return self.powered

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockMovementSensor(MovementSensor):
    def __init__(
        self,
        name: str,
        coordinates: GeoPoint,
        altitude: float,
        lin_vel: Vector3,
        ang_vel: Vector3,
        lin_acc: Vector3,
        heading: float,
        orientation: Orientation,
        properties: MovementSensor.Properties,
        accuracy: MovementSensor.Accuracy,
        readings: Mapping[str, float],
    ):
        super().__init__(name)
        self.coordinates = coordinates
        self.altitude = altitude
        self.lin_vel = lin_vel
        self.ang_vel = ang_vel
        self.lin_acc = lin_acc
        self.heading = heading
        self.orientation = orientation
        self.properties = properties
        self.accuracy = accuracy
        self.readings = readings
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.extra: Optional[Dict[str, Any]] = None
        self.timeout: Optional[float] = None

    async def get_position(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[GeoPoint, float]:
        self.extra = extra
        self.timeout = timeout
        return (self.coordinates, self.altitude)

    async def get_linear_velocity(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Vector3:
        self.extra = extra
        self.timeout = timeout
        return self.lin_vel

    async def get_angular_velocity(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Vector3:
        self.extra = extra
        self.timeout = timeout
        return self.ang_vel

    async def get_linear_acceleration(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Vector3:
        self.extra = extra
        self.timeout = timeout
        return self.lin_acc

    async def get_compass_heading(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        self.extra = extra
        self.timeout = timeout
        return self.heading

    async def get_orientation(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Orientation:
        self.extra = extra
        self.timeout = timeout
        return self.orientation

    async def get_properties(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Properties:
        self.extra = extra
        self.timeout = timeout
        return self.properties

    async def get_accuracy(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Accuracy:
        self.extra = extra
        self.timeout = timeout
        return self.accuracy

    async def get_readings(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, float]:
        self.extra = extra
        self.timeout = timeout
        return self.readings

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


@dataclass
class MockPose:
    X: float
    Y: float
    Z: float
    o_X: float
    o_Y: float
    o_Z: float
    theta: float

    def to_pose_in_frame(self, frame_name: str):
        pose = Pose(x=self.X, y=self.Y, z=self.Z, o_x=self.o_X, o_y=self.o_Y, o_z=self.o_Z, theta=self.theta)
        return PoseInFrame(reference_frame=frame_name, pose=pose)


class MockPoseTracker(PoseTracker):
    def __init__(self, name: str, poses: List[MockPose]):
        pose_map: Dict[str, MockPose] = {}
        for idx, pose in enumerate(poses):
            pose_map[str(idx)] = pose
        self.poses_result = pose_map
        self.name = name
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.timeout: Optional[float] = None
        self.extra: Optional[Mapping[str, Any]] = None

    async def get_poses(
        self,
        body_names: List[str],
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Dict[str, PoseInFrame]:
        result: Dict[str, PoseInFrame] = {}
        for name, pose in self.poses_result.items():
            result[name] = pose.to_pose_in_frame(name)
        self.timeout = timeout
        self.extra = extra
        return result

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockPowerSensor(PowerSensor):
    def __init__(
        self,
        name: str,
        voltage: float,
        current: float,
        is_ac: bool,
        power: float,
        readings: Mapping[str, float],
        battery_percent: float = 0,
        is_charging: bool = False,
    ):
        super().__init__(name)
        self.voltage = voltage
        self.current = current
        self.is_ac = is_ac
        self.power = power
        self.readings = readings
        self.battery_percent = battery_percent
        self.is_charging = is_charging
        self.geometries = GEOMETRIES
        self.extra: Optional[Dict[str, Any]] = None
        self.timeout: Optional[float] = None

    async def get_voltage(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Tuple[float, bool]:
        self.extra = extra
        self.timeout = timeout
        return (self.voltage, self.is_ac)

    async def get_current(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Tuple[float, bool]:
        self.extra = extra
        self.timeout = timeout
        return (self.current, self.is_ac)

    async def get_power(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        self.extra = extra
        self.timeout = timeout
        return self.power

    async def get_readings(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, float]:
        self.extra = extra
        self.timeout = timeout
        return self.readings

    async def get_battery_percent(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[float, bool]:
        self.extra = extra
        self.timeout = timeout
        return (self.battery_percent, self.is_charging)

    async def get_properties(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> PowerSensor.Properties:
        self.extra = extra
        self.timeout = timeout
        return PowerSensor.Properties(is_battery_percent_supported=True, is_charging_supported=True)

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockSensor(Sensor):
    def __init__(self, name: str, result: Mapping[str, Any] = {"a": 0, "b": {"foo": "bar"}, "c": [1, 8, 2], "d": "Hello world!"}):
        self.readings = result
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.extra: Optional[Mapping[str, Any]] = None
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def get_readings(
        self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Mapping[str, SensorReading]:
        self.extra = extra
        self.timeout = timeout
        return self.readings

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockServo(Servo):
    def __init__(self, name: str):
        self.angle = 0
        self.is_stopped = True
        self.geometries = GEOMETRIES
        self.models_3d = MODELS_3D
        self.timeout: Optional[float] = None
        self.extra: Optional[Mapping[str, Any]] = None
        super().__init__(name)

    async def move(self, angle: int, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.extra = extra
        self.angle = angle
        self.is_stopped = False
        self.timeout = timeout

    async def get_position(self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> int:
        self.extra = extra
        self.timeout = timeout
        return self.angle

    async def stop(self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs):
        self.extra = extra
        self.is_stopped = True
        self.timeout = timeout

    async def is_moving(self) -> bool:
        return not self.is_stopped

    async def get_geometries(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> List[Geometry]:
        self.extra = extra
        self.timeout = timeout
        return self.geometries

    async def get_3d_models(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None) -> Mapping[str, Mesh]:
        self.extra = extra
        self.timeout = timeout
        return self.models_3d

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockSwitch(Switch):
    def __init__(self, name: str, number_of_positions: int = 3, labels: Sequence[str] = ["a", "b", "c"], position: int = 0):
        if labels:
            assert number_of_positions == len(labels), "Label length must equal number of positions"
        self.number_of_positions = number_of_positions
        self.labels = labels
        self.position = position
        self.timeout: Optional[float] = None
        self.extra: Optional[Mapping[str, Any]] = None
        super().__init__(name)

    async def get_position(self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> int:
        self.extra = extra
        self.timeout = timeout
        return self.position

    async def get_number_of_positions(
        self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[int, Sequence[str]]:
        self.extra = extra
        self.timeout = timeout
        return (self.number_of_positions, self.labels)

    async def set_position(
        self, position: int, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> None:
        self.extra = extra
        self.timeout = timeout
        self.position = position

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockButton(Button):
    def __init__(self, name: str):
        self.pushed = False
        self.timeout: Optional[float] = None
        self.extra: Optional[Mapping[str, Any]] = None
        super().__init__(name)

    async def push(self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> None:
        self.extra = extra
        self.timeout = timeout
        self.pushed = True

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}
