#!/usr/bin/env python3
"""
A module with two models that each serve more than one API as a single resource.

- ``CameraSensor`` is one class that is both a sensor and a camera. The two APIs share no conflicting methods,
  so plain inheritance is enough. It is defined with ``register=False`` and registered under both APIs below.
- ``viam:multi-api-example:camera-imu`` is a camera and a movement sensor. Both APIs define ``get_properties``
  with different return types, so one class cannot be both. Each API gets its own small class that forwards
  to the shared device, and ``compose`` joins them into one resource.
"""

import asyncio
from typing import Any, Dict, Mapping, Optional, Sequence, Tuple

from viam.components.camera import Camera
from viam.components.movement_sensor import MovementSensor
from viam.components.sensor import Sensor
from viam.media.video import CameraMimeType, NamedImage
from viam.module.module import Module
from viam.proto.app.robot import ComponentConfig
from viam.proto.common import GeoPoint, Orientation, ResourceName, ResponseMetadata, Vector3
from viam.resource import MultiAPIResource, compose
from viam.resource.base import ResourceBase
from viam.resource.easy_resource import EasyResource
from viam.resource.registry import Registry, ResourceCreatorRegistration
from viam.resource.types import Model, ModelFamily
from viam.utils import SensorReading

# A 1x1 PNG, so the cameras have something to return.
PIXEL = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c489"
    "0000000d49444154789c6360606060000000050001a5f645400000000049454e44ae426082"
)


class CameraSensor(Sensor, Camera, EasyResource, register=False):
    """One device that reports readings and images.

    EasyResource on its own registers a model under one API, so this class skips that and is registered under both
    APIs at the bottom of the file.
    """

    MODEL = "viam:multi-api-example:camera-sensor"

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
        return [NamedImage("color", PIXEL, CameraMimeType.PNG)], ResponseMetadata()

    async def get_point_cloud(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[bytes, str]:
        raise NotImplementedError()

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Camera.Properties:
        return Camera.Properties(supports_pcd=False, mime_types=[CameraMimeType.PNG])


class Device:
    """The state shared by the camera and the movement sensor of the camera-imu model."""

    def __init__(self, name: str):
        self.name = name
        self.heading = 90.0


class DeviceCamera(Camera):
    """The camera API of the device."""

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
        return [NamedImage("color", PIXEL, CameraMimeType.PNG)], ResponseMetadata()

    async def get_point_cloud(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[bytes, str]:
        raise NotImplementedError()

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Camera.Properties:
        return Camera.Properties(supports_pcd=False, mime_types=[CameraMimeType.PNG])


class DeviceMovementSensor(MovementSensor):
    """The movement sensor API of the device."""

    def __init__(self, device: Device):
        super().__init__(device.name)
        self.device = device

    async def get_compass_heading(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        return self.device.heading

    async def get_properties(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Properties:
        return MovementSensor.Properties(
            linear_acceleration_supported=False,
            angular_velocity_supported=False,
            orientation_supported=False,
            position_supported=False,
            compass_heading_supported=True,
            linear_velocity_supported=False,
        )

    async def get_position(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[GeoPoint, float]:
        raise NotImplementedError()

    async def get_linear_velocity(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Vector3:
        raise NotImplementedError()

    async def get_angular_velocity(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Vector3:
        raise NotImplementedError()

    async def get_linear_acceleration(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Vector3:
        raise NotImplementedError()

    async def get_orientation(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Orientation:
        raise NotImplementedError()

    async def get_accuracy(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Accuracy:
        raise NotImplementedError()


CAMERA_IMU_MODEL = Model(ModelFamily("viam", "multi-api-example"), "camera-imu")


def new_camera_imu(config: ComponentConfig, dependencies: Mapping[ResourceName, ResourceBase]) -> MultiAPIResource:
    device = Device(config.name)
    return compose({Camera: DeviceCamera(device), MovementSensor: DeviceMovementSensor(device)})


Registry.register_multi_api(
    [Sensor.API, Camera.API],
    CameraSensor.MODEL,
    ResourceCreatorRegistration(CameraSensor.new, CameraSensor.validate_config),  # pyright: ignore [reportArgumentType]
)

Registry.register_multi_api(
    [Camera.API, MovementSensor.API],
    CAMERA_IMU_MODEL,
    ResourceCreatorRegistration(new_camera_imu),  # pyright: ignore [reportArgumentType]
)


if __name__ == "__main__":
    asyncio.run(Module.run_from_registry())
