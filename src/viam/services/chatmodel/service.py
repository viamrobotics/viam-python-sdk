from grpclib.server import Stream

from viam.proto.common import DoCommandRequest, DoCommandResponse, GetStatusRequest, GetStatusResponse
from viam.proto.service.chatmodel import (
    ChatRequest,
    ChatResponse,
    CountTokensRequest,
    CountTokensResponse,
    EmbedRequest,
    EmbedResponse,
    ListModelsRequest,
    ListModelsResponse,
    LoadAdapterRequest,
    LoadAdapterResponse,
    UnimplementedChatModelServiceBase,
    UnloadAdapterRequest,
    UnloadAdapterResponse,
)
from viam.resource.rpc_service_base import ResourceRPCServiceBase
from viam.utils import dict_to_struct, struct_to_dict

from .chatmodel import ChatModel


class ChatModelRPCService(UnimplementedChatModelServiceBase, ResourceRPCServiceBase[ChatModel]):
    RESOURCE_TYPE = ChatModel

    async def Chat(self, stream: Stream[ChatRequest, ChatResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        async for response in chatmodel.chat(
            list(request.messages),
            model=request.model,
            tools=list(request.tools),
            tool_choice=request.tool_choice if request.HasField("tool_choice") else None,
            sampling=request.sampling if request.HasField("sampling") else None,
            response_format=request.response_format if request.HasField("response_format") else None,
            reasoning=request.reasoning if request.HasField("reasoning") else None,
            audio_output=request.audio_output if request.HasField("audio_output") else None,
            extra=struct_to_dict(request.extra),
            timeout=timeout,
        ):  # pyright: ignore [reportGeneralTypeIssues]
            await stream.send_message(response)

    async def ListModels(self, stream: Stream[ListModelsRequest, ListModelsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        models = await chatmodel.list_models(extra=struct_to_dict(request.extra), timeout=timeout)
        await stream.send_message(ListModelsResponse(models=models))

    async def CountTokens(self, stream: Stream[CountTokensRequest, CountTokensResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        response = await chatmodel.count_tokens(
            list(request.messages),
            model=request.model,
            tools=list(request.tools),
            extra=struct_to_dict(request.extra),
            timeout=timeout,
        )
        await stream.send_message(response)

    async def Embed(self, stream: Stream[EmbedRequest, EmbedResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        response = await chatmodel.embed(
            list(request.inputs),
            model=request.model,
            dimensions=request.dimensions if request.HasField("dimensions") else None,
            extra=struct_to_dict(request.extra),
            timeout=timeout,
        )
        await stream.send_message(response)

    async def LoadAdapter(self, stream: Stream[LoadAdapterRequest, LoadAdapterResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        await chatmodel.load_adapter(
            request.adapter_name,
            request.path,
            base_model=request.base_model,
            extra=struct_to_dict(request.extra),
            timeout=timeout,
        )
        await stream.send_message(LoadAdapterResponse())

    async def UnloadAdapter(self, stream: Stream[UnloadAdapterRequest, UnloadAdapterResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        await chatmodel.unload_adapter(
            request.adapter_name,
            extra=struct_to_dict(request.extra),
            timeout=timeout,
        )
        await stream.send_message(UnloadAdapterResponse())

    async def DoCommand(self, stream: Stream[DoCommandRequest, DoCommandResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        result = await chatmodel.do_command(struct_to_dict(request.command), timeout=timeout)
        await stream.send_message(DoCommandResponse(result=dict_to_struct(result)))

    async def GetStatus(self, stream: Stream[GetStatusRequest, GetStatusResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        chatmodel = self.get_resource(request.name)
        timeout = stream.deadline.time_remaining() if stream.deadline else None
        result = await chatmodel.get_status(timeout=timeout, metadata=stream.metadata)
        response = GetStatusResponse(result=dict_to_struct(result))
        await stream.send_message(response)
