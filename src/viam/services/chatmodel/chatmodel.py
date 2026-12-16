import abc
from typing import Any, AsyncGenerator, Final, List, Mapping, Optional

from viam.proto.service.chatmodel import (
    AudioOutputParams,
    ChatResponse,
    ContentPart,
    CountTokensResponse,
    EmbedResponse,
    Message,
    ModelInfo,
    ReasoningParams,
    ResponseFormat,
    Role,
    SamplingParams,
    Tool,
    ToolChoice,
)
from viam.resource.types import API, RESOURCE_NAMESPACE_RDK, RESOURCE_TYPE_SERVICE

from ..service_base import ServiceBase


class ChatModel(ServiceBase):
    """ChatModel is a Viam service for interacting with chat and embedding models.

    The ChatModel service provides functionality to converse with a model, count the tokens a
    conversation would use, embed text, and manage adapters layered on top of a base model.

    For more information, see `ChatModel service <https://docs.viam.com/reference/apis/services/chat-model/>`_.
    """

    API: Final = API(  # pyright: ignore [reportIncompatibleVariableOverride]
        RESOURCE_NAMESPACE_RDK, RESOURCE_TYPE_SERVICE, "chat_model"
    )

    @classmethod
    def create_text_message(cls, role: Role.ValueType, text: str) -> Message:
        """Create a message with a single text part.

        ::

            message = ChatModel.create_text_message(Role.ROLE_USER, "Hello!")

        Args:
            role (Role.ValueType): The role of the message's author.
            text (str): The text content of the message.

        Returns:
            Message: A message with the given role and a single text content part.
        """
        return Message(role=role, content=[ContentPart(text=text)])

    @abc.abstractmethod
    async def chat(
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
    ) -> AsyncGenerator[ChatResponse, None]:
        """Have the model reply to a conversation, streaming the reply as it is generated.

        ::

            chatmodel = ChatModelClient.from_robot(robot=machine, name="builtin")

            async for chunk in chatmodel.chat(messages=[Message(role=ROLE_USER, content=[ContentPart(text="Hello!")])]):
                print(chunk.content_delta, end="")

        Args:
            messages (List[Message]): The conversation so far, oldest first.

        Keyword Args:
            model (str): Model to use, as returned by ``list_models``. Empty means the service's default model.
            tools (Optional[List[Tool]]): Tools the model may call.
            tool_choice (Optional[ToolChoice]): Controls which tools the model may call.
            sampling (Optional[SamplingParams]): Token sampling parameters.
            response_format (Optional[ResponseFormat]): Constrains the shape of the model's reply.
            reasoning (Optional[ReasoningParams]): Parameters controlling a reasoning model.
            audio_output (Optional[AudioOutputParams]): Set to have the model reply with audio.

        Returns:
            AsyncGenerator[ChatResponse, None]: A stream of reply chunks.
        """
        ...

    @abc.abstractmethod
    async def list_models(
        self,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> List[ModelInfo]:
        """List the models this service can serve.

        ::

            chatmodel = ChatModelClient.from_robot(robot=machine, name="builtin")

            models = await chatmodel.list_models()

        Returns:
            List[ModelInfo]: The models the service can serve.
        """
        ...

    @abc.abstractmethod
    async def count_tokens(
        self,
        messages: List[Message],
        *,
        model: str = "",
        tools: Optional[List[Tool]] = None,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> CountTokensResponse:
        """Count the number of tokens a conversation would use.

        ::

            chatmodel = ChatModelClient.from_robot(robot=machine, name="builtin")

            response = await chatmodel.count_tokens(messages=[Message(role=ROLE_USER, content=[ContentPart(text="Hello!")])])

        Args:
            messages (List[Message]): The conversation to count tokens for.

        Keyword Args:
            model (str): Model whose tokenizer and chat template to use. Empty means the default model.
            tools (Optional[List[Tool]]): Tools are included because their definitions are part of the prompt.

        Returns:
            CountTokensResponse: The token count and the model's context length.
        """
        ...

    @abc.abstractmethod
    async def embed(
        self,
        inputs: List[str],
        *,
        model: str = "",
        dimensions: Optional[int] = None,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> EmbedResponse:
        """Embed text inputs into vectors.

        ::

            chatmodel = ChatModelClient.from_robot(robot=machine, name="builtin")

            response = await chatmodel.embed(inputs=["Hello, world!"])

        Args:
            inputs (List[str]): The text inputs to embed.

        Keyword Args:
            model (str): Embedding model to use. Empty means the service's default embedding model.
            dimensions (Optional[int]): Truncate output vectors to this many dimensions, for models that support it.

        Returns:
            EmbedResponse: One embedding per input, in the same order, plus token usage.
        """
        ...

    @abc.abstractmethod
    async def load_adapter(
        self,
        adapter_name: str,
        path: str,
        *,
        base_model: str = "",
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> None:
        """Load an adapter and serve it as a new model.

        ::

            chatmodel = ChatModelClient.from_robot(robot=machine, name="builtin")

            await chatmodel.load_adapter(adapter_name="my-adapter", path="/path/to/adapter")

        Args:
            adapter_name (str): Model id the adapter will be served as.
            path (str): Location of the adapter weights, as understood by the implementation
                (for example a local directory or a registry reference).

        Keyword Args:
            base_model (str): Base model to apply the adapter to. Empty means the default model.
        """
        ...

    @abc.abstractmethod
    async def unload_adapter(
        self,
        adapter_name: str,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> None:
        """Unload a previously loaded adapter.

        ::

            chatmodel = ChatModelClient.from_robot(robot=machine, name="builtin")

            await chatmodel.unload_adapter(adapter_name="my-adapter")

        Args:
            adapter_name (str): Model id the adapter was loaded as.
        """
        ...
