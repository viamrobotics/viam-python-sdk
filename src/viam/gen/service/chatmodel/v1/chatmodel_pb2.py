"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 33, 5, '', 'service/chatmodel/v1/chatmodel.proto')
_sym_db = _symbol_database.Default()
from ....common.v1 import common_pb2 as common_dot_v1_dot_common__pb2
from google.api import annotations_pb2 as google_dot_api_dot_annotations__pb2
from google.protobuf import struct_pb2 as google_dot_protobuf_dot_struct__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n$service/chatmodel/v1/chatmodel.proto\x12\x19viam.service.chatmodel.v1\x1a\x16common/v1/common.proto\x1a\x1cgoogle/api/annotations.proto\x1a\x1cgoogle/protobuf/struct.proto"8\n\x05Image\x12\x12\n\x04data\x18\x01 \x01(\x0cR\x04data\x12\x1b\n\tmime_type\x18\x02 \x01(\tR\x08mimeType"\x92\x01\n\x05Audio\x12\x12\n\x04data\x18\x01 \x01(\x0cR\x04data\x12\x1b\n\tmime_type\x18\x02 \x01(\tR\x08mimeType\x12\x1e\n\ntranscript\x18\x03 \x01(\tR\ntranscript\x128\n\naudio_info\x18\x04 \x01(\x0b2\x19.viam.common.v1.AudioInfoR\taudioInfo"\x9f\x01\n\x0bContentPart\x12\x14\n\x04text\x18\x01 \x01(\tH\x00R\x04text\x128\n\x05image\x18\x02 \x01(\x0b2 .viam.service.chatmodel.v1.ImageH\x00R\x05image\x128\n\x05audio\x18\x03 \x01(\x0b2 .viam.service.chatmodel.v1.AudioH\x00R\x05audioB\x06\n\x04part"L\n\x08ToolCall\x12\x0e\n\x02id\x18\x01 \x01(\tR\x02id\x12\x12\n\x04name\x18\x02 \x01(\tR\x04name\x12\x1c\n\targuments\x18\x03 \x01(\tR\targuments"\x98\x02\n\x07Message\x123\n\x04role\x18\x01 \x01(\x0e2\x1f.viam.service.chatmodel.v1.RoleR\x04role\x12@\n\x07content\x18\x02 \x03(\x0b2&.viam.service.chatmodel.v1.ContentPartR\x07content\x12B\n\ntool_calls\x18\x03 \x03(\x0b2#.viam.service.chatmodel.v1.ToolCallR\ttoolCalls\x12 \n\x0ctool_call_id\x18\x04 \x01(\tR\ntoolCallId\x12\x12\n\x04name\x18\x05 \x01(\tR\x04name\x12\x1c\n\treasoning\x18\x06 \x01(\tR\treasoning"u\n\x04Tool\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12 \n\x0bdescription\x18\x02 \x01(\tR\x0bdescription\x127\n\nparameters\x18\x03 \x01(\x0b2\x17.google.protobuf.StructR\nparameters"v\n\nToolChoice\x12?\n\x04mode\x18\x01 \x01(\x0e2).viam.service.chatmodel.v1.ToolChoiceModeH\x00R\x04mode\x12\x1d\n\ttool_name\x18\x02 \x01(\tH\x00R\x08toolNameB\x08\n\x06choice"\x85\x03\n\x0eSamplingParams\x12%\n\x0btemperature\x18\x01 \x01(\x01H\x00R\x0btemperature\x88\x01\x01\x12\x18\n\x05top_p\x18\x02 \x01(\x01H\x01R\x04topP\x88\x01\x01\x12\x18\n\x05top_k\x18\x03 \x01(\rH\x02R\x04topK\x88\x01\x01\x12"\n\nmax_tokens\x18\x04 \x01(\rH\x03R\tmaxTokens\x88\x01\x01\x12\x12\n\x04stop\x18\x05 \x03(\tR\x04stop\x12\x17\n\x04seed\x18\x06 \x01(\x03H\x04R\x04seed\x88\x01\x01\x12.\n\x10presence_penalty\x18\x07 \x01(\x01H\x05R\x0fpresencePenalty\x88\x01\x01\x120\n\x11frequency_penalty\x18\x08 \x01(\x01H\x06R\x10frequencyPenalty\x88\x01\x01B\x0e\n\x0c_temperatureB\x08\n\x06_top_pB\x08\n\x06_top_kB\r\n\x0b_max_tokensB\x07\n\x05_seedB\x13\n\x11_presence_penaltyB\x14\n\x12_frequency_penalty"\xbc\x01\n\x0fReasoningParams\x12\x1d\n\x07enabled\x18\x01 \x01(\x08H\x00R\x07enabled\x88\x01\x01\x12B\n\x06effort\x18\x02 \x01(\x0e2*.viam.service.chatmodel.v1.ReasoningEffortR\x06effort\x12(\n\rbudget_tokens\x18\x03 \x01(\rH\x01R\x0cbudgetTokens\x88\x01\x01B\n\n\x08_enabledB\x10\n\x0e_budget_tokens"\x80\x01\n\x11AudioOutputParams\x12\x14\n\x05voice\x18\x01 \x01(\tR\x05voice\x12\x1b\n\tmime_type\x18\x02 \x01(\tR\x08mimeType\x128\n\naudio_info\x18\x03 \x01(\x0b2\x19.viam.common.v1.AudioInfoR\taudioInfo"y\n\x0eResponseFormat\x12!\n\x0bjson_object\x18\x01 \x01(\x08H\x00R\njsonObject\x12:\n\x0bjson_schema\x18\x02 \x01(\x0b2\x17.google.protobuf.StructH\x00R\njsonSchemaB\x08\n\x06format"\xd9\x01\n\x05Usage\x12#\n\rprompt_tokens\x18\x01 \x01(\rR\x0cpromptTokens\x12+\n\x11completion_tokens\x18\x02 \x01(\rR\x10completionTokens\x12!\n\x0ctotal_tokens\x18\x03 \x01(\rR\x0btotalTokens\x120\n\x14cached_prompt_tokens\x18\x04 \x01(\rR\x12cachedPromptTokens\x12)\n\x10reasoning_tokens\x18\x05 \x01(\rR\x0freasoningTokens"\xdb\x04\n\x0bChatRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12\x14\n\x05model\x18\x02 \x01(\tR\x05model\x12>\n\x08messages\x18\x03 \x03(\x0b2".viam.service.chatmodel.v1.MessageR\x08messages\x125\n\x05tools\x18\x04 \x03(\x0b2\x1f.viam.service.chatmodel.v1.ToolR\x05tools\x12F\n\x0btool_choice\x18\x05 \x01(\x0b2%.viam.service.chatmodel.v1.ToolChoiceR\ntoolChoice\x12E\n\x08sampling\x18\x06 \x01(\x0b2).viam.service.chatmodel.v1.SamplingParamsR\x08sampling\x12R\n\x0fresponse_format\x18\x07 \x01(\x0b2).viam.service.chatmodel.v1.ResponseFormatR\x0eresponseFormat\x12H\n\treasoning\x18\x08 \x01(\x0b2*.viam.service.chatmodel.v1.ReasoningParamsR\treasoning\x12O\n\x0caudio_output\x18\t \x01(\x0b2,.viam.service.chatmodel.v1.AudioOutputParamsR\x0baudioOutput\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"r\n\rToolCallDelta\x12\x14\n\x05index\x18\x01 \x01(\rR\x05index\x12\x0e\n\x02id\x18\x02 \x01(\tR\x02id\x12\x12\n\x04name\x18\x03 \x01(\tR\x04name\x12\'\n\x0farguments_delta\x18\x04 \x01(\tR\x0eargumentsDelta"\x94\x03\n\x0cChatResponse\x12\x14\n\x05model\x18\x01 \x01(\tR\x05model\x12#\n\rcontent_delta\x18\x02 \x01(\tR\x0ccontentDelta\x12\'\n\x0freasoning_delta\x18\x03 \x01(\tR\x0ereasoningDelta\x12R\n\x10tool_call_deltas\x18\x04 \x03(\x0b2(.viam.service.chatmodel.v1.ToolCallDeltaR\x0etoolCallDeltas\x12L\n\rfinish_reason\x18\x05 \x01(\x0e2\'.viam.service.chatmodel.v1.FinishReasonR\x0cfinishReason\x126\n\x05usage\x18\x06 \x01(\x0b2 .viam.service.chatmodel.v1.UsageR\x05usage\x12F\n\x0baudio_delta\x18\x07 \x01(\x0b2%.viam.service.chatmodel.v1.AudioDeltaR\naudioDelta"\xa2\x01\n\nAudioDelta\x12\x12\n\x04data\x18\x01 \x01(\x0cR\x04data\x12\x1b\n\tmime_type\x18\x02 \x01(\tR\x08mimeType\x12)\n\x10transcript_delta\x18\x03 \x01(\tR\x0ftranscriptDelta\x128\n\naudio_info\x18\x04 \x01(\x0b2\x19.viam.common.v1.AudioInfoR\taudioInfo"\xfc\x03\n\tModelInfo\x12\x0e\n\x02id\x18\x01 \x01(\tR\x02id\x12\x1d\n\nbase_model\x18\x02 \x01(\tR\tbaseModel\x12%\n\x0econtext_length\x18\x03 \x01(\rR\rcontextLength\x12%\n\x0esupports_tools\x18\x04 \x01(\x08R\rsupportsTools\x12\'\n\x0fsupports_images\x18\x05 \x01(\x08R\x0esupportsImages\x12/\n\x13supports_embeddings\x18\x06 \x01(\x08R\x12supportsEmbeddings\x12-\n\x12supports_reasoning\x18\x07 \x01(\x08R\x11supportsReasoning\x12\x1d\n\nis_default\x18\x08 \x01(\x08R\tisDefault\x12*\n\x11max_output_tokens\x18\t \x01(\rR\x0fmaxOutputTokens\x120\n\x14supports_audio_input\x18\n \x01(\x08R\x12supportsAudioInput\x122\n\x15supports_audio_output\x18\x0b \x01(\x08R\x13supportsAudioOutput\x128\n\x18supports_audio_streaming\x18\x0c \x01(\x08R\x16supportsAudioStreaming"V\n\x11ListModelsRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"R\n\x12ListModelsResponse\x12<\n\x06models\x18\x01 \x03(\x0b2$.viam.service.chatmodel.v1.ModelInfoR\x06models"\xe4\x01\n\x12CountTokensRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12\x14\n\x05model\x18\x02 \x01(\tR\x05model\x12>\n\x08messages\x18\x03 \x03(\x0b2".viam.service.chatmodel.v1.MessageR\x08messages\x125\n\x05tools\x18\x04 \x03(\x0b2\x1f.viam.service.chatmodel.v1.ToolR\x05tools\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"]\n\x13CountTokensResponse\x12\x1f\n\x0btoken_count\x18\x01 \x01(\rR\ntokenCount\x12%\n\x0econtext_length\x18\x02 \x01(\rR\rcontextLength"\xb3\x01\n\x0cEmbedRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12\x14\n\x05model\x18\x02 \x01(\tR\x05model\x12\x16\n\x06inputs\x18\x03 \x03(\tR\x06inputs\x12#\n\ndimensions\x18\x04 \x01(\rH\x00R\ndimensions\x88\x01\x01\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extraB\r\n\x0b_dimensions"#\n\tEmbedding\x12\x16\n\x06values\x18\x01 \x03(\x02R\x06values"\x8d\x01\n\rEmbedResponse\x12D\n\nembeddings\x18\x01 \x03(\x0b2$.viam.service.chatmodel.v1.EmbeddingR\nembeddings\x126\n\x05usage\x18\x02 \x01(\x0b2 .viam.service.chatmodel.v1.UsageR\x05usage"\xad\x01\n\x12LoadAdapterRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12!\n\x0cadapter_name\x18\x02 \x01(\tR\x0badapterName\x12\x12\n\x04path\x18\x03 \x01(\tR\x04path\x12\x1d\n\nbase_model\x18\x04 \x01(\tR\tbaseModel\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x15\n\x13LoadAdapterResponse"|\n\x14UnloadAdapterRequest\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12!\n\x0cadapter_name\x18\x02 \x01(\tR\x0badapterName\x12-\n\x05extra\x18c \x01(\x0b2\x17.google.protobuf.StructR\x05extra"\x17\n\x15UnloadAdapterResponse*_\n\x04Role\x12\x14\n\x10ROLE_UNSPECIFIED\x10\x00\x12\x0f\n\x0bROLE_SYSTEM\x10\x01\x12\r\n\tROLE_USER\x10\x02\x12\x12\n\x0eROLE_ASSISTANT\x10\x03\x12\r\n\tROLE_TOOL\x10\x04*\x9f\x01\n\x0cFinishReason\x12\x1d\n\x19FINISH_REASON_UNSPECIFIED\x10\x00\x12\x16\n\x12FINISH_REASON_STOP\x10\x01\x12\x18\n\x14FINISH_REASON_LENGTH\x10\x02\x12\x1c\n\x18FINISH_REASON_TOOL_CALLS\x10\x03\x12 \n\x1cFINISH_REASON_CONTENT_FILTER\x10\x04*l\n\x0eToolChoiceMode\x12 \n\x1cTOOL_CHOICE_MODE_UNSPECIFIED\x10\x00\x12\x19\n\x15TOOL_CHOICE_MODE_NONE\x10\x01\x12\x1d\n\x19TOOL_CHOICE_MODE_REQUIRED\x10\x02*\xa3\x01\n\x0fReasoningEffort\x12 \n\x1cREASONING_EFFORT_UNSPECIFIED\x10\x00\x12\x1c\n\x18REASONING_EFFORT_MINIMAL\x10\x01\x12\x18\n\x14REASONING_EFFORT_LOW\x10\x02\x12\x1b\n\x17REASONING_EFFORT_MEDIUM\x10\x03\x12\x19\n\x15REASONING_EFFORT_HIGH\x10\x042\xfe\t\n\x10ChatModelService\x12\x8d\x01\n\x04Chat\x12&.viam.service.chatmodel.v1.ChatRequest\x1a\'.viam.service.chatmodel.v1.ChatResponse"2\x82\xd3\xe4\x93\x02,"*/viam/api/v1/service/chatmodel/{name}/chat0\x01\x12\xa4\x01\n\nListModels\x12,.viam.service.chatmodel.v1.ListModelsRequest\x1a-.viam.service.chatmodel.v1.ListModelsResponse"9\x82\xd3\xe4\x93\x023\x121/viam/api/v1/service/chatmodel/{name}/list_models\x12\xa8\x01\n\x0bCountTokens\x12-.viam.service.chatmodel.v1.CountTokensRequest\x1a..viam.service.chatmodel.v1.CountTokensResponse":\x82\xd3\xe4\x93\x024"2/viam/api/v1/service/chatmodel/{name}/count_tokens\x12\x8f\x01\n\x05Embed\x12\'.viam.service.chatmodel.v1.EmbedRequest\x1a(.viam.service.chatmodel.v1.EmbedResponse"3\x82\xd3\xe4\x93\x02-"+/viam/api/v1/service/chatmodel/{name}/embed\x12\xa8\x01\n\x0bLoadAdapter\x12-.viam.service.chatmodel.v1.LoadAdapterRequest\x1a..viam.service.chatmodel.v1.LoadAdapterResponse":\x82\xd3\xe4\x93\x024"2/viam/api/v1/service/chatmodel/{name}/load_adapter\x12\xb0\x01\n\rUnloadAdapter\x12/.viam.service.chatmodel.v1.UnloadAdapterRequest\x1a0.viam.service.chatmodel.v1.UnloadAdapterResponse"<\x82\xd3\xe4\x93\x026"4/viam/api/v1/service/chatmodel/{name}/unload_adapter\x12\x8a\x01\n\tDoCommand\x12 .viam.common.v1.DoCommandRequest\x1a!.viam.common.v1.DoCommandResponse"8\x82\xd3\xe4\x93\x022"0/viam/api/v1/service/chatmodel/{name}/do_command\x12\x8a\x01\n\tGetStatus\x12 .viam.common.v1.GetStatusRequest\x1a!.viam.common.v1.GetStatusResponse"8\x82\xd3\xe4\x93\x022\x120/viam/api/v1/service/chatmodel/{name}/get_statusBE\n\x1dcom.viam.service.chatmodel.v1Z$go.viam.com/api/service/chatmodel/v1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'service.chatmodel.v1.chatmodel_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'\n\x1dcom.viam.service.chatmodel.v1Z$go.viam.com/api/service/chatmodel/v1'
    _globals['_CHATMODELSERVICE'].methods_by_name['Chat']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['Chat']._serialized_options = b'\x82\xd3\xe4\x93\x02,"*/viam/api/v1/service/chatmodel/{name}/chat'
    _globals['_CHATMODELSERVICE'].methods_by_name['ListModels']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['ListModels']._serialized_options = b'\x82\xd3\xe4\x93\x023\x121/viam/api/v1/service/chatmodel/{name}/list_models'
    _globals['_CHATMODELSERVICE'].methods_by_name['CountTokens']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['CountTokens']._serialized_options = b'\x82\xd3\xe4\x93\x024"2/viam/api/v1/service/chatmodel/{name}/count_tokens'
    _globals['_CHATMODELSERVICE'].methods_by_name['Embed']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['Embed']._serialized_options = b'\x82\xd3\xe4\x93\x02-"+/viam/api/v1/service/chatmodel/{name}/embed'
    _globals['_CHATMODELSERVICE'].methods_by_name['LoadAdapter']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['LoadAdapter']._serialized_options = b'\x82\xd3\xe4\x93\x024"2/viam/api/v1/service/chatmodel/{name}/load_adapter'
    _globals['_CHATMODELSERVICE'].methods_by_name['UnloadAdapter']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['UnloadAdapter']._serialized_options = b'\x82\xd3\xe4\x93\x026"4/viam/api/v1/service/chatmodel/{name}/unload_adapter'
    _globals['_CHATMODELSERVICE'].methods_by_name['DoCommand']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['DoCommand']._serialized_options = b'\x82\xd3\xe4\x93\x022"0/viam/api/v1/service/chatmodel/{name}/do_command'
    _globals['_CHATMODELSERVICE'].methods_by_name['GetStatus']._loaded_options = None
    _globals['_CHATMODELSERVICE'].methods_by_name['GetStatus']._serialized_options = b'\x82\xd3\xe4\x93\x022\x120/viam/api/v1/service/chatmodel/{name}/get_status'
    _globals['_ROLE']._serialized_start = 5193
    _globals['_ROLE']._serialized_end = 5288
    _globals['_FINISHREASON']._serialized_start = 5291
    _globals['_FINISHREASON']._serialized_end = 5450
    _globals['_TOOLCHOICEMODE']._serialized_start = 5452
    _globals['_TOOLCHOICEMODE']._serialized_end = 5560
    _globals['_REASONINGEFFORT']._serialized_start = 5563
    _globals['_REASONINGEFFORT']._serialized_end = 5726
    _globals['_IMAGE']._serialized_start = 151
    _globals['_IMAGE']._serialized_end = 207
    _globals['_AUDIO']._serialized_start = 210
    _globals['_AUDIO']._serialized_end = 356
    _globals['_CONTENTPART']._serialized_start = 359
    _globals['_CONTENTPART']._serialized_end = 518
    _globals['_TOOLCALL']._serialized_start = 520
    _globals['_TOOLCALL']._serialized_end = 596
    _globals['_MESSAGE']._serialized_start = 599
    _globals['_MESSAGE']._serialized_end = 879
    _globals['_TOOL']._serialized_start = 881
    _globals['_TOOL']._serialized_end = 998
    _globals['_TOOLCHOICE']._serialized_start = 1000
    _globals['_TOOLCHOICE']._serialized_end = 1118
    _globals['_SAMPLINGPARAMS']._serialized_start = 1121
    _globals['_SAMPLINGPARAMS']._serialized_end = 1510
    _globals['_REASONINGPARAMS']._serialized_start = 1513
    _globals['_REASONINGPARAMS']._serialized_end = 1701
    _globals['_AUDIOOUTPUTPARAMS']._serialized_start = 1704
    _globals['_AUDIOOUTPUTPARAMS']._serialized_end = 1832
    _globals['_RESPONSEFORMAT']._serialized_start = 1834
    _globals['_RESPONSEFORMAT']._serialized_end = 1955
    _globals['_USAGE']._serialized_start = 1958
    _globals['_USAGE']._serialized_end = 2175
    _globals['_CHATREQUEST']._serialized_start = 2178
    _globals['_CHATREQUEST']._serialized_end = 2781
    _globals['_TOOLCALLDELTA']._serialized_start = 2783
    _globals['_TOOLCALLDELTA']._serialized_end = 2897
    _globals['_CHATRESPONSE']._serialized_start = 2900
    _globals['_CHATRESPONSE']._serialized_end = 3304
    _globals['_AUDIODELTA']._serialized_start = 3307
    _globals['_AUDIODELTA']._serialized_end = 3469
    _globals['_MODELINFO']._serialized_start = 3472
    _globals['_MODELINFO']._serialized_end = 3980
    _globals['_LISTMODELSREQUEST']._serialized_start = 3982
    _globals['_LISTMODELSREQUEST']._serialized_end = 4068
    _globals['_LISTMODELSRESPONSE']._serialized_start = 4070
    _globals['_LISTMODELSRESPONSE']._serialized_end = 4152
    _globals['_COUNTTOKENSREQUEST']._serialized_start = 4155
    _globals['_COUNTTOKENSREQUEST']._serialized_end = 4383
    _globals['_COUNTTOKENSRESPONSE']._serialized_start = 4385
    _globals['_COUNTTOKENSRESPONSE']._serialized_end = 4478
    _globals['_EMBEDREQUEST']._serialized_start = 4481
    _globals['_EMBEDREQUEST']._serialized_end = 4660
    _globals['_EMBEDDING']._serialized_start = 4662
    _globals['_EMBEDDING']._serialized_end = 4697
    _globals['_EMBEDRESPONSE']._serialized_start = 4700
    _globals['_EMBEDRESPONSE']._serialized_end = 4841
    _globals['_LOADADAPTERREQUEST']._serialized_start = 4844
    _globals['_LOADADAPTERREQUEST']._serialized_end = 5017
    _globals['_LOADADAPTERRESPONSE']._serialized_start = 5019
    _globals['_LOADADAPTERRESPONSE']._serialized_end = 5040
    _globals['_UNLOADADAPTERREQUEST']._serialized_start = 5042
    _globals['_UNLOADADAPTERREQUEST']._serialized_end = 5166
    _globals['_UNLOADADAPTERRESPONSE']._serialized_start = 5168
    _globals['_UNLOADADAPTERRESPONSE']._serialized_end = 5191
    _globals['_CHATMODELSERVICE']._serialized_start = 5729
    _globals['_CHATMODELSERVICE']._serialized_end = 7007