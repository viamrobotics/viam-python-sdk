"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 33, 5, '', 'service/statemachine/v1/state_machine.proto')
_sym_db = _symbol_database.Default()
from ....common.v1 import common_pb2 as common_dot_v1_dot_common__pb2
from google.api import annotations_pb2 as google_dot_api_dot_annotations__pb2
from google.protobuf import duration_pb2 as google_dot_protobuf_dot_duration__pb2
from google.protobuf import struct_pb2 as google_dot_protobuf_dot_struct__pb2
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
from ....service.task.v1 import task_pb2 as service_dot_task_dot_v1_dot_task__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n+service/statemachine/v1/state_machine.proto\x12\x1cviam.service.statemachine.v1\x1a\x16common/v1/common.proto\x1a\x1cgoogle/api/annotations.proto\x1a\x1egoogle/protobuf/duration.proto\x1a\x1cgoogle/protobuf/struct.proto\x1a\x1fgoogle/protobuf/timestamp.proto\x1a\x1aservice/task/v1/task.proto"\xaf\x02\n\nTransition\x12\x1b\n\tfrom_path\x18\x01 \x03(\tR\x08fromPath\x12\x17\n\x07to_path\x18\x02 \x03(\tR\x06toPath\x12\x18\n\x07trigger\x18\x03 \x01(\tR\x07trigger\x128\n\ttimestamp\x18\x04 \x01(\x0b2\x1a.google.protobuf.TimestampR\ttimestamp\x12=\n\x0btask_result\x18\x05 \x01(\x0b2\x1c.viam.service.task.v1.ResultR\ntaskResult\x12F\n\x06source\x18\x06 \x01(\x0e2..viam.service.statemachine.v1.TransitionSourceR\x06source\x12\x10\n\x03seq\x18\x07 \x01(\x04R\x03seq"\xaa\x01\n\nJobHistory\x12\x15\n\x06job_id\x18\x01 \x01(\tR\x05jobId\x129\n\nstarted_at\x18\x02 \x01(\x0b2\x1a.google.protobuf.TimestampR\tstartedAt\x12J\n\x0btransitions\x18\x03 \x03(\x0b2(.viam.service.statemachine.v1.TransitionR\x0btransitions"T\n\x0fGetStateRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\xc0\x02\n\x10GetStateResponse\x12\x12\n\x04path\x18\x01 \x03(\tR\x04path\x12<\n\x06status\x18\x02 \x01(\x0e2$.viam.service.statemachine.v1.StatusR\x06status\x121\n\x07context\x18\x03 \x01(\x0b2\x17.google.protobuf.StructR\x07context\x129\n\nentered_at\x18\x04 \x01(\x0b2\x1a.google.protobuf.TimestampR\tenteredAt\x12C\n\rtask_progress\x18\x05 \x01(\x0b2\x1e.viam.service.task.v1.ProgressR\x0ctaskProgress\x12\x15\n\x06job_id\x18\x06 \x01(\tR\x05jobId\x12\x10\n\x03seq\x18\x07 \x01(\x04R\x03seq"\xd7\x01\n\x10SendEventRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12\x14\n\x05event\x18\x02 \x01(\tR\x05event\x121\n\x07payload\x18\x03 \x01(\x0b2\x17.google.protobuf.StructR\x07payload\x12&\n\x0cexpected_seq\x18\x04 \x01(\x04H\x00R\x0bexpectedSeq\x88\x01\x01\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extraB\x0f\n\r_expected_seq"S\n\x11SendEventResponse\x12\x18\n\x07handled\x18\x01 \x01(\x08R\x07handled\x12\x12\n\x04path\x18\x02 \x03(\tR\x04path\x12\x10\n\x03seq\x18\x03 \x01(\x04R\x03seq"\x83\x01\n\x11GetHistoryRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12\x14\n\x05limit\x18\x02 \x01(\x05R\x05limit\x12\x15\n\x06job_id\x18\x03 \x01(\tR\x05jobId\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"R\n\x12GetHistoryResponse\x12<\n\x04jobs\x18\x01 \x03(\x0b2(.viam.service.statemachine.v1.JobHistoryR\x04jobs"Y\n\x14GetDefinitionRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x82\x01\n\x10TransitionTarget\x12F\n\x04kind\x18\x01 \x01(\x0e22.viam.service.statemachine.v1.TransitionTargetKindR\x04kind\x12\x12\n\x04path\x18\x02 \x03(\tR\x04path\x12\x12\n\x04name\x18\x03 \x01(\tR\x04name"\xb6\x02\n\x0fStateDefinition\x12\x12\n\x04path\x18\x01 \x03(\tR\x04path\x12\x18\n\x07initial\x18\x02 \x01(\tR\x07initial\x12E\n\x02on\x18\x03 \x03(\x0b25.viam.service.statemachine.v1.StateDefinition.OnEntryR\x02on\x12\x12\n\x04task\x18\x04 \x01(\tR\x04task\x123\n\x07timeout\x18\x05 \x01(\x0b2\x19.google.protobuf.DurationR\x07timeout\x1ae\n\x07OnEntry\x12\x10\n\x03key\x18\x01 \x01(\tR\x03key\x12D\n\x05value\x18\x02 \x01(\x0b2..viam.service.statemachine.v1.TransitionTargetR\x05value:\x028\x01"\xc4\x02\n\x15GetDefinitionResponse\x12\x18\n\x07initial\x18\x01 \x01(\tR\x07initial\x12E\n\x06states\x18\x02 \x03(\x0b2-.viam.service.statemachine.v1.StateDefinitionR\x06states\x12\x16\n\x06events\x18\x03 \x03(\tR\x06events\x12K\n\x02on\x18\x04 \x03(\x0b2;.viam.service.statemachine.v1.GetDefinitionResponse.OnEntryR\x02on\x1ae\n\x07OnEntry\x12\x10\n\x03key\x18\x01 \x01(\tR\x03key\x12D\n\x05value\x18\x02 \x01(\x0b2..viam.service.statemachine.v1.TransitionTargetR\x05value:\x028\x01"P\n\x0bStopRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x0e\n\x0cStopResponse"Q\n\x0cResetRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x0f\n\rResetResponse*\\\n\x06Status\x12\x16\n\x12STATUS_UNSPECIFIED\x10\x00\x12\x12\n\x0eSTATUS_RUNNING\x10\x01\x12\x12\n\x0eSTATUS_STOPPED\x10\x02\x12\x12\n\x0eSTATUS_FAULTED\x10\x03*\xa4\x02\n\x10TransitionSource\x12!\n\x1dTRANSITION_SOURCE_UNSPECIFIED\x10\x00\x12\x1d\n\x19TRANSITION_SOURCE_INITIAL\x10\x01\x12\x1d\n\x19TRANSITION_SOURCE_OUTCOME\x10\x02\x12\x1b\n\x17TRANSITION_SOURCE_EVENT\x10\x03\x12\x1d\n\x19TRANSITION_SOURCE_TIMEOUT\x10\x04\x12\x1a\n\x16TRANSITION_SOURCE_STOP\x10\x05\x12\x1b\n\x17TRANSITION_SOURCE_RESET\x10\x06\x12\x1b\n\x17TRANSITION_SOURCE_FAULT\x10\x07\x12\x1d\n\x19TRANSITION_SOURCE_WATCHER\x10\x08*\xa5\x01\n\x14TransitionTargetKind\x12&\n"TRANSITION_TARGET_KIND_UNSPECIFIED\x10\x00\x12 \n\x1cTRANSITION_TARGET_KIND_STATE\x10\x01\x12"\n\x1eTRANSITION_TARGET_KIND_HISTORY\x10\x02\x12\x1f\n\x1bTRANSITION_TARGET_KIND_DONE\x10\x032\x9e\n\n\x13StateMachineService\x12\xa2\x01\n\x08GetState\x12-.viam.service.statemachine.v1.GetStateRequest\x1a..viam.service.statemachine.v1.GetStateResponse"7\x82\xd3\xe4\x93\x021\x12//viam/api/v1/service/state_machine/{name}/state\x12\xa5\x01\n\tSendEvent\x12..viam.service.statemachine.v1.SendEventRequest\x1a/.viam.service.statemachine.v1.SendEventResponse"7\x82\xd3\xe4\x93\x021"//viam/api/v1/service/state_machine/{name}/event\x12\xaa\x01\n\nGetHistory\x12/.viam.service.statemachine.v1.GetHistoryRequest\x1a0.viam.service.statemachine.v1.GetHistoryResponse"9\x82\xd3\xe4\x93\x023\x121/viam/api/v1/service/state_machine/{name}/history\x12\xb6\x01\n\rGetDefinition\x122.viam.service.statemachine.v1.GetDefinitionRequest\x1a3.viam.service.statemachine.v1.GetDefinitionResponse"<\x82\xd3\xe4\x93\x026\x124/viam/api/v1/service/state_machine/{name}/definition\x12\x95\x01\n\x04Stop\x12).viam.service.statemachine.v1.StopRequest\x1a*.viam.service.statemachine.v1.StopResponse"6\x82\xd3\xe4\x93\x020"./viam/api/v1/service/state_machine/{name}/stop\x12\x99\x01\n\x05Reset\x12*.viam.service.statemachine.v1.ResetRequest\x1a+.viam.service.statemachine.v1.ResetResponse"7\x82\xd3\xe4\x93\x021"//viam/api/v1/service/state_machine/{name}/reset\x12\x8e\x01\n\tDoCommand\x12 .viam.common.v1.DoCommandRequest\x1a!.viam.common.v1.DoCommandResponse"<\x82\xd3\xe4\x93\x026"4/viam/api/v1/service/state_machine/{name}/do_command\x12\x8e\x01\n\tGetStatus\x12 .viam.common.v1.GetStatusRequest\x1a!.viam.common.v1.GetStatusResponse"<\x82\xd3\xe4\x93\x026\x124/viam/api/v1/service/state_machine/{name}/get_statusBK\n com.viam.service.statemachine.v1Z\'go.viam.com/api/service/statemachine/v1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'service.statemachine.v1.state_machine_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b"\n com.viam.service.statemachine.v1Z'go.viam.com/api/service/statemachine/v1"
    _globals['_STATEDEFINITION_ONENTRY']._loaded_options = None
    _globals['_STATEDEFINITION_ONENTRY']._serialized_options = b'8\x01'
    _globals['_GETDEFINITIONRESPONSE_ONENTRY']._loaded_options = None
    _globals['_GETDEFINITIONRESPONSE_ONENTRY']._serialized_options = b'8\x01'
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetState']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetState']._serialized_options = b'\x82\xd3\xe4\x93\x021\x12//viam/api/v1/service/state_machine/{name}/state'
    _globals['_STATEMACHINESERVICE'].methods_by_name['SendEvent']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['SendEvent']._serialized_options = b'\x82\xd3\xe4\x93\x021"//viam/api/v1/service/state_machine/{name}/event'
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetHistory']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetHistory']._serialized_options = b'\x82\xd3\xe4\x93\x023\x121/viam/api/v1/service/state_machine/{name}/history'
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetDefinition']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetDefinition']._serialized_options = b'\x82\xd3\xe4\x93\x026\x124/viam/api/v1/service/state_machine/{name}/definition'
    _globals['_STATEMACHINESERVICE'].methods_by_name['Stop']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['Stop']._serialized_options = b'\x82\xd3\xe4\x93\x020"./viam/api/v1/service/state_machine/{name}/stop'
    _globals['_STATEMACHINESERVICE'].methods_by_name['Reset']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['Reset']._serialized_options = b'\x82\xd3\xe4\x93\x021"//viam/api/v1/service/state_machine/{name}/reset'
    _globals['_STATEMACHINESERVICE'].methods_by_name['DoCommand']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['DoCommand']._serialized_options = b'\x82\xd3\xe4\x93\x026"4/viam/api/v1/service/state_machine/{name}/do_command'
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetStatus']._loaded_options = None
    _globals['_STATEMACHINESERVICE'].methods_by_name['GetStatus']._serialized_options = b'\x82\xd3\xe4\x93\x026\x124/viam/api/v1/service/state_machine/{name}/get_status'
    _globals['_STATUS']._serialized_start = 2725
    _globals['_STATUS']._serialized_end = 2817
    _globals['_TRANSITIONSOURCE']._serialized_start = 2820
    _globals['_TRANSITIONSOURCE']._serialized_end = 3112
    _globals['_TRANSITIONTARGETKIND']._serialized_start = 3115
    _globals['_TRANSITIONTARGETKIND']._serialized_end = 3280
    _globals['_TRANSITION']._serialized_start = 255
    _globals['_TRANSITION']._serialized_end = 558
    _globals['_JOBHISTORY']._serialized_start = 561
    _globals['_JOBHISTORY']._serialized_end = 731
    _globals['_GETSTATEREQUEST']._serialized_start = 733
    _globals['_GETSTATEREQUEST']._serialized_end = 817
    _globals['_GETSTATERESPONSE']._serialized_start = 820
    _globals['_GETSTATERESPONSE']._serialized_end = 1140
    _globals['_SENDEVENTREQUEST']._serialized_start = 1143
    _globals['_SENDEVENTREQUEST']._serialized_end = 1358
    _globals['_SENDEVENTRESPONSE']._serialized_start = 1360
    _globals['_SENDEVENTRESPONSE']._serialized_end = 1443
    _globals['_GETHISTORYREQUEST']._serialized_start = 1446
    _globals['_GETHISTORYREQUEST']._serialized_end = 1577
    _globals['_GETHISTORYRESPONSE']._serialized_start = 1579
    _globals['_GETHISTORYRESPONSE']._serialized_end = 1661
    _globals['_GETDEFINITIONREQUEST']._serialized_start = 1663
    _globals['_GETDEFINITIONREQUEST']._serialized_end = 1752
    _globals['_TRANSITIONTARGET']._serialized_start = 1755
    _globals['_TRANSITIONTARGET']._serialized_end = 1885
    _globals['_STATEDEFINITION']._serialized_start = 1888
    _globals['_STATEDEFINITION']._serialized_end = 2198
    _globals['_STATEDEFINITION_ONENTRY']._serialized_start = 2097
    _globals['_STATEDEFINITION_ONENTRY']._serialized_end = 2198
    _globals['_GETDEFINITIONRESPONSE']._serialized_start = 2201
    _globals['_GETDEFINITIONRESPONSE']._serialized_end = 2525
    _globals['_GETDEFINITIONRESPONSE_ONENTRY']._serialized_start = 2097
    _globals['_GETDEFINITIONRESPONSE_ONENTRY']._serialized_end = 2198
    _globals['_STOPREQUEST']._serialized_start = 2527
    _globals['_STOPREQUEST']._serialized_end = 2607
    _globals['_STOPRESPONSE']._serialized_start = 2609
    _globals['_STOPRESPONSE']._serialized_end = 2623
    _globals['_RESETREQUEST']._serialized_start = 2625
    _globals['_RESETREQUEST']._serialized_end = 2706
    _globals['_RESETRESPONSE']._serialized_start = 2708
    _globals['_RESETRESPONSE']._serialized_end = 2723
    _globals['_STATEMACHINESERVICE']._serialized_start = 3283
    _globals['_STATEMACHINESERVICE']._serialized_end = 4593