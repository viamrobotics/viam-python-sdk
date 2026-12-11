import pytest
from grpclib.testing import ChannelFor

from viam.components.encoder import EncoderClient
from viam.components.encoder.service import EncoderRPCService
from viam.components.generic.service import GenericRPCService
from viam.proto.common import (
    DoCommandRequest,
    DoCommandResponse,
    Get3DModelsRequest,
    Get3DModelsResponse,
    GetGeometriesRequest,
    GetGeometriesResponse,
    GetStatusRequest,
    GetStatusResponse,
)
from viam.proto.component.encoder import (
    EncoderServiceStub,
    GetPositionRequest,
    GetPositionResponse,
    GetPropertiesRequest,
    GetPropertiesResponse,
    PositionType,
    ResetPositionRequest,
)
from viam.resource.manager import ResourceManager
from viam.utils import dict_to_struct, struct_to_dict

from . import expected_grpc_timeout
from .mocks.components import GEOMETRIES, MODELS_3D, MockEncoder


@pytest.fixture(scope="function")
def encoder() -> MockEncoder:
    return MockEncoder(name="encoder")


@pytest.fixture(scope="function")
def service(encoder: MockEncoder) -> EncoderRPCService:
    manager = ResourceManager([encoder])
    return EncoderRPCService(manager)


@pytest.fixture(scope="function")
def generic_service(encoder: MockEncoder) -> GenericRPCService:
    manager = ResourceManager([encoder])
    return GenericRPCService(manager)


class TestEncoder:
    async def test_get_position(self, encoder: MockEncoder):
        pos, pos_type = await encoder.get_position(timeout=2.34)
        assert pos == 0
        assert pos_type == PositionType.POSITION_TYPE_TICKS_COUNT
        assert encoder.timeout == expected_grpc_timeout(2.34)

    async def test_reset_position(self, encoder: MockEncoder):
        await encoder.reset_position(timeout=5.67)
        assert encoder.position == 0
        assert encoder.timeout == expected_grpc_timeout(5.67)

    async def test_get_properties(self, encoder: MockEncoder):
        properties = await encoder.get_properties(timeout=6.78)
        assert properties.ticks_count_supported is True
        assert properties.angle_degrees_supported is False
        assert encoder.timeout == expected_grpc_timeout(6.78)

    async def test_do(self, encoder: MockEncoder):
        command = {"command": "args"}
        resp = await encoder.do_command(command)
        assert resp == {"command": command}

    async def test_get_status(self, encoder: MockEncoder):
        status = await encoder.get_status()
        assert status == {}

    async def test_get_geometries(self, encoder: MockEncoder):
        geometries = await encoder.get_geometries()
        assert geometries == GEOMETRIES

    async def test_get_3d_models(self, encoder: MockEncoder):
        models = await encoder.get_3d_models()
        assert models == MODELS_3D


class TestService:
    async def test_get_position(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderServiceStub(channel)
            request = GetPositionRequest(name=encoder.name)
            response: GetPositionResponse = await client.GetPosition(request, timeout=2.34)
            assert response.value == 0
            assert response.position_type == PositionType.POSITION_TYPE_TICKS_COUNT
            assert encoder.timeout == expected_grpc_timeout(2.34)

    async def test_reset_position(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderServiceStub(channel)
            request = ResetPositionRequest(name=encoder.name)
            await client.ResetPosition(request, timeout=5.67)
            assert encoder.position == 0
            assert encoder.timeout == expected_grpc_timeout(5.67)

    async def test_get_properties(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderServiceStub(channel)
            request = GetPropertiesRequest(name=encoder.name)
            response: GetPropertiesResponse = await client.GetProperties(request, timeout=6.78)
            assert response.ticks_count_supported is True
            assert response.angle_degrees_supported is False
            assert encoder.timeout == expected_grpc_timeout(6.78)

    async def test_do(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderServiceStub(channel)
            command = {"command": "args"}
            request = DoCommandRequest(name=encoder.name, command=dict_to_struct(command))
            response: DoCommandResponse = await client.DoCommand(request)
            result = struct_to_dict(response.result)
            assert result == {"command": command}

    async def test_get_status(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderServiceStub(channel)
            request = GetStatusRequest(name=encoder.name)
            response: GetStatusResponse = await client.GetStatus(request)
            assert struct_to_dict(response.result) == {}

    async def test_get_geometries(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderServiceStub(channel)
            request = GetGeometriesRequest(name=encoder.name)
            response: GetGeometriesResponse = await client.GetGeometries(request)
            assert [geometry for geometry in response.geometries] == GEOMETRIES

    async def test_get_3d_models(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderServiceStub(channel)
            request = Get3DModelsRequest(name=encoder.name)
            response: Get3DModelsResponse = await client.Get3DModels(request)
            assert dict(response.models) == MODELS_3D


class TestClient:
    async def test_get_position(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderClient(encoder.name, channel)
            position, pos_type = await client.get_position(timeout=2.34)
            assert position == 0
            assert pos_type == PositionType.POSITION_TYPE_TICKS_COUNT
            assert encoder.timeout == expected_grpc_timeout(2.34)

    async def test_reset_position(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderClient(encoder.name, channel)
            await client.reset_position(timeout=5.67)
            assert encoder.timeout == expected_grpc_timeout(5.67)
            assert encoder.position == 0

    async def test_get_properties(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderClient(encoder.name, channel)
            properties = await client.get_properties(timeout=6.78)
            assert properties.ticks_count_supported is True
            assert properties.angle_degrees_supported is False
            assert encoder.timeout == expected_grpc_timeout(6.78)

    async def test_do(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderClient(encoder.name, channel)
            command = {"command": "args"}
            resp = await client.do_command(command)
            assert resp == {"command": command}

    async def test_get_status(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderClient(encoder.name, channel)
            status = await client.get_status()
            assert status == {}

    async def test_get_geometries(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderClient(encoder.name, channel)
            geometries = await client.get_geometries()
            assert geometries == GEOMETRIES

    async def test_get_3d_models(self, encoder: MockEncoder, service: EncoderRPCService):
        async with ChannelFor([service]) as channel:
            client = EncoderClient(encoder.name, channel)
            models = await client.get_3d_models()
            assert models == MODELS_3D
