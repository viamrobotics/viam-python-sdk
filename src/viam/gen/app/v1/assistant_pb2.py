"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(_runtime_version.Domain.PUBLIC, 6, 33, 5, '', 'app/v1/assistant.proto')
_sym_db = _symbol_database.Default()
from google.protobuf import duration_pb2 as google_dot_protobuf_dot_duration__pb2
from google.protobuf import timestamp_pb2 as google_dot_protobuf_dot_timestamp__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x16app/v1/assistant.proto\x12\x0bviam.app.v1\x1a\x1egoogle/protobuf/duration.proto\x1a\x1fgoogle/protobuf/timestamp.proto"\xe7\x01\n\x1cAssistantConversationContext\x12\'\n\x0forganization_id\x18\x01 \x01(\tR\x0eorganizationId\x12\x1f\n\x0blocation_id\x18\x02 \x01(\tR\nlocationId\x12\x19\n\x08robot_id\x18\x03 \x01(\tR\x07robotId\x12\x17\n\x07part_id\x18\x04 \x01(\tR\x06partId\x12\x1f\n\x0bfragment_id\x18\x05 \x01(\tR\nfragmentId\x12(\n\x10inline_module_id\x18\x06 \x01(\tR\x0einlineModuleId"\xa6\x03\n\x1aStreamAssistantTurnRequest\x12\'\n\x0fconversation_id\x18\x01 \x01(\tR\x0econversationId\x12C\n\x07context\x18\x02 \x01(\x0b2).viam.app.v1.AssistantConversationContextR\x07context\x12#\n\x0cuser_message\x18\x03 \x01(\tH\x00R\x0buserMessage\x12V\n\x12client_tool_result\x18\x04 \x01(\x0b2&.viam.app.v1.AssistantClientToolResultH\x00R\x10clientToolResult\x12\x14\n\x05model\x18\x05 \x01(\tR\x05model\x12M\n\x0cclient_tools\x18\x06 \x03(\x0b2*.viam.app.v1.AssistantClientToolDefinitionR\x0bclientTools\x12/\n\x13client_instructions\x18\x07 \x01(\tR\x12clientInstructionsB\x07\n\x05input"\x97\x01\n\x1dAssistantClientToolDefinition\x12\x12\n\x04name\x18\x01 \x01(\tR\x04name\x12 \n\x0bdescription\x18\x02 \x01(\tR\x0bdescription\x12*\n\x11input_schema_json\x18\x03 \x01(\tR\x0finputSchemaJson\x12\x14\n\x05title\x18\x04 \x01(\tR\x05title"p\n\x19AssistantClientToolResult\x12\x1e\n\x0btool_use_id\x18\x01 \x01(\tR\ttoolUseId\x12\x18\n\x07content\x18\x02 \x01(\tR\x07content\x12\x19\n\x08is_error\x18\x03 \x01(\x08R\x07isError"\x83\x04\n\x1bStreamAssistantTurnResponse\x12O\n\x0cconversation\x18\x01 \x01(\x0b2).viam.app.v1.AssistantConversationStartedH\x00R\x0cconversation\x12@\n\ntext_delta\x18\x02 \x01(\x0b2\x1f.viam.app.v1.AssistantTextDeltaH\x00R\ttextDelta\x12C\n\x0btool_status\x18\x03 \x01(\x0b2 .viam.app.v1.AssistantToolStatusH\x00R\ntoolStatus\x12C\n\x0bclient_tool\x18\x04 \x01(\x0b2 .viam.app.v1.AssistantClientToolH\x00R\nclientTool\x12@\n\x08complete\x18\x05 \x01(\x0b2".viam.app.v1.AssistantTurnCompleteH\x00R\x08complete\x127\n\x05usage\x18\x06 \x01(\x0b2\x1f.viam.app.v1.AssistantTurnUsageH\x00R\x05usage\x12C\n\x0btool_result\x18\x07 \x01(\x0b2 .viam.app.v1.AssistantToolResultH\x00R\ntoolResultB\x07\n\x05event"G\n\x1cAssistantConversationStarted\x12\'\n\x0fconversation_id\x18\x01 \x01(\tR\x0econversationId"I\n\x12AssistantTextDelta\x12\x12\n\x04text\x18\x01 \x01(\tR\x04text\x12\x1f\n\x0bblock_index\x18\x02 \x01(\rR\nblockIndex"h\n\x13AssistantToolStatus\x12\x1b\n\ttool_name\x18\x01 \x01(\tR\x08toolName\x12\x14\n\x05label\x18\x02 \x01(\tR\x05label\x12\x1e\n\x0btool_use_id\x18\x03 \x01(\tR\ttoolUseId"\xda\x01\n\x13AssistantToolResult\x12\x1e\n\x0btool_use_id\x18\x01 \x01(\tR\ttoolUseId\x12\x1b\n\ttool_name\x18\x02 \x01(\tR\x08toolName\x12\x14\n\x05label\x18\x03 \x01(\tR\x05label\x12\x1d\n\ninput_json\x18\x04 \x01(\tR\tinputJson\x12\x18\n\x07content\x18\x05 \x01(\tR\x07content\x12\x1c\n\ttruncated\x18\x06 \x01(\x08R\ttruncated\x12\x19\n\x08is_error\x18\x07 \x01(\x08R\x07isError"h\n\x13AssistantClientTool\x12\x1e\n\x0btool_use_id\x18\x01 \x01(\tR\ttoolUseId\x12\x12\n\x04name\x18\x02 \x01(\tR\x04name\x12\x1d\n\ninput_json\x18\x03 \x01(\tR\tinputJson"\xa4\x01\n\x15AssistantTurnComplete\x12A\n\x0bstop_reason\x18\x01 \x01(\x0e2 .viam.app.v1.AssistantStopReasonR\nstopReason\x121\n\x12answer_block_index\x18\x02 \x01(\rH\x00R\x10answerBlockIndex\x88\x01\x01B\x15\n\x13_answer_block_index"\x9b\x01\n\x12AssistantTurnUsage\x12!\n\x0cserved_model\x18\x01 \x01(\tR\x0bservedModel\x12B\n\x1borganization_month_cost_usd\x18\x02 \x01(\x01H\x00R\x18organizationMonthCostUsd\x88\x01\x01B\x1e\n\x1c_organization_month_cost_usd"\xee\x01\n!ListAssistantConversationsRequest\x12\'\n\x0forganization_id\x18\x01 \x01(\tR\x0eorganizationId\x12\x1b\n\tpage_size\x18\x02 \x01(\rR\x08pageSize\x12\x1d\n\npage_token\x18\x03 \x01(\tR\tpageToken\x12\x19\n\x08robot_id\x18\x04 \x01(\tR\x07robotId\x12\x1f\n\x0bfragment_id\x18\x05 \x01(\tR\nfragmentId\x12(\n\x10inline_module_id\x18\x06 \x01(\tR\x0einlineModuleId"\xb3\x01\n\x1dAssistantConversationListItem\x12\'\n\x0fconversation_id\x18\x01 \x01(\tR\x0econversationId\x12\x14\n\x05title\x18\x02 \x01(\tR\x05title\x129\n\nupdated_at\x18\x03 \x01(\x0b2\x1a.google.protobuf.TimestampR\tupdatedAt\x12\x18\n\x07running\x18\x04 \x01(\x08R\x07running"\x9e\x01\n"ListAssistantConversationsResponse\x12P\n\rconversations\x18\x01 \x03(\x0b2*.viam.app.v1.AssistantConversationListItemR\rconversations\x12&\n\x0fnext_page_token\x18\x02 \x01(\tR\rnextPageToken"C\n\x18StopAssistantTurnRequest\x12\'\n\x0fconversation_id\x18\x01 \x01(\tR\x0econversationId"\x1b\n\x19StopAssistantTurnResponse"J\n\x1fGetAssistantConversationRequest\x12\'\n\x0fconversation_id\x18\x01 \x01(\tR\x0econversationId"\x98\x02\n\x1aAssistantTranscriptMessage\x125\n\x04role\x18\x01 \x01(\x0e2!.viam.app.v1.AssistantMessageRoleR\x04role\x12\x12\n\x04text\x18\x02 \x01(\tR\x04text\x129\n\ncreated_at\x18\x03 \x01(\x0b2\x1a.google.protobuf.TimestampR\tcreatedAt\x12:\n\x05steps\x18\x04 \x03(\x0b2$.viam.app.v1.AssistantTranscriptStepR\x05steps\x128\n\nworked_for\x18\x05 \x01(\x0b2\x19.google.protobuf.DurationR\tworkedFor"\xbe\x01\n\x17AssistantTranscriptStep\x12\x1e\n\tnarration\x18\x01 \x01(\tH\x00R\tnarration\x126\n\x04tool\x18\x02 \x01(\x0b2 .viam.app.v1.AssistantToolStatusH\x00R\x04tool\x12C\n\x0btool_result\x18\x03 \x01(\x0b2 .viam.app.v1.AssistantToolResultH\x00R\ntoolResultB\x06\n\x04step"\xeb\x02\n GetAssistantConversationResponse\x12C\n\x08messages\x18\x01 \x03(\x0b2\'.viam.app.v1.AssistantTranscriptMessageR\x08messages\x12J\n\x10open_client_tool\x18\x02 \x01(\x0b2 .viam.app.v1.AssistantClientToolR\x0eopenClientTool\x12C\n\x07context\x18\x03 \x01(\x0b2).viam.app.v1.AssistantConversationContextR\x07context\x12\x14\n\x05model\x18\x04 \x01(\tR\x05model\x12\x18\n\x07running\x18\x05 \x01(\x08R\x07running\x12A\n\x0bstop_reason\x18\x06 \x01(\x0e2 .viam.app.v1.AssistantStopReasonR\nstopReason"E\n\x1aListAssistantModelsRequest\x12\'\n\x0forganization_id\x18\x01 \x01(\tR\x0eorganizationId"X\n\x0eAssistantModel\x12\x0e\n\x02id\x18\x01 \x01(\tR\x02id\x12\x14\n\x05label\x18\x02 \x01(\tR\x05label\x12 \n\x0bdescription\x18\x03 \x01(\tR\x0bdescription"w\n\x1bListAssistantModelsResponse\x123\n\x06models\x18\x01 \x03(\x0b2\x1b.viam.app.v1.AssistantModelR\x06models\x12#\n\rdefault_model\x18\x02 \x01(\tR\x0cdefaultModel"\x9e\x01\n\x1eSubmitAssistantFeedbackRequest\x12\'\n\x0fconversation_id\x18\x01 \x01(\tR\x0econversationId\x129\n\x05grade\x18\x02 \x01(\x0e2#.viam.app.v1.AssistantFeedbackGradeR\x05grade\x12\x18\n\x07comment\x18\x03 \x01(\tR\x07comment"!\n\x1fSubmitAssistantFeedbackResponse"_\n\x18GetAssistantUsageRequest\x12C\n\x07context\x18\x01 \x01(\x0b2).viam.app.v1.AssistantConversationContextR\x07context"\x7f\n\x19GetAssistantUsageResponse\x12B\n\x1borganization_month_cost_usd\x18\x01 \x01(\x01H\x00R\x18organizationMonthCostUsd\x88\x01\x01B\x1e\n\x1c_organization_month_cost_usd"K\n\x0eAssistantError\x129\n\x06reason\x18\x01 \x01(\x0e2!.viam.app.v1.AssistantErrorReasonR\x06reason*\xdc\x01\n\x13AssistantStopReason\x12%\n!ASSISTANT_STOP_REASON_UNSPECIFIED\x10\x00\x12"\n\x1eASSISTANT_STOP_REASON_END_TURN\x10\x01\x12$\n ASSISTANT_STOP_REASON_MAX_TOKENS\x10\x02\x121\n-ASSISTANT_STOP_REASON_CONTEXT_WINDOW_EXCEEDED\x10\x03\x12!\n\x1dASSISTANT_STOP_REASON_STOPPED\x10\x04*\x85\x01\n\x14AssistantMessageRole\x12&\n"ASSISTANT_MESSAGE_ROLE_UNSPECIFIED\x10\x00\x12\x1f\n\x1bASSISTANT_MESSAGE_ROLE_USER\x10\x01\x12$\n ASSISTANT_MESSAGE_ROLE_ASSISTANT\x10\x02*\x90\x01\n\x16AssistantFeedbackGrade\x12(\n$ASSISTANT_FEEDBACK_GRADE_UNSPECIFIED\x10\x00\x12%\n!ASSISTANT_FEEDBACK_GRADE_POSITIVE\x10\x01\x12%\n!ASSISTANT_FEEDBACK_GRADE_NEGATIVE\x10\x02*\x8e\x04\n\x14AssistantErrorReason\x12&\n"ASSISTANT_ERROR_REASON_UNSPECIFIED\x10\x00\x120\n,ASSISTANT_ERROR_REASON_CONVERSATION_TOO_LONG\x10\x01\x12\'\n#ASSISTANT_ERROR_REASON_TURN_RUNNING\x10\x02\x12/\n+ASSISTANT_ERROR_REASON_CONVERSATION_CHANGED\x10\x03\x12&\n"ASSISTANT_ERROR_REASON_TURN_FAILED\x10\x04\x120\n,ASSISTANT_ERROR_REASON_ASSISTANT_UNAVAILABLE\x10\x05\x122\n.ASSISTANT_ERROR_REASON_NO_BILLING_ORGANIZATION\x10\x06\x12(\n$ASSISTANT_ERROR_REASON_UNKNOWN_MODEL\x10\x07\x121\n-ASSISTANT_ERROR_REASON_NO_CLIENT_TOOL_WAITING\x10\x08\x12&\n"ASSISTANT_ERROR_REASON_EMPTY_INPUT\x10\t\x12/\n+ASSISTANT_ERROR_REASON_INVALID_CLIENT_TOOLS\x10\nB\x18Z\x16go.viam.com/api/app/v1b\x06proto3')
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'app.v1.assistant_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
    _globals['DESCRIPTOR']._loaded_options = None
    _globals['DESCRIPTOR']._serialized_options = b'Z\x16go.viam.com/api/app/v1'
    _globals['_ASSISTANTSTOPREASON']._serialized_start = 4837
    _globals['_ASSISTANTSTOPREASON']._serialized_end = 5057
    _globals['_ASSISTANTMESSAGEROLE']._serialized_start = 5060
    _globals['_ASSISTANTMESSAGEROLE']._serialized_end = 5193
    _globals['_ASSISTANTFEEDBACKGRADE']._serialized_start = 5196
    _globals['_ASSISTANTFEEDBACKGRADE']._serialized_end = 5340
    _globals['_ASSISTANTERRORREASON']._serialized_start = 5343
    _globals['_ASSISTANTERRORREASON']._serialized_end = 5869
    _globals['_ASSISTANTCONVERSATIONCONTEXT']._serialized_start = 105
    _globals['_ASSISTANTCONVERSATIONCONTEXT']._serialized_end = 336
    _globals['_STREAMASSISTANTTURNREQUEST']._serialized_start = 339
    _globals['_STREAMASSISTANTTURNREQUEST']._serialized_end = 761
    _globals['_ASSISTANTCLIENTTOOLDEFINITION']._serialized_start = 764
    _globals['_ASSISTANTCLIENTTOOLDEFINITION']._serialized_end = 915
    _globals['_ASSISTANTCLIENTTOOLRESULT']._serialized_start = 917
    _globals['_ASSISTANTCLIENTTOOLRESULT']._serialized_end = 1029
    _globals['_STREAMASSISTANTTURNRESPONSE']._serialized_start = 1032
    _globals['_STREAMASSISTANTTURNRESPONSE']._serialized_end = 1547
    _globals['_ASSISTANTCONVERSATIONSTARTED']._serialized_start = 1549
    _globals['_ASSISTANTCONVERSATIONSTARTED']._serialized_end = 1620
    _globals['_ASSISTANTTEXTDELTA']._serialized_start = 1622
    _globals['_ASSISTANTTEXTDELTA']._serialized_end = 1695
    _globals['_ASSISTANTTOOLSTATUS']._serialized_start = 1697
    _globals['_ASSISTANTTOOLSTATUS']._serialized_end = 1801
    _globals['_ASSISTANTTOOLRESULT']._serialized_start = 1804
    _globals['_ASSISTANTTOOLRESULT']._serialized_end = 2022
    _globals['_ASSISTANTCLIENTTOOL']._serialized_start = 2024
    _globals['_ASSISTANTCLIENTTOOL']._serialized_end = 2128
    _globals['_ASSISTANTTURNCOMPLETE']._serialized_start = 2131
    _globals['_ASSISTANTTURNCOMPLETE']._serialized_end = 2295
    _globals['_ASSISTANTTURNUSAGE']._serialized_start = 2298
    _globals['_ASSISTANTTURNUSAGE']._serialized_end = 2453
    _globals['_LISTASSISTANTCONVERSATIONSREQUEST']._serialized_start = 2456
    _globals['_LISTASSISTANTCONVERSATIONSREQUEST']._serialized_end = 2694
    _globals['_ASSISTANTCONVERSATIONLISTITEM']._serialized_start = 2697
    _globals['_ASSISTANTCONVERSATIONLISTITEM']._serialized_end = 2876
    _globals['_LISTASSISTANTCONVERSATIONSRESPONSE']._serialized_start = 2879
    _globals['_LISTASSISTANTCONVERSATIONSRESPONSE']._serialized_end = 3037
    _globals['_STOPASSISTANTTURNREQUEST']._serialized_start = 3039
    _globals['_STOPASSISTANTTURNREQUEST']._serialized_end = 3106
    _globals['_STOPASSISTANTTURNRESPONSE']._serialized_start = 3108
    _globals['_STOPASSISTANTTURNRESPONSE']._serialized_end = 3135
    _globals['_GETASSISTANTCONVERSATIONREQUEST']._serialized_start = 3137
    _globals['_GETASSISTANTCONVERSATIONREQUEST']._serialized_end = 3211
    _globals['_ASSISTANTTRANSCRIPTMESSAGE']._serialized_start = 3214
    _globals['_ASSISTANTTRANSCRIPTMESSAGE']._serialized_end = 3494
    _globals['_ASSISTANTTRANSCRIPTSTEP']._serialized_start = 3497
    _globals['_ASSISTANTTRANSCRIPTSTEP']._serialized_end = 3687
    _globals['_GETASSISTANTCONVERSATIONRESPONSE']._serialized_start = 3690
    _globals['_GETASSISTANTCONVERSATIONRESPONSE']._serialized_end = 4053
    _globals['_LISTASSISTANTMODELSREQUEST']._serialized_start = 4055
    _globals['_LISTASSISTANTMODELSREQUEST']._serialized_end = 4124
    _globals['_ASSISTANTMODEL']._serialized_start = 4126
    _globals['_ASSISTANTMODEL']._serialized_end = 4214
    _globals['_LISTASSISTANTMODELSRESPONSE']._serialized_start = 4216
    _globals['_LISTASSISTANTMODELSRESPONSE']._serialized_end = 4335
    _globals['_SUBMITASSISTANTFEEDBACKREQUEST']._serialized_start = 4338
    _globals['_SUBMITASSISTANTFEEDBACKREQUEST']._serialized_end = 4496
    _globals['_SUBMITASSISTANTFEEDBACKRESPONSE']._serialized_start = 4498
    _globals['_SUBMITASSISTANTFEEDBACKRESPONSE']._serialized_end = 4531
    _globals['_GETASSISTANTUSAGEREQUEST']._serialized_start = 4533
    _globals['_GETASSISTANTUSAGEREQUEST']._serialized_end = 4628
    _globals['_GETASSISTANTUSAGERESPONSE']._serialized_start = 4630
    _globals['_GETASSISTANTUSAGERESPONSE']._serialized_end = 4757
    _globals['_ASSISTANTERROR']._serialized_start = 4759
    _globals['_ASSISTANTERROR']._serialized_end = 4834