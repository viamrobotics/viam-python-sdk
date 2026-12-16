import pytest
from grpclib.testing import ChannelFor

from viam.proto.common import DoCommandRequest, DoCommandResponse, GetStatusRequest, GetStatusResponse
from viam.proto.service.chatmodel import (
    ChatModelServiceStub,
    ChatRequest,
    ContentPart,
    CountTokensRequest,
    CountTokensResponse,
    EmbedRequest,
    EmbedResponse,
    ListModelsRequest,
    ListModelsResponse,
    LoadAdapterRequest,
    LoadAdapterResponse,
    Message,
    Role,
    UnloadAdapterRequest,
    UnloadAdapterResponse,
)
from viam.resource.manager import ResourceManager
from viam.services.chatmodel import ChatModel, ChatModelClient
from viam.services.chatmodel.service import ChatModelRPCService
from viam.utils import dict_to_struct, struct_to_dict

from .mocks.services import MockChatModel

CHATMODEL_SERVICE_NAME = "chatmodel1"


@pytest.fixture(scope="function")
def chatmodel() -> MockChatModel:
    return MockChatModel(CHATMODEL_SERVICE_NAME)


@pytest.fixture(scope="function")
def service(chatmodel: MockChatModel) -> ChatModelRPCService:
    return ChatModelRPCService(ResourceManager([chatmodel]))


class TestChatModel:
    def test_create_text_message(self):
        message = ChatModel.create_text_message(Role.ROLE_USER, "Hello!")
        assert message == Message(role=Role.ROLE_USER, content=[ContentPart(text="Hello!")])
        assert MockChatModel.create_text_message(Role.ROLE_ASSISTANT, "Hi").role == Role.ROLE_ASSISTANT

    async def test_chat(self, chatmodel: MockChatModel):
        messages = [Message(role=Role.ROLE_USER, content=[ContentPart(text="Hello!")])]
        extra = {"foo": "chatmodel"}
        timeout = 1.0
        chunks = []
        async for chunk in chatmodel.chat(messages, model="test-model", extra=extra, timeout=timeout):
            chunks.append(chunk)
        assert chatmodel.messages == messages
        assert chatmodel.model == "test-model"
        assert chatmodel.extra == extra
        assert chatmodel.timeout == timeout
        assert len(chunks) == 2
        assert chunks[0].content_delta == "Hello"
        assert chunks[1].content_delta == ", world!"

    async def test_list_models(self, chatmodel: MockChatModel):
        extra = {"foo": "chatmodel"}
        timeout = 2.0
        response = await chatmodel.list_models(extra=extra, timeout=timeout)
        assert chatmodel.extra == extra
        assert chatmodel.timeout == timeout
        assert len(response) == 1
        assert response[0].id == "test-model"

    async def test_count_tokens(self, chatmodel: MockChatModel):
        messages = [Message(role=Role.ROLE_USER, content=[ContentPart(text="Hello!")])]
        extra = {"foo": "chatmodel"}
        timeout = 3.0
        response = await chatmodel.count_tokens(messages, model="test-model", extra=extra, timeout=timeout)
        assert chatmodel.messages == messages
        assert chatmodel.model == "test-model"
        assert chatmodel.extra == extra
        assert chatmodel.timeout == timeout
        assert response.token_count == 42
        assert response.context_length == 4096

    async def test_embed(self, chatmodel: MockChatModel):
        inputs = ["hello", "world"]
        extra = {"foo": "chatmodel"}
        timeout = 4.0
        response = await chatmodel.embed(inputs, model="test-model", dimensions=3, extra=extra, timeout=timeout)
        assert chatmodel.inputs == inputs
        assert chatmodel.model == "test-model"
        assert chatmodel.dimensions == 3
        assert chatmodel.extra == extra
        assert chatmodel.timeout == timeout
        assert len(response.embeddings) == 2

    async def test_load_adapter(self, chatmodel: MockChatModel):
        extra = {"foo": "chatmodel"}
        timeout = 5.0
        await chatmodel.load_adapter("my-adapter", "/path/to/adapter", base_model="base", extra=extra, timeout=timeout)
        assert chatmodel.adapter_name == "my-adapter"
        assert chatmodel.path == "/path/to/adapter"
        assert chatmodel.base_model == "base"
        assert chatmodel.extra == extra
        assert chatmodel.timeout == timeout

    async def test_unload_adapter(self, chatmodel: MockChatModel):
        extra = {"foo": "chatmodel"}
        timeout = 6.0
        await chatmodel.unload_adapter("my-adapter", extra=extra, timeout=timeout)
        assert chatmodel.adapter_name == "my-adapter"
        assert chatmodel.extra == extra
        assert chatmodel.timeout == timeout

    async def test_do_command(self, chatmodel: MockChatModel):
        command = {"command": "args"}
        timeout = 7.0
        response = await chatmodel.do_command(command, timeout=timeout)
        assert chatmodel.timeout == timeout
        assert response["cmd"] == command

    async def test_get_status(self, chatmodel: MockChatModel):
        status = await chatmodel.get_status()
        assert status == {}


class TestService:
    async def test_chat(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            messages = [Message(role=Role.ROLE_USER, content=[ContentPart(text="Hello!")])]
            extra = {"cmd": "chatmodel"}
            request = ChatRequest(name=chatmodel.name, messages=messages, extra=dict_to_struct(extra))
            chunks = []
            async with client.Chat.open() as stream:
                await stream.send_message(request, end=True)
                async for response in stream:
                    chunks.append(response)
            assert chatmodel.extra == extra
            assert len(chunks) == 2
            assert chunks[0].content_delta == "Hello"

    async def test_list_models(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            extra = {"cmd": "chatmodel"}
            request = ListModelsRequest(name=chatmodel.name, extra=dict_to_struct(extra))
            response: ListModelsResponse = await client.ListModels(request)
            assert chatmodel.extra == extra
            assert len(response.models) == 1
            assert response.models[0].id == "test-model"

    async def test_count_tokens(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            messages = [Message(role=Role.ROLE_USER, content=[ContentPart(text="Hello!")])]
            extra = {"cmd": "chatmodel"}
            request = CountTokensRequest(name=chatmodel.name, messages=messages, extra=dict_to_struct(extra))
            response: CountTokensResponse = await client.CountTokens(request)
            assert chatmodel.messages == messages
            assert chatmodel.extra == extra
            assert response.token_count == 42
            assert response.context_length == 4096

    async def test_embed(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            extra = {"cmd": "chatmodel"}
            request = EmbedRequest(name=chatmodel.name, inputs=["hello"], extra=dict_to_struct(extra))
            response: EmbedResponse = await client.Embed(request)
            assert chatmodel.inputs == ["hello"]
            assert chatmodel.extra == extra
            assert len(response.embeddings) == 1

    async def test_load_adapter(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            extra = {"cmd": "chatmodel"}
            request = LoadAdapterRequest(name=chatmodel.name, adapter_name="my-adapter", path="/path", extra=dict_to_struct(extra))
            response: LoadAdapterResponse = await client.LoadAdapter(request)
            assert chatmodel.adapter_name == "my-adapter"
            assert chatmodel.path == "/path"
            assert chatmodel.extra == extra
            assert response == LoadAdapterResponse()

    async def test_unload_adapter(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            extra = {"cmd": "chatmodel"}
            request = UnloadAdapterRequest(name=chatmodel.name, adapter_name="my-adapter", extra=dict_to_struct(extra))
            response: UnloadAdapterResponse = await client.UnloadAdapter(request)
            assert chatmodel.adapter_name == "my-adapter"
            assert chatmodel.extra == extra
            assert response == UnloadAdapterResponse()

    async def test_do_command(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            command = {"command": "args"}
            request = DoCommandRequest(name=chatmodel.name, command=dict_to_struct(command))
            response: DoCommandResponse = await client.DoCommand(request)
            assert struct_to_dict(response.result)["cmd"] == command

    async def test_get_status(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelServiceStub(channel)
            request = GetStatusRequest(name=chatmodel.name)
            response: GetStatusResponse = await client.GetStatus(request)
            assert struct_to_dict(response.result) == {}


class TestClient:
    async def test_chat(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            messages = [Message(role=Role.ROLE_USER, content=[ContentPart(text="Hello!")])]
            extra = {"foo": "chatmodel"}
            chunks = []
            async for chunk in client.chat(messages, extra=extra):
                chunks.append(chunk)
            assert chatmodel.extra == extra
            assert len(chunks) == 2
            assert chunks[0].content_delta == "Hello"
            assert chunks[1].content_delta == ", world!"

    async def test_list_models(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            extra = {"foo": "chatmodel"}
            response = await client.list_models(extra=extra)
            assert chatmodel.extra == extra
            assert len(response) == 1
            assert response[0].id == "test-model"

    async def test_count_tokens(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            messages = [Message(role=Role.ROLE_USER, content=[ContentPart(text="Hello!")])]
            extra = {"foo": "chatmodel"}
            response = await client.count_tokens(messages, extra=extra)
            assert chatmodel.messages == messages
            assert chatmodel.extra == extra
            assert response.token_count == 42
            assert response.context_length == 4096

    async def test_embed(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            extra = {"foo": "chatmodel"}
            response = await client.embed(["hello", "world"], dimensions=3, extra=extra)
            assert chatmodel.inputs == ["hello", "world"]
            assert chatmodel.dimensions == 3
            assert chatmodel.extra == extra
            assert len(response.embeddings) == 2

    async def test_load_adapter(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            extra = {"foo": "chatmodel"}
            await client.load_adapter("my-adapter", "/path/to/adapter", base_model="base", extra=extra)
            assert chatmodel.adapter_name == "my-adapter"
            assert chatmodel.path == "/path/to/adapter"
            assert chatmodel.base_model == "base"
            assert chatmodel.extra == extra

    async def test_unload_adapter(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            extra = {"foo": "chatmodel"}
            await client.unload_adapter("my-adapter", extra=extra)
            assert chatmodel.adapter_name == "my-adapter"
            assert chatmodel.extra == extra

    async def test_do_command(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            command = {"command": "args"}
            response = await client.do_command(command)
            assert response["cmd"] == command

    async def test_get_status(self, chatmodel: MockChatModel, service: ChatModelRPCService):
        async with ChannelFor([service]) as channel:
            client = ChatModelClient(CHATMODEL_SERVICE_NAME, channel)
            status = await client.get_status()
            assert status == {}
