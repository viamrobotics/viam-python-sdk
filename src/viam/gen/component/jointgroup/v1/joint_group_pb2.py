"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 33, 5, '', 'component/jointgroup/v1/joint_group.proto')
_sym_db = _symbol_database.Default()
from ....common.v1 import common_pb2 as common_dot_v1_dot_common__pb2
from google.api import annotations_pb2 as google_dot_api_dot_annotations__pb2
from google.protobuf import duration_pb2 as google_dot_protobuf_dot_duration__pb2
from google.protobuf import struct_pb2 as google_dot_protobuf_dot_struct__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n)component/jointgroup/v1/joint_group.proto\x12\x1cviam.component.jointgroup.v1\x1a\x16common/v1/common.proto\x1a\x1cgoogle/api/annotations.proto\x1a\x1egoogle/protobuf/duration.proto\x1a\x1cgoogle/protobuf/struct.proto"(\n\x0eJointPositions\x12\x16\n\x06values\x18\x01 \x03(\x01R\x06values")\n\x0fJointVelocities\x12\x16\n\x06values\x18\x01 \x03(\x01R\x06values",\n\x12JointAccelerations\x12\x16\n\x06values\x18\x01 \x03(\x01R\x06values"]\n\x18GetJointPositionsRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"g\n\x19GetJointPositionsResponse\x12J\n\tpositions\x18\x01 \x01(\x0b2,.viam.component.jointgroup.v1.JointPositionsR\tpositions"\x82\x02\n\x1bMoveToJointPositionsRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12J\n\tpositions\x18\x02 \x01(\x0b2,.viam.component.jointgroup.v1.JointPositionsR\tpositions\x12H\n\x07options\x18\x03 \x01(\x0b2).viam.component.jointgroup.v1.MoveOptionsH\x00R\x07options\x88\x01\x01\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extraB\n\n\x08_options"\x1e\n\x1cMoveToJointPositionsResponse"\x87\x02\n MoveThroughJointPositionsRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12J\n\tpositions\x18\x02 \x03(\x0b2,.viam.component.jointgroup.v1.JointPositionsR\tpositions\x12H\n\x07options\x18\x03 \x01(\x0b2).viam.component.jointgroup.v1.MoveOptionsH\x00R\x07options\x88\x01\x01\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extraB\n\n\x08_options"#\n!MoveThroughJointPositionsResponse"\xde\x03\n\x0fTrajectoryPoint\x12-\n\x04time\x18\x01 \x01(\x0b2\x19.google.protobuf.DurationR\x04time\x12J\n\tpositions\x18\x02 \x01(\x0b2,.viam.component.jointgroup.v1.JointPositionsR\tpositions\x12i\n\x0bconstraints\x18\x03 \x01(\x0b2B.viam.component.jointgroup.v1.TrajectoryPoint.KinematicConstraintsH\x00R\x0bconstraints\x88\x01\x01\x1a\xd4\x01\n\x14KinematicConstraints\x12M\n\nvelocities\x18\x01 \x01(\x0b2-.viam.component.jointgroup.v1.JointVelocitiesR\nvelocities\x12[\n\raccelerations\x18\x02 \x01(\x0b20.viam.component.jointgroup.v1.JointAccelerationsH\x00R\raccelerations\x88\x01\x01B\x10\n\x0e_accelerationsB\x0e\n\x0c_constraints"\xad\x03\n(MoveThroughJointPositionsStreamedRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12a\n\x04init\x18\x02 \x01(\x0b2K.viam.component.jointgroup.v1.MoveThroughJointPositionsStreamedRequest.InitH\x00R\x04init\x12n\n\x05batch\x18\x03 \x01(\x0b2V.viam.component.jointgroup.v1.MoveThroughJointPositionsStreamedRequest.TrajectoryBatchH\x00R\x05batch\x1a5\n\x04Init\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra\x1aX\n\x0fTrajectoryBatch\x12E\n\x06points\x18\x01 \x03(\x0b2-.viam.component.jointgroup.v1.TrajectoryPointR\x06pointsB\t\n\x07message"\xd7\x01\n)MoveThroughJointPositionsStreamedResponse\x12d\n\x03ack\x18\x01 \x01(\x0b2P.viam.component.jointgroup.v1.MoveThroughJointPositionsStreamedResponse.BatchAckH\x00R\x03ack\x1a9\n\x08BatchAck\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extraB\t\n\x07message"P\n\x0bStopRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x0e\n\x0cStopResponse"%\n\x0fIsMovingRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name"/\n\x10IsMovingResponse\x12\x1b\n\tis_moving\x18\x01 \x01(\x08R\x08isMoving"\xa8\x02\n\x0bMoveOptions\x123\n\x14max_vel_degs_per_sec\x18\x01 \x01(\x01H\x00R\x10maxVelDegsPerSec\x88\x01\x01\x125\n\x15max_acc_degs_per_sec2\x18\x02 \x01(\x01H\x01R\x11maxAccDegsPerSec2\x88\x01\x01\x12;\n\x1bmax_vel_degs_per_sec_joints\x18\x03 \x03(\x01R\x16maxVelDegsPerSecJoints\x12=\n\x1cmax_acc_degs_per_sec2_joints\x18\x04 \x03(\x01R\x17maxAccDegsPerSec2JointsB\x17\n\x15_max_vel_degs_per_secB\x18\n\x16_max_acc_degs_per_sec22\x9b\x0f\n\x11JointGroupService\x12\xc7\x01\n\x11GetJointPositions\x126.viam.component.jointgroup.v1.GetJointPositionsRequest\x1a7.viam.component.jointgroup.v1.GetJointPositionsResponse"A\x82\xd3\xe4\x93\x02;\x129/viam/api/v1/component/joint_group/{name}/joint_positions\x12\xd4\x01\n\x14MoveToJointPositions\x129.viam.component.jointgroup.v1.MoveToJointPositionsRequest\x1a:.viam.component.jointgroup.v1.MoveToJointPositionsResponse"E\xa0\x92)\x01\x82\xd3\xe4\x93\x02;\x1a9/viam/api/v1/component/joint_group/{name}/joint_positions\x12\xf0\x01\n\x19MoveThroughJointPositions\x12>.viam.component.jointgroup.v1.MoveThroughJointPositionsRequest\x1a?.viam.component.jointgroup.v1.MoveThroughJointPositionsResponse"R\xa0\x92)\x01\x82\xd3\xe4\x93\x02H"F/viam/api/v1/component/joint_group/{name}/move_through_joint_positions\x12\xbe\x01\n!MoveThroughJointPositionsStreamed\x12F.viam.component.jointgroup.v1.MoveThroughJointPositionsStreamedRequest\x1aG.viam.component.jointgroup.v1.MoveThroughJointPositionsStreamedResponse"\x04\xa0\x92)\x01(\x010\x01\x12\x95\x01\n\x04Stop\x12).viam.component.jointgroup.v1.StopRequest\x1a*.viam.component.jointgroup.v1.StopResponse"6\x82\xd3\xe4\x93\x020"./viam/api/v1/component/joint_group/{name}/stop\x12\xa6\x01\n\x08IsMoving\x12-.viam.component.jointgroup.v1.IsMovingRequest\x1a..viam.component.jointgroup.v1.IsMovingResponse";\x82\xd3\xe4\x93\x025\x123/viam/api/v1/component/joint_group/{name}/is_moving\x12\x8e\x01\n\tDoCommand\x12 .viam.common.v1.DoCommandRequest\x1a!.viam.common.v1.DoCommandResponse"<\x82\xd3\xe4\x93\x026"4/viam/api/v1/component/joint_group/{name}/do_command\x12\x8e\x01\n\tGetStatus\x12 .viam.common.v1.GetStatusRequest\x1a!.viam.common.v1.GetStatusResponse"<\x82\xd3\xe4\x93\x026\x124/viam/api/v1/component/joint_group/{name}/get_status\x12\x9a\x01\n\rGetKinematics\x12$.viam.common.v1.GetKinematicsRequest\x1a%.viam.common.v1.GetKinematicsResponse"<\x82\xd3\xe4\x93\x026\x124/viam/api/v1/component/joint_group/{name}/kinematics\x12\x9a\x01\n\rGetGeometries\x12$.viam.common.v1.GetGeometriesRequest\x1a%.viam.common.v1.GetGeometriesResponse"<\x82\xd3\xe4\x93\x026\x124/viam/api/v1/component/joint_group/{name}/geometries\x12\x93\x01\n\x0bGet3DModels\x12".viam.common.v1.Get3DModelsRequest\x1a#.viam.common.v1.Get3DModelsResponse";\x82\xd3\xe4\x93\x025\x123/viam/api/v1/component/joint_group/{name}/3d_modelsBK\n com.viam.component.jointgroup.v1Z\'go.viam.com/api/component/jointgroup/v1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'component.jointgroup.v1.joint_group_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b"\n com.viam.component.jointgroup.v1Z'go.viam.com/api/component/jointgroup/v1"
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetJointPositions']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetJointPositions']._serialized_options = b'\x82\xd3\xe4\x93\x02;\x129/viam/api/v1/component/joint_group/{name}/joint_positions'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['MoveToJointPositions']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['MoveToJointPositions']._serialized_options = b'\xa0\x92)\x01\x82\xd3\xe4\x93\x02;\x1a9/viam/api/v1/component/joint_group/{name}/joint_positions'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['MoveThroughJointPositions']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['MoveThroughJointPositions']._serialized_options = b'\xa0\x92)\x01\x82\xd3\xe4\x93\x02H"F/viam/api/v1/component/joint_group/{name}/move_through_joint_positions'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['MoveThroughJointPositionsStreamed']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['MoveThroughJointPositionsStreamed']._serialized_options = b'\xa0\x92)\x01'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['Stop']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['Stop']._serialized_options = b'\x82\xd3\xe4\x93\x020"./viam/api/v1/component/joint_group/{name}/stop'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['IsMoving']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['IsMoving']._serialized_options = b'\x82\xd3\xe4\x93\x025\x123/viam/api/v1/component/joint_group/{name}/is_moving'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['DoCommand']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['DoCommand']._serialized_options = b'\x82\xd3\xe4\x93\x026"4/viam/api/v1/component/joint_group/{name}/do_command'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetStatus']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetStatus']._serialized_options = b'\x82\xd3\xe4\x93\x026\x124/viam/api/v1/component/joint_group/{name}/get_status'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetKinematics']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetKinematics']._serialized_options = b'\x82\xd3\xe4\x93\x026\x124/viam/api/v1/component/joint_group/{name}/kinematics'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetGeometries']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['GetGeometries']._serialized_options = b'\x82\xd3\xe4\x93\x026\x124/viam/api/v1/component/joint_group/{name}/geometries'
    _globals['_JOINTGROUPSERVICE'].methods_by_name['Get3DModels']._loaded_options = None
    _globals['_JOINTGROUPSERVICE'].methods_by_name['Get3DModels']._serialized_options = b'\x82\xd3\xe4\x93\x025\x123/viam/api/v1/component/joint_group/{name}/3d_models'
    _globals['_JOINTPOSITIONS']._serialized_start = 191
    _globals['_JOINTPOSITIONS']._serialized_end = 231
    _globals['_JOINTVELOCITIES']._serialized_start = 233
    _globals['_JOINTVELOCITIES']._serialized_end = 274
    _globals['_JOINTACCELERATIONS']._serialized_start = 276
    _globals['_JOINTACCELERATIONS']._serialized_end = 320
    _globals['_GETJOINTPOSITIONSREQUEST']._serialized_start = 322
    _globals['_GETJOINTPOSITIONSREQUEST']._serialized_end = 415
    _globals['_GETJOINTPOSITIONSRESPONSE']._serialized_start = 417
    _globals['_GETJOINTPOSITIONSRESPONSE']._serialized_end = 520
    _globals['_MOVETOJOINTPOSITIONSREQUEST']._serialized_start = 523
    _globals['_MOVETOJOINTPOSITIONSREQUEST']._serialized_end = 781
    _globals['_MOVETOJOINTPOSITIONSRESPONSE']._serialized_start = 783
    _globals['_MOVETOJOINTPOSITIONSRESPONSE']._serialized_end = 813
    _globals['_MOVETHROUGHJOINTPOSITIONSREQUEST']._serialized_start = 816
    _globals['_MOVETHROUGHJOINTPOSITIONSREQUEST']._serialized_end = 1079
    _globals['_MOVETHROUGHJOINTPOSITIONSRESPONSE']._serialized_start = 1081
    _globals['_MOVETHROUGHJOINTPOSITIONSRESPONSE']._serialized_end = 1116
    _globals['_TRAJECTORYPOINT']._serialized_start = 1119
    _globals['_TRAJECTORYPOINT']._serialized_end = 1597
    _globals['_TRAJECTORYPOINT_KINEMATICCONSTRAINTS']._serialized_start = 1369
    _globals['_TRAJECTORYPOINT_KINEMATICCONSTRAINTS']._serialized_end = 1581
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDREQUEST']._serialized_start = 1600
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDREQUEST']._serialized_end = 2029
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDREQUEST_INIT']._serialized_start = 1875
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDREQUEST_INIT']._serialized_end = 1928
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDREQUEST_TRAJECTORYBATCH']._serialized_start = 1930
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDREQUEST_TRAJECTORYBATCH']._serialized_end = 2018
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDRESPONSE']._serialized_start = 2032
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDRESPONSE']._serialized_end = 2247
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDRESPONSE_BATCHACK']._serialized_start = 2179
    _globals['_MOVETHROUGHJOINTPOSITIONSSTREAMEDRESPONSE_BATCHACK']._serialized_end = 2236
    _globals['_STOPREQUEST']._serialized_start = 2249
    _globals['_STOPREQUEST']._serialized_end = 2329
    _globals['_STOPRESPONSE']._serialized_start = 2331
    _globals['_STOPRESPONSE']._serialized_end = 2345
    _globals['_ISMOVINGREQUEST']._serialized_start = 2347
    _globals['_ISMOVINGREQUEST']._serialized_end = 2384
    _globals['_ISMOVINGRESPONSE']._serialized_start = 2386
    _globals['_ISMOVINGRESPONSE']._serialized_end = 2433
    _globals['_MOVEOPTIONS']._serialized_start = 2436
    _globals['_MOVEOPTIONS']._serialized_end = 2732
    _globals['_JOINTGROUPSERVICE']._serialized_start = 2735
    _globals['_JOINTGROUPSERVICE']._serialized_end = 4682