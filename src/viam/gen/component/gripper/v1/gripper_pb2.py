"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 33, 5, '', 'component/gripper/v1/gripper.proto')
_sym_db = _symbol_database.Default()
from ....common.v1 import common_pb2 as common_dot_v1_dot_common__pb2
from google.api import annotations_pb2 as google_dot_api_dot_annotations__pb2
from google.protobuf import struct_pb2 as google_dot_protobuf_dot_struct__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n"component/gripper/v1/gripper.proto\x12\x19viam.component.gripper.v1\x1a\x16common/v1/common.proto\x1a\x1cgoogle/api/annotations.proto\x1a\x1cgoogle/protobuf/struct.proto"P\n\x0bOpenRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x0e\n\x0cOpenResponse"P\n\x0bGrabRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"W\n\x0cGrabResponse\x12\x18\n\x07success\x18\x01 \x01(\x08R\x07success\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"P\n\x0bStopRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x0e\n\x0cStopResponse"%\n\x0fIsMovingRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name"/\n\x10IsMovingResponse\x12\x1b\n\tis_moving\x18\x01 \x01(\x08R\x08isMoving"^\n\x19IsHoldingSomethingRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"{\n\x1aIsHoldingSomethingResponse\x120\n\x14is_holding_something\x18\x01 \x01(\x08R\x12isHoldingSomething\x12+\n\x04meta\x18c \x01(\x0b2\x17.google.protobuf.StructR\x04meta"\\\n\x17GetCurrentInputsRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"2\n\x18GetCurrentInputsResponse\x12\x16\n\x06values\x18\x01 \x03(\x01R\x06values"n\n\x11GoToInputsRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12\x16\n\x06values\x18\x02 \x03(\x01R\x06values\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x14\n\x12GoToInputsResponse"}\n\x15SetPercentOpenRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12!\n\x0cpercent_open\x18\x02 \x01(\x01R\x0bpercentOpen\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x18\n\x16SetPercentOpenResponse"Z\n\x15GetPercentOpenRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra";\n\x16GetPercentOpenResponse\x12!\n\x0cpercent_open\x18\x01 \x01(\x01R\x0bpercentOpen"Y\n\x14GetPropertiesRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"M\n\x15GetPropertiesResponse\x124\n\x16percent_open_supported\x18\x01 \x01(\x08R\x14percentOpenSupported2\xfc\x12\n\x0eGripperService\x12\x8f\x01\n\x04Open\x12&.viam.component.gripper.v1.OpenRequest\x1a\'.viam.component.gripper.v1.OpenResponse"6\xa0\x92)\x01\x82\xd3\xe4\x93\x02,\x1a*/viam/api/v1/component/gripper/{name}/open\x12\x8f\x01\n\x04Grab\x12&.viam.component.gripper.v1.GrabRequest\x1a\'.viam.component.gripper.v1.GrabResponse"6\xa0\x92)\x01\x82\xd3\xe4\x93\x02,\x1a*/viam/api/v1/component/gripper/{name}/grab\x12\x8b\x01\n\x04Stop\x12&.viam.component.gripper.v1.StopRequest\x1a\'.viam.component.gripper.v1.StopResponse"2\x82\xd3\xe4\x93\x02,"*/viam/api/v1/component/gripper/{name}/stop\x12\x9c\x01\n\x08IsMoving\x12*.viam.component.gripper.v1.IsMovingRequest\x1a+.viam.component.gripper.v1.IsMovingResponse"7\x82\xd3\xe4\x93\x021\x12//viam/api/v1/component/gripper/{name}/is_moving\x12\xc5\x01\n\x12IsHoldingSomething\x124.viam.component.gripper.v1.IsHoldingSomethingRequest\x1a5.viam.component.gripper.v1.IsHoldingSomethingResponse"B\x82\xd3\xe4\x93\x02<\x12:/viam/api/v1/component/gripper/{name}/is_holding_something\x12\xb1\x01\n\x10GetCurrentInputs\x122.viam.component.gripper.v1.GetCurrentInputsRequest\x1a3.viam.component.gripper.v1.GetCurrentInputsResponse"4\x82\xd3\xe4\x93\x02.\x12,/viam/api/v1/component/gripper/{name}/inputs\x12\xa3\x01\n\nGoToInputs\x12,.viam.component.gripper.v1.GoToInputsRequest\x1a-.viam.component.gripper.v1.GoToInputsResponse"8\xa0\x92)\x01\x82\xd3\xe4\x93\x02.\x1a,/viam/api/v1/component/gripper/{name}/inputs\x12\xb5\x01\n\x0eSetPercentOpen\x120.viam.component.gripper.v1.SetPercentOpenRequest\x1a1.viam.component.gripper.v1.SetPercentOpenResponse">\xa0\x92)\x01\x82\xd3\xe4\x93\x024\x1a2/viam/api/v1/component/gripper/{name}/percent_open\x12\xb1\x01\n\x0eGetPercentOpen\x120.viam.component.gripper.v1.GetPercentOpenRequest\x1a1.viam.component.gripper.v1.GetPercentOpenResponse":\x82\xd3\xe4\x93\x024\x122/viam/api/v1/component/gripper/{name}/percent_open\x12\xac\x01\n\rGetProperties\x12/.viam.component.gripper.v1.GetPropertiesRequest\x1a0.viam.component.gripper.v1.GetPropertiesResponse"8\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/properties\x12\x8a\x01\n\tDoCommand\x12 .viam.common.v1.DoCommandRequest\x1a!.viam.common.v1.DoCommandResponse"8\x82\xd3\xe4\x93\x022"0/viam/api/v1/component/gripper/{name}/do_command\x12\x8a\x01\n\tGetStatus\x12 .viam.common.v1.GetStatusRequest\x1a!.viam.common.v1.GetStatusResponse"8\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/get_status\x12\x96\x01\n\rGetGeometries\x12$.viam.common.v1.GetGeometriesRequest\x1a%.viam.common.v1.GetGeometriesResponse"8\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/geometries\x12\x8f\x01\n\x0bGet3DModels\x12".viam.common.v1.Get3DModelsRequest\x1a#.viam.common.v1.Get3DModelsResponse"7\x82\xd3\xe4\x93\x021\x12//viam/api/v1/component/gripper/{name}/3d_models\x12\x96\x01\n\rGetKinematics\x12$.viam.common.v1.GetKinematicsRequest\x1a%.viam.common.v1.GetKinematicsResponse"8\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/kinematicsBE\n\x1dcom.viam.component.gripper.v1Z$go.viam.com/api/component/gripper/v1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'component.gripper.v1.gripper_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x1dcom.viam.component.gripper.v1Z$go.viam.com/api/component/gripper/v1'
    _globals['_GRIPPERSERVICE'].methods_by_name['Open']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['Open']._serialized_options = b'\xa0\x92)\x01\x82\xd3\xe4\x93\x02,\x1a*/viam/api/v1/component/gripper/{name}/open'
    _globals['_GRIPPERSERVICE'].methods_by_name['Grab']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['Grab']._serialized_options = b'\xa0\x92)\x01\x82\xd3\xe4\x93\x02,\x1a*/viam/api/v1/component/gripper/{name}/grab'
    _globals['_GRIPPERSERVICE'].methods_by_name['Stop']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['Stop']._serialized_options = b'\x82\xd3\xe4\x93\x02,"*/viam/api/v1/component/gripper/{name}/stop'
    _globals['_GRIPPERSERVICE'].methods_by_name['IsMoving']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['IsMoving']._serialized_options = b'\x82\xd3\xe4\x93\x021\x12//viam/api/v1/component/gripper/{name}/is_moving'
    _globals['_GRIPPERSERVICE'].methods_by_name['IsHoldingSomething']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['IsHoldingSomething']._serialized_options = b'\x82\xd3\xe4\x93\x02<\x12:/viam/api/v1/component/gripper/{name}/is_holding_something'
    _globals['_GRIPPERSERVICE'].methods_by_name['GetCurrentInputs']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['GetCurrentInputs']._serialized_options = b'\x82\xd3\xe4\x93\x02.\x12,/viam/api/v1/component/gripper/{name}/inputs'
    _globals['_GRIPPERSERVICE'].methods_by_name['GoToInputs']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['GoToInputs']._serialized_options = b'\xa0\x92)\x01\x82\xd3\xe4\x93\x02.\x1a,/viam/api/v1/component/gripper/{name}/inputs'
    _globals['_GRIPPERSERVICE'].methods_by_name['SetPercentOpen']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['SetPercentOpen']._serialized_options = b'\xa0\x92)\x01\x82\xd3\xe4\x93\x024\x1a2/viam/api/v1/component/gripper/{name}/percent_open'
    _globals['_GRIPPERSERVICE'].methods_by_name['GetPercentOpen']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['GetPercentOpen']._serialized_options = b'\x82\xd3\xe4\x93\x024\x122/viam/api/v1/component/gripper/{name}/percent_open'
    _globals['_GRIPPERSERVICE'].methods_by_name['GetProperties']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['GetProperties']._serialized_options = b'\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/properties'
    _globals['_GRIPPERSERVICE'].methods_by_name['DoCommand']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['DoCommand']._serialized_options = b'\x82\xd3\xe4\x93\x022"0/viam/api/v1/component/gripper/{name}/do_command'
    _globals['_GRIPPERSERVICE'].methods_by_name['GetStatus']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['GetStatus']._serialized_options = b'\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/get_status'
    _globals['_GRIPPERSERVICE'].methods_by_name['GetGeometries']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['GetGeometries']._serialized_options = b'\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/geometries'
    _globals['_GRIPPERSERVICE'].methods_by_name['Get3DModels']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['Get3DModels']._serialized_options = b'\x82\xd3\xe4\x93\x021\x12//viam/api/v1/component/gripper/{name}/3d_models'
    _globals['_GRIPPERSERVICE'].methods_by_name['GetKinematics']._loaded_options = None
    _globals['_GRIPPERSERVICE'].methods_by_name['GetKinematics']._serialized_options = b'\x82\xd3\xe4\x93\x022\x120/viam/api/v1/component/gripper/{name}/kinematics'
    _globals['_OPENREQUEST']._serialized_start = 149
    _globals['_OPENREQUEST']._serialized_end = 229
    _globals['_OPENRESPONSE']._serialized_start = 231
    _globals['_OPENRESPONSE']._serialized_end = 245
    _globals['_GRABREQUEST']._serialized_start = 247
    _globals['_GRABREQUEST']._serialized_end = 327
    _globals['_GRABRESPONSE']._serialized_start = 329
    _globals['_GRABRESPONSE']._serialized_end = 416
    _globals['_STOPREQUEST']._serialized_start = 418
    _globals['_STOPREQUEST']._serialized_end = 498
    _globals['_STOPRESPONSE']._serialized_start = 500
    _globals['_STOPRESPONSE']._serialized_end = 514
    _globals['_ISMOVINGREQUEST']._serialized_start = 516
    _globals['_ISMOVINGREQUEST']._serialized_end = 553
    _globals['_ISMOVINGRESPONSE']._serialized_start = 555
    _globals['_ISMOVINGRESPONSE']._serialized_end = 602
    _globals['_ISHOLDINGSOMETHINGREQUEST']._serialized_start = 604
    _globals['_ISHOLDINGSOMETHINGREQUEST']._serialized_end = 698
    _globals['_ISHOLDINGSOMETHINGRESPONSE']._serialized_start = 700
    _globals['_ISHOLDINGSOMETHINGRESPONSE']._serialized_end = 823
    _globals['_GETCURRENTINPUTSREQUEST']._serialized_start = 825
    _globals['_GETCURRENTINPUTSREQUEST']._serialized_end = 917
    _globals['_GETCURRENTINPUTSRESPONSE']._serialized_start = 919
    _globals['_GETCURRENTINPUTSRESPONSE']._serialized_end = 969
    _globals['_GOTOINPUTSREQUEST']._serialized_start = 971
    _globals['_GOTOINPUTSREQUEST']._serialized_end = 1081
    _globals['_GOTOINPUTSRESPONSE']._serialized_start = 1083
    _globals['_GOTOINPUTSRESPONSE']._serialized_end = 1103
    _globals['_SETPERCENTOPENREQUEST']._serialized_start = 1105
    _globals['_SETPERCENTOPENREQUEST']._serialized_end = 1230
    _globals['_SETPERCENTOPENRESPONSE']._serialized_start = 1232
    _globals['_SETPERCENTOPENRESPONSE']._serialized_end = 1256
    _globals['_GETPERCENTOPENREQUEST']._serialized_start = 1258
    _globals['_GETPERCENTOPENREQUEST']._serialized_end = 1348
    _globals['_GETPERCENTOPENRESPONSE']._serialized_start = 1350
    _globals['_GETPERCENTOPENRESPONSE']._serialized_end = 1409
    _globals['_GETPROPERTIESREQUEST']._serialized_start = 1411
    _globals['_GETPROPERTIESREQUEST']._serialized_end = 1500
    _globals['_GETPROPERTIESRESPONSE']._serialized_start = 1502
    _globals['_GETPROPERTIESRESPONSE']._serialized_end = 1579
    _globals['_GRIPPERSERVICE']._serialized_start = 1582
    _globals['_GRIPPERSERVICE']._serialized_end = 4010