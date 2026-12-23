#!/usr/bin/env python3
"""
A module with two models that each serve more than one API as a single resource.

- ``CameraSensor`` is one class that is both a sensor and a camera. The two APIs share no conflicting methods,
  so plain inheritance is enough. ``multi_api=True`` registers it under both.
- ``viam:multi-api-example:camera-imu`` is a camera and a movement sensor. Both APIs define ``get_properties``
  with different return types, so one class cannot be both. One ``Device`` holds the state and behavior, each
  API gets a small class that forwards to it, and ``compose`` joins them into one resource.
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
from viam.utils import SensorReading, ValueTypes

# A 1x1 PNG, so the cameras have something to return.
PIXEL = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c489"
    "0000000d49444154789c6360606060000000050001a5f645400000000049454e44ae426082"
)


class CameraSensor(Sensor, Camera, EasyResource, multi_api=True):
    """One device that reports readings and images.

    EasyResource on its own registers a model under the first API it inherits. ``multi_api=True`` registers it under
    both, as one resource.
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
    """The one device behind the camera-imu model: its state, its behavior, and the one do_command and status.

    It implements no API itself. ``do_command`` and ``get_status`` reach a multi-API resource through one object only,
    the one serving its first API, so they live here, where the behavior of both APIs is in reach. The two
    ``get_properties`` methods live here under different names.
    """

    def __init__(self, name: str):
        self.name = name
        self.heading = 90.0
        self.closed = False

    # The one do_command. Everything below is in scope, so a command can use both APIs.
    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        if command.get("cmd") == "snapshot_and_heading":
            images, _ = await self.get_images()
            return {"images": len(images), "heading": await self.get_compass_heading()}
        return dict(command)

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"ok": not self.closed}

    # Camera behavior

    async def get_images(
        self,
        *,
        filter_source_names: Optional[Sequence[str]] = None,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Tuple[Sequence[NamedImage], ResponseMetadata]:
        return [NamedImage("color", PIXEL, CameraMimeType.PNG)], ResponseMetadata()

    def camera_properties(self) -> Camera.Properties:
        return Camera.Properties(supports_pcd=False, mime_types=[CameraMimeType.PNG])

    # Movement sensor behavior

    async def get_compass_heading(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        return self.heading

    def movement_sensor_properties(self) -> MovementSensor.Properties:
        return MovementSensor.Properties(
            linear_acceleration_supported=False,
            angular_velocity_supported=False,
            orientation_supported=False,
            position_supported=False,
            compass_heading_supported=True,
            linear_velocity_supported=False,
        )

    async def close(self):
        # Both API classes forward close here, so this runs once per API. Only the first call does anything.
        if self.closed:
            return
        self.closed = True


class DeviceCamera(Camera):
    """The camera API of the device. It holds no logic of its own: what the device can do, it forwards."""

    def __init__(self, device: Device):
        super().__init__(device.name)
        self.device = device

    # What every API shares goes to the device. Forward all three from every API class, or the APIs drift apart.

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return await self.device.do_command(command, timeout=timeout, **kwargs)

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return await self.device.get_status(timeout=timeout, **kwargs)

    async def close(self):
        await self.device.close()

    # The camera API

    async def get_images(
        self,
        *,
        filter_source_names: Optional[Sequence[str]] = None,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Tuple[Sequence[NamedImage], ResponseMetadata]:
        return await self.device.get_images(filter_source_names=filter_source_names, extra=extra, timeout=timeout, **kwargs)

    async def get_point_cloud(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Tuple[bytes, str]:
        raise NotImplementedError()

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Camera.Properties:
        return self.device.camera_properties()


class DeviceMovementSensor(MovementSensor):
    """The movement sensor API of the device. Like DeviceCamera, it only forwards."""

    def __init__(self, device: Device):
        super().__init__(device.name)
        self.device = device

    # What every API shares goes to the device, the same three as DeviceCamera.

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return await self.device.do_command(command, timeout=timeout, **kwargs)

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return await self.device.get_status(timeout=timeout, **kwargs)

    async def close(self):
        await self.device.close()

    # The movement sensor API

    async def get_compass_heading(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> float:
        return await self.device.get_compass_heading(extra=extra, timeout=timeout, **kwargs)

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

    async def get_properties(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Properties:
        return self.device.movement_sensor_properties()

    async def get_accuracy(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> MovementSensor.Accuracy:
        raise NotImplementedError()


CAMERA_IMU_MODEL = Model(ModelFamily("viam", "multi-api-example"), "camera-imu")


def new_camera_imu(config: ComponentConfig, dependencies: Mapping[ResourceName, ResourceBase]) -> MultiAPIResource:
    device = Device(config.name)
    return compose(Camera.as_sub(DeviceCamera(device)), MovementSensor.as_sub(DeviceMovementSensor(device)))


Registry.register_multi_api(
    [Camera.API, MovementSensor.API],
    CAMERA_IMU_MODEL,
    ResourceCreatorRegistration(new_camera_imu),  # pyright: ignore [reportArgumentType]
)


if __name__ == "__main__":
    asyncio.run(Module.run_from_registry())
