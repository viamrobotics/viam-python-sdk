from typing import Any, AsyncGenerator, List, Mapping, Optional

from grpclib.client import Channel

from viam.proto.common import DoCommandRequest, DoCommandResponse, GetStatusRequest, GetStatusResponse
from viam.proto.service.chatmodel import (
    AudioOutputParams,
    ChatModelServiceStub,
    ChatRequest,
    ChatResponse,
    CountTokensRequest,
    CountTokensResponse,
    EmbedRequest,
    EmbedResponse,
    ListModelsRequest,
    ListModelsResponse,
    LoadAdapterRequest,
    Message,
    ModelInfo,
    ReasoningParams,
    ResponseFormat,
    SamplingParams,
    Tool,
    ToolChoice,
    UnloadAdapterRequest,
)
from viam.resource.rpc_client_base import ReconfigurableResourceRPCClientBase
from viam.utils import ValueTypes, dict_to_struct, struct_to_dict

from .chatmodel import ChatModel


class ChatModelClient(ChatModel, ReconfigurableResourceRPCClientBase):
    """
    gRPC client for the ChatModel service.
    """

    client: ChatModelServiceStub

    def __init__(self, name: str, channel: Channel):
        self.channel = channel
        self.client = ChatModelServiceStub(channel)
        super().__init__(name)

    async def chat(  # type: ignore
        self,
        messages: List[Message],
        *,
        model: str = "",
        tools: Optional[List[Tool]] = None,
        tool_choice: Optional[ToolChoice] = None,
        sampling: Optional[SamplingParams] = None,
        response_format: Optional[ResponseFormat] = None,
        reasoning: Optional[ReasoningParams] = None,
        audio_output: Optional[AudioOutputParams] = None,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> AsyncGenerator[ChatResponse, None]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = ChatRequest(
            name=self.name,
            model=model,
            messages=messages,
            tools=tools,
            tool_choice=tool_choice,
            sampling=sampling,
            response_format=response_format,
            reasoning=reasoning,
            audio_output=audio_output,
            extra=dict_to_struct(extra),
        )
        async with self.client.Chat.open(timeout=timeout, metadata=md) as stream:
            await stream.send_message(request, end=True)
            async for response in stream:
                yield response

    async def list_models(
        self,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> List[ModelInfo]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = ListModelsRequest(name=self.name, extra=dict_to_struct(extra))
        response: ListModelsResponse = await self.client.ListModels(request, timeout=timeout, metadata=md)
        return list(response.models)

    async def count_tokens(
        self,
        messages: List[Message],
        *,
        model: str = "",
        tools: Optional[List[Tool]] = None,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> CountTokensResponse:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = CountTokensRequest(
            name=self.name,
            model=model,
            messages=messages,
            tools=tools,
            extra=dict_to_struct(extra),
        )
        response: CountTokensResponse = await self.client.CountTokens(request, timeout=timeout, metadata=md)
        return response

    async def embed(
        self,
        inputs: List[str],
        *,
        model: str = "",
        dimensions: Optional[int] = None,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> EmbedResponse:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = EmbedRequest(
            name=self.name,
            model=model,
            inputs=inputs,
            dimensions=dimensions,
            extra=dict_to_struct(extra),
        )
        response: EmbedResponse = await self.client.Embed(request, timeout=timeout, metadata=md)
        return response

    async def load_adapter(
        self,
        adapter_name: str,
        path: str,
        *,
        base_model: str = "",
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> None:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = LoadAdapterRequest(
            name=self.name,
            adapter_name=adapter_name,
            path=path,
            base_model=base_model,
            extra=dict_to_struct(extra),
        )
        await self.client.LoadAdapter(request, timeout=timeout, metadata=md)

    async def unload_adapter(
        self,
        adapter_name: str,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> None:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = UnloadAdapterRequest(
            name=self.name,
            adapter_name=adapter_name,
            extra=dict_to_struct(extra),
        )
        await self.client.UnloadAdapter(request, timeout=timeout, metadata=md)

    async def do_command(
        self,
        command: Mapping[str, ValueTypes],
        *,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Mapping[str, ValueTypes]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = DoCommandRequest(
            name=self.name,
            command=dict_to_struct(command),
        )
        response: DoCommandResponse = await self.client.DoCommand(request, timeout=timeout, metadata=md)
        return struct_to_dict(response.result)

    async def get_status(
        self,
        *,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Mapping[str, ValueTypes]:
        md = kwargs.get("metadata", self.Metadata()).proto
        request = GetStatusRequest(name=self.name)
        response: GetStatusResponse = await self.client.GetStatus(request, timeout=timeout, metadata=md)
        return struct_to_dict(response.result)
