from viam.proto.service.chatmodel import (
    Audio,
    AudioDelta,
    AudioOutputParams,
    ChatResponse,
    ContentPart,
    CountTokensResponse,
    Embedding,
    EmbedResponse,
    FinishReason,
    Image,
    Message,
    ModelInfo,
    ReasoningEffort,
    ReasoningParams,
    ResponseFormat,
    Role,
    SamplingParams,
    Tool,
    ToolCall,
    ToolCallDelta,
    ToolChoice,
    ToolChoiceMode,
    Usage,
)
from viam.resource.registry import Registry, ResourceRegistration

from .chatmodel import ChatModel
from .client import ChatModelClient
from .service import ChatModelRPCService

__all__ = [
    "ChatModel",
    "ChatModelClient",
    "ChatModelRPCService",
    "Audio",
    "AudioDelta",
    "AudioOutputParams",
    "ChatResponse",
    "ContentPart",
    "CountTokensResponse",
    "Embedding",
    "EmbedResponse",
    "FinishReason",
    "Image",
    "Message",
    "ModelInfo",
    "ReasoningEffort",
    "ReasoningParams",
    "ResponseFormat",
    "Role",
    "SamplingParams",
    "Tool",
    "ToolCall",
    "ToolCallDelta",
    "ToolChoice",
    "ToolChoiceMode",
    "Usage",
]

Registry.register_api(ResourceRegistration(ChatModel, ChatModelRPCService, lambda name, channel: ChatModelClient(name, channel)))
