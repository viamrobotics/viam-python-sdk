import abc
import typing
import grpclib.const
import grpclib.client
import grpclib.exceptions
if typing.TYPE_CHECKING:
    import grpclib.server
from .... import common
import google.api.annotations_pb2
import google.protobuf.struct_pb2
from .... import service

class ChatModelServiceBase(abc.ABC):

    @abc.abstractmethod
    async def Chat(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.ChatRequest, service.chatmodel.v1.chatmodel_pb2.ChatResponse]') -> None:
        pass

    @abc.abstractmethod
    async def ListModels(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.ListModelsRequest, service.chatmodel.v1.chatmodel_pb2.ListModelsResponse]') -> None:
        pass

    @abc.abstractmethod
    async def CountTokens(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.CountTokensRequest, service.chatmodel.v1.chatmodel_pb2.CountTokensResponse]') -> None:
        pass

    @abc.abstractmethod
    async def Embed(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.EmbedRequest, service.chatmodel.v1.chatmodel_pb2.EmbedResponse]') -> None:
        pass

    @abc.abstractmethod
    async def LoadAdapter(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.LoadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.LoadAdapterResponse]') -> None:
        pass

    @abc.abstractmethod
    async def UnloadAdapter(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.UnloadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.UnloadAdapterResponse]') -> None:
        pass

    @abc.abstractmethod
    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        pass

    @abc.abstractmethod
    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        pass

    def __mapping__(self) -> typing.Dict[str, grpclib.const.Handler]:
        return {'/viam.service.chatmodel.v1.ChatModelService/Chat': grpclib.const.Handler(self.Chat, grpclib.const.Cardinality.UNARY_STREAM, service.chatmodel.v1.chatmodel_pb2.ChatRequest, service.chatmodel.v1.chatmodel_pb2.ChatResponse), '/viam.service.chatmodel.v1.ChatModelService/ListModels': grpclib.const.Handler(self.ListModels, grpclib.const.Cardinality.UNARY_UNARY, service.chatmodel.v1.chatmodel_pb2.ListModelsRequest, service.chatmodel.v1.chatmodel_pb2.ListModelsResponse), '/viam.service.chatmodel.v1.ChatModelService/CountTokens': grpclib.const.Handler(self.CountTokens, grpclib.const.Cardinality.UNARY_UNARY, service.chatmodel.v1.chatmodel_pb2.CountTokensRequest, service.chatmodel.v1.chatmodel_pb2.CountTokensResponse), '/viam.service.chatmodel.v1.ChatModelService/Embed': grpclib.const.Handler(self.Embed, grpclib.const.Cardinality.UNARY_UNARY, service.chatmodel.v1.chatmodel_pb2.EmbedRequest, service.chatmodel.v1.chatmodel_pb2.EmbedResponse), '/viam.service.chatmodel.v1.ChatModelService/LoadAdapter': grpclib.const.Handler(self.LoadAdapter, grpclib.const.Cardinality.UNARY_UNARY, service.chatmodel.v1.chatmodel_pb2.LoadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.LoadAdapterResponse), '/viam.service.chatmodel.v1.ChatModelService/UnloadAdapter': grpclib.const.Handler(self.UnloadAdapter, grpclib.const.Cardinality.UNARY_UNARY, service.chatmodel.v1.chatmodel_pb2.UnloadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.UnloadAdapterResponse), '/viam.service.chatmodel.v1.ChatModelService/DoCommand': grpclib.const.Handler(self.DoCommand, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse), '/viam.service.chatmodel.v1.ChatModelService/GetStatus': grpclib.const.Handler(self.GetStatus, grpclib.const.Cardinality.UNARY_UNARY, common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse)}

class UnimplementedChatModelServiceBase(ChatModelServiceBase):

    async def Chat(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.ChatRequest, service.chatmodel.v1.chatmodel_pb2.ChatResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def ListModels(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.ListModelsRequest, service.chatmodel.v1.chatmodel_pb2.ListModelsResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def CountTokens(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.CountTokensRequest, service.chatmodel.v1.chatmodel_pb2.CountTokensResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def Embed(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.EmbedRequest, service.chatmodel.v1.chatmodel_pb2.EmbedResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def LoadAdapter(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.LoadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.LoadAdapterResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def UnloadAdapter(self, stream: 'grpclib.server.Stream[service.chatmodel.v1.chatmodel_pb2.UnloadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.UnloadAdapterResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def DoCommand(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

    async def GetStatus(self, stream: 'grpclib.server.Stream[common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse]') -> None:
        raise grpclib.exceptions.GRPCError(grpclib.const.Status.UNIMPLEMENTED)

class ChatModelServiceStub:

    def __init__(self, channel: grpclib.client.Channel) -> None:
        self.Chat = grpclib.client.UnaryStreamMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/Chat', service.chatmodel.v1.chatmodel_pb2.ChatRequest, service.chatmodel.v1.chatmodel_pb2.ChatResponse)
        self.ListModels = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/ListModels', service.chatmodel.v1.chatmodel_pb2.ListModelsRequest, service.chatmodel.v1.chatmodel_pb2.ListModelsResponse)
        self.CountTokens = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/CountTokens', service.chatmodel.v1.chatmodel_pb2.CountTokensRequest, service.chatmodel.v1.chatmodel_pb2.CountTokensResponse)
        self.Embed = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/Embed', service.chatmodel.v1.chatmodel_pb2.EmbedRequest, service.chatmodel.v1.chatmodel_pb2.EmbedResponse)
        self.LoadAdapter = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/LoadAdapter', service.chatmodel.v1.chatmodel_pb2.LoadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.LoadAdapterResponse)
        self.UnloadAdapter = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/UnloadAdapter', service.chatmodel.v1.chatmodel_pb2.UnloadAdapterRequest, service.chatmodel.v1.chatmodel_pb2.UnloadAdapterResponse)
        self.DoCommand = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/DoCommand', common.v1.common_pb2.DoCommandRequest, common.v1.common_pb2.DoCommandResponse)
        self.GetStatus = grpclib.client.UnaryUnaryMethod(channel, '/viam.service.chatmodel.v1.ChatModelService/GetStatus', common.v1.common_pb2.GetStatusRequest, common.v1.common_pb2.GetStatusResponse)