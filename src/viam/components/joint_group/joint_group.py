import abc
from collections.abc import AsyncIterator, Mapping
from typing import Any, Final

from viam.components import KinematicsReturn
from viam.components.component_base import ComponentBase
from viam.errors import MethodNotImplementedError
from viam.proto.common import Mesh
from viam.proto.component.jointgroup import JointPositions, MoveOptions
from viam.resource.types import API, RESOURCE_NAMESPACE_RDK, RESOURCE_TYPE_COMPONENT


class JointGroup(ComponentBase):
    """
    JointGroup represents a jointed chain with no end effector of its own, such as a humanoid's
    head, torso or legs, or a pan-tilt mount.

    Joints are addressed by position: every ``JointPositions`` holds one value per joint, in the
    order ``get_kinematics`` lists them in its ``KinematicModel``'s joints. Revolute values are in
    degrees, prismatic values in mm.

    This acts as an abstract base class for any drivers representing specific joint group
    implementations. This cannot be used on its own. If the ``__init__()`` function is
    overridden, it must call the ``super().__init__()`` function.

    ::

        from viam.components.joint_group import JointGroup, JointPositions, MoveOptions
    """

    API: Final = API(RESOURCE_NAMESPACE_RDK, RESOURCE_TYPE_COMPONENT, "joint_group")  # pyright: ignore [reportIncompatibleVariableOverride]

    @abc.abstractmethod
    async def get_joint_positions(
        self,
        *,
        extra: dict[str, Any] | None = None,
        timeout: float | None = None,
        **kwargs,
    ) -> JointPositions:
        """
        Get the position of every joint in the group.

        ::

            head = JointGroup.from_robot(robot=machine, name="head")
            positions = await head.get_joint_positions()

        Returns:
            JointPositions: one value per joint, in ``get_kinematics`` model order.
        """
        ...

    @abc.abstractmethod
    async def move_to_joint_positions(
        self,
        positions: JointPositions,
        options: MoveOptions | None = None,
        *,
        extra: dict[str, Any] | None = None,
        timeout: float | None = None,
        **kwargs,
    ):
        """
        Move every joint in the group to ``positions``, obeying the limits in ``options``.

        ::

            head = JointGroup.from_robot(robot=machine, name="head")
            await head.move_to_joint_positions(JointPositions(values=[20.0, -10.0]), MoveOptions(max_vel_degs_per_sec=30.0))

        Args:
            positions (JointPositions): one value per joint, in ``get_kinematics`` model order.
            options (Optional[MoveOptions]): optional ceilings. ``None`` requests no limits. As on
                ``Arm.move_through_joint_positions``, scalar fields have explicit presence: check
                ``options.HasField(...)`` before applying one.
        """
        ...

    @abc.abstractmethod
    async def move_through_joint_positions(
        self,
        positions: list[JointPositions],
        options: MoveOptions | None = None,
        *,
        extra: dict[str, Any] | None = None,
        timeout: float | None = None,
        **kwargs,
    ):
        """
        Move the group through ``positions`` in order, obeying the limits in ``options``.

        ::

            head = JointGroup.from_robot(robot=machine, name="head")
            await head.move_through_joint_positions([JointPositions(values=[20.0, 0.0]), JointPositions(values=[0.0, 0.0])])

        Args:
            positions (List[JointPositions]): the waypoints, in order.
            options (Optional[MoveOptions]): optional ceilings. ``None`` requests no limits.
        """
        ...

    def move_through_joint_positions_streamed(
        self,
        batches: AsyncIterator[Any],
        *,
        extra: dict[str, Any] | None = None,
        timeout: float | None = None,
        **kwargs,
    ) -> AsyncIterator[Any]:
        """
        Not implemented in this prototype, on the client or the server. The RPC is in the proto so
        the API's shape is settled.

        Raises:
            MethodNotImplementedError: always, as soon as it is called.
        """
        raise MethodNotImplementedError("move_through_joint_positions_streamed")

    @abc.abstractmethod
    async def stop(
        self,
        *,
        extra: dict[str, Any] | None = None,
        timeout: float | None = None,
        **kwargs,
    ):
        """
        Stop all motion of the group.

        ::

            head = JointGroup.from_robot(robot=machine, name="head")
            await head.stop()
        """
        ...

    @abc.abstractmethod
    async def is_moving(self) -> bool:
        """
        Get if the group is currently moving.

        ::

            head = JointGroup.from_robot(robot=machine, name="head")
            print(await head.is_moving())

        Returns:
            bool: Whether the group is moving.
        """
        ...

    @abc.abstractmethod
    async def get_kinematics(
        self,
        *,
        include_collision_meshes: bool = False,
        include_visual_meshes: bool = False,
        extra: dict[str, Any] | None = None,
        timeout: float | None = None,
        **kwargs,
    ) -> KinematicsReturn:
        """
        Get the kinematics of the group.

        ::

            head = JointGroup.from_robot(robot=machine, name="head")
            kinematics = await head.get_kinematics()
            if len(kinematics) == 4:
                joint_ids = [joint.id for joint in kinematics[3].joints]

        Args:
            include_collision_meshes (bool): Include collision mesh bytes in the response.
            include_visual_meshes (bool): Include visual mesh bytes in the response.

        Returns:
            KinematicsReturn: the file format and bytes, then meshes keyed by URDF filepath, then
            (when available) the ``KinematicModel``. Its ``joints`` give the order of every
            ``JointPositions``.
        """
        ...

    @abc.abstractmethod
    async def get_3d_models(self, *, extra: dict[str, Any] | None = None, timeout: float | None = None, **kwargs) -> Mapping[str, Mesh]:
        """
        Get the 3D models associated with the group, keyed by name.

        ::

            head = JointGroup.from_robot(robot=machine, name="head")
            models = await head.get_3d_models()

        Returns:
            Mapping[str, Mesh]: The group's 3D models keyed by name. Implementations with no
            models must return an empty mapping, not ``None``.
        """
        ...
