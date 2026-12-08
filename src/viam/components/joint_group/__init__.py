from viam.components import KinematicsReturn
from viam.proto.common import KinematicsFileFormat, Mesh
from viam.proto.component.jointgroup import JointPositions, MoveOptions
from viam.resource.registry import Registry, ResourceRegistration

from .client import JointGroupClient
from .joint_group import JointGroup
from .service import JointGroupRPCService

__all__ = [
    "JointGroup",
    "JointPositions",
    "KinematicsFileFormat",
    "KinematicsReturn",
    "Mesh",
    "MoveOptions",
]

Registry.register_api(ResourceRegistration(JointGroup, JointGroupRPCService, lambda name, channel: JointGroupClient(name, channel)))
