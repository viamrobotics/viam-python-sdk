"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 33, 5, '', 'service/task/v1/task.proto')
_sym_db = _symbol_database.Default()
from ....common.v1 import common_pb2 as common_dot_v1_dot_common__pb2
from google.api import annotations_pb2 as google_dot_api_dot_annotations__pb2
from google.protobuf import struct_pb2 as google_dot_protobuf_dot_struct__pb2
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x1aservice/task/v1/task.proto\x12\x14viam.service.task.v1\x1a\x16common/v1/common.proto\x1a\x1cgoogle/api/annotations.proto\x1a\x1cgoogle/protobuf/struct.proto\x1a\x1fgoogle/protobuf/timestamp.proto"R\n\x08Progress\x12\x18\n\x07message\x18\x01 \x01(\tR\x07message\x12\x1f\n\x08fraction\x18\x02 \x01(\x01H\x00R\x08fraction\x88\x01\x01B\x0b\n\t_fraction"S\n\x06Result\x12\x18\n\x07outcome\x18\x01 \x01(\tR\x07outcome\x12/\n\x06output\x18\x02 \x01(\x0b2\x17.google.protobuf.StructR\x06output"~\n\nRunRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05input\x18\x02 \x01(\x0b2\x17.google.protobuf.StructR\x05input\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"C\n\x0bRunResponse\x124\n\x06result\x18\x01 \x01(\x0b2\x1c.viam.service.task.v1.ResultR\x06result"P\n\x0bStopRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x0e\n\x0cStopResponse"Y\n\x14GetTaskStatusRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x80\x02\n\x15GetTaskStatusResponse\x121\n\x05phase\x18\x01 \x01(\x0e2\x1b.viam.service.task.v1.PhaseR\x05phase\x12=\n\x0blast_result\x18\x02 \x01(\x0b2\x1c.viam.service.task.v1.ResultR\nlastResult\x129\n\nstarted_at\x18\x03 \x01(\x0b2\x1a.google.protobuf.TimestampR\tstartedAt\x12:\n\x08progress\x18\x04 \x01(\x0b2\x1e.viam.service.task.v1.ProgressR\x08progress*A\n\x05Phase\x12\x15\n\x11PHASE_UNSPECIFIED\x10\x00\x12\x0e\n\nPHASE_IDLE\x10\x01\x12\x11\n\rPHASE_RUNNING\x10\x022\xb6\x05\n\x0bTaskService\x12x\n\x03Run\x12 .viam.service.task.v1.RunRequest\x1a!.viam.service.task.v1.RunResponse",\x82\xd3\xe4\x93\x02&"$/viam/api/v1/service/task/{name}/run\x12|\n\x04Stop\x12!.viam.service.task.v1.StopRequest\x1a".viam.service.task.v1.StopResponse"-\x82\xd3\xe4\x93\x02\'"%/viam/api/v1/service/task/{name}/stop\x12\x9e\x01\n\rGetTaskStatus\x12*.viam.service.task.v1.GetTaskStatusRequest\x1a+.viam.service.task.v1.GetTaskStatusResponse"4\x82\xd3\xe4\x93\x02.\x12,/viam/api/v1/service/task/{name}/task_status\x12\x85\x01\n\tGetStatus\x12 .viam.common.v1.GetStatusRequest\x1a!.viam.common.v1.GetStatusResponse"3\x82\xd3\xe4\x93\x02-\x12+/viam/api/v1/service/task/{name}/get_status\x12\x85\x01\n\tDoCommand\x12 .viam.common.v1.DoCommandRequest\x1a!.viam.common.v1.DoCommandResponse"3\x82\xd3\xe4\x93\x02-"+/viam/api/v1/service/task/{name}/do_commandB;\n\x18com.viam.service.task.v1Z\x1fgo.viam.com/api/service/task/v1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'service.task.v1.task_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x18com.viam.service.task.v1Z\x1fgo.viam.com/api/service/task/v1'
    _globals['_TASKSERVICE'].methods_by_name['Run']._loaded_options = None
    _globals['_TASKSERVICE'].methods_by_name['Run']._serialized_options = b'\x82\xd3\xe4\x93\x02&"$/viam/api/v1/service/task/{name}/run'
    _globals['_TASKSERVICE'].methods_by_name['Stop']._loaded_options = None
    _globals['_TASKSERVICE'].methods_by_name['Stop']._serialized_options = b'\x82\xd3\xe4\x93\x02\'"%/viam/api/v1/service/task/{name}/stop'
    _globals['_TASKSERVICE'].methods_by_name['GetTaskStatus']._loaded_options = None
    _globals['_TASKSERVICE'].methods_by_name['GetTaskStatus']._serialized_options = b'\x82\xd3\xe4\x93\x02.\x12,/viam/api/v1/service/task/{name}/task_status'
    _globals['_TASKSERVICE'].methods_by_name['GetStatus']._loaded_options = None
    _globals['_TASKSERVICE'].methods_by_name['GetStatus']._serialized_options = b'\x82\xd3\xe4\x93\x02-\x12+/viam/api/v1/service/task/{name}/get_status'
    _globals['_TASKSERVICE'].methods_by_name['DoCommand']._loaded_options = None
    _globals['_TASKSERVICE'].methods_by_name['DoCommand']._serialized_options = b'\x82\xd3\xe4\x93\x02-"+/viam/api/v1/service/task/{name}/do_command'
    _globals['_PHASE']._serialized_start = 983
    _globals['_PHASE']._serialized_end = 1048
    _globals['_PROGRESS']._serialized_start = 169
    _globals['_PROGRESS']._serialized_end = 251
    _globals['_RESULT']._serialized_start = 253
    _globals['_RESULT']._serialized_end = 336
    _globals['_RUNREQUEST']._serialized_start = 338
    _globals['_RUNREQUEST']._serialized_end = 464
    _globals['_RUNRESPONSE']._serialized_start = 466
    _globals['_RUNRESPONSE']._serialized_end = 533
    _globals['_STOPREQUEST']._serialized_start = 535
    _globals['_STOPREQUEST']._serialized_end = 615
    _globals['_STOPRESPONSE']._serialized_start = 617
    _globals['_STOPRESPONSE']._serialized_end = 631
    _globals['_GETTASKSTATUSREQUEST']._serialized_start = 633
    _globals['_GETTASKSTATUSREQUEST']._serialized_end = 722
    _globals['_GETTASKSTATUSRESPONSE']._serialized_start = 725
    _globals['_GETTASKSTATUSRESPONSE']._serialized_end = 981
    _globals['_TASKSERVICE']._serialized_start = 1051
    _globals['_TASKSERVICE']._serialized_end = 1745