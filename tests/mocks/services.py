from datetime import datetime
from typing import Any, AsyncGenerator, Dict, List, Mapping, Optional, Sequence, Union

import bson
import numpy as np
from grpclib.server import Stream
from numpy.typing import NDArray

from viam.app.data_client import DataClient
from viam.gen.app.v1.app_pb2 import FragmentHistoryEntry, GetFragmentHistoryRequest, GetFragmentHistoryResponse
from viam.media.video import ViamImage
from viam.proto.app import (
    AddFavoriteMachineRequest,
    AddFavoriteMachineResponse,
    AddRoleRequest,
    AddRoleResponse,
    APIKeyWithAuthorizations,
    Authorization,
    ChangeRoleRequest,
    ChangeRoleResponse,
    CheckPermissionsRequest,
    CheckPermissionsResponse,
    ConfigPropertyChangeResult,
    CreateFragmentRequest,
    CreateFragmentResponse,
    CreateKeyFromExistingKeyAuthorizationsRequest,
    CreateKeyFromExistingKeyAuthorizationsResponse,
    CreateKeyRequest,
    CreateKeyResponse,
    CreateLocationRequest,
    CreateLocationResponse,
    CreateLocationSecretRequest,
    CreateLocationSecretResponse,
    CreateModuleRequest,
    CreateModuleResponse,
    CreateOAuthAppUserRequest,
    CreateOAuthAppUserResponse,
    CreateOrganizationInviteRequest,
    CreateOrganizationInviteResponse,
    CreateOrganizationRequest,
    CreateOrganizationResponse,
    CreateRegistryItemRequest,
    CreateRegistryItemResponse,
    CreateRobotPartSecretRequest,
    CreateRobotPartSecretResponse,
    DeleteDevicePushTokenRequest,
    DeleteDevicePushTokenResponse,
    DeleteFirebaseConfigRequest,
    DeleteFirebaseConfigResponse,
    DeleteFragmentRequest,
    DeleteFragmentResponse,
    DeleteKeyRequest,
    DeleteKeyResponse,
    DeleteLocationRequest,
    DeleteLocationResponse,
    DeleteLocationSecretRequest,
    DeleteLocationSecretResponse,
    DeleteOrganizationInviteRequest,
    DeleteOrganizationInviteResponse,
    DeleteOrganizationMemberRequest,
    DeleteOrganizationMemberResponse,
    DeleteOrganizationRequest,
    DeleteOrganizationResponse,
    DeleteRegistryItemRequest,
    DeleteRegistryItemResponse,
    DeleteRobotPartRequest,
    DeleteRobotPartResponse,
    DeleteRobotPartSecretRequest,
    DeleteRobotPartSecretResponse,
    DeleteRobotRequest,
    DeleteRobotResponse,
    DeprecateRegistryItemRequest,
    DeprecateRegistryItemResponse,
    DeprecateRegistryItemVersionRequest,
    DeprecateRegistryItemVersionResponse,
    FavoriteMachine,
    Fragment,
    GetDevicePushTokensRequest,
    GetDevicePushTokensResponse,
    GetFirebaseConfigRequest,
    GetFirebaseConfigResponse,
    GetFragmentRequest,
    GetFragmentResponse,
    GetLocationMetadataRequest,
    GetLocationMetadataResponse,
    GetLocationRequest,
    GetLocationResponse,
    GetModuleRequest,
    GetModuleResponse,
    GetOrganizationMetadataRequest,
    GetOrganizationMetadataResponse,
    GetOrganizationNamespaceAvailabilityRequest,
    GetOrganizationNamespaceAvailabilityResponse,
    GetOrganizationRequest,
    GetOrganizationResponse,
    GetOrganizationsWithAccessToLocationRequest,
    GetOrganizationsWithAccessToLocationResponse,
    GetRegistryItemRequest,
    GetRegistryItemResponse,
    GetRobotAPIKeysRequest,
    GetRobotAPIKeysResponse,
    GetRobotMetadataRequest,
    GetRobotMetadataResponse,
    GetRobotPartHistoryRequest,
    GetRobotPartHistoryResponse,
    GetRobotPartLogsRequest,
    GetRobotPartLogsResponse,
    GetRobotPartMetadataRequest,
    GetRobotPartMetadataResponse,
    GetRobotPartRequest,
    GetRobotPartResponse,
    GetRobotPartsRequest,
    GetRobotPartsResponse,
    GetRobotRequest,
    GetRobotResponse,
    GetRoverRentalRobotsRequest,
    GetRoverRentalRobotsResponse,
    GetUserIDByEmailRequest,
    GetUserIDByEmailResponse,
    ListAuthorizationsRequest,
    ListAuthorizationsResponse,
    ListFavoriteMachinesRequest,
    ListFavoriteMachinesResponse,
    ListFragmentsRequest,
    ListFragmentsResponse,
    ListKeysRequest,
    ListKeysResponse,
    ListLocationsRequest,
    ListLocationsResponse,
    ListModulesRequest,
    ListModulesResponse,
    ListOrganizationMembersRequest,
    ListOrganizationMembersResponse,
    ListOrganizationsByUserRequest,
    ListOrganizationsByUserResponse,
    ListOrganizationsRequest,
    ListOrganizationsResponse,
    ListRegistryItemsRequest,
    ListRegistryItemsResponse,
    ListRobotsForLocationsRequest,
    ListRobotsForLocationsResponse,
    ListRobotsRequest,
    ListRobotsResponse,
    Location,
    LocationAuth,
    LocationAuthRequest,
    LocationAuthResponse,
    MarkPartAsMainRequest,
    MarkPartAsMainResponse,
    MarkPartForRestartRequest,
    MarkPartForRestartResponse,
    Module,
    NewRobotPartRequest,
    NewRobotPartResponse,
    NewRobotRequest,
    NewRobotResponse,
    Organization,
    OrganizationIdentity,
    OrganizationInvite,
    OrganizationMember,
    OrgDetails,
    RegistryItem,
    RemoveFavoriteMachineRequest,
    RemoveFavoriteMachineResponse,
    RemoveRoleRequest,
    RemoveRoleResponse,
    ResendOrganizationInviteRequest,
    ResendOrganizationInviteResponse,
    Robot,
    RobotPart,
    RobotPartHistoryEntry,
    RotateKeyRequest,
    RotateKeyResponse,
    RoverRentalRobot,
    SetConfigPropertyRequest,
    SetConfigPropertyResponse,
    SetFirebaseConfigRequest,
    SetFirebaseConfigResponse,
    ShareLocationRequest,
    ShareLocationResponse,
    TailRobotPartLogsRequest,
    TailRobotPartLogsResponse,
    UndeprecateRegistryItemRequest,
    UndeprecateRegistryItemResponse,
    UndeprecateRegistryItemVersionRequest,
    UndeprecateRegistryItemVersionResponse,
    UnimplementedAppServiceBase,
    UnshareLocationRequest,
    UnshareLocationResponse,
    UpdateFragmentRequest,
    UpdateFragmentResponse,
    UpdateLocationMetadataRequest,
    UpdateLocationMetadataResponse,
    UpdateLocationRequest,
    UpdateLocationResponse,
    UpdateModuleRequest,
    UpdateModuleResponse,
    UpdateOrganizationInviteAuthorizationsRequest,
    UpdateOrganizationInviteAuthorizationsResponse,
    UpdateOrganizationMetadataRequest,
    UpdateOrganizationMetadataResponse,
    UpdateOrganizationRequest,
    UpdateOrganizationResponse,
    UpdateRegistryItemRequest,
    UpdateRegistryItemResponse,
    UpdateRobotMetadataRequest,
    UpdateRobotMetadataResponse,
    UpdateRobotPartMetadataRequest,
    UpdateRobotPartMetadataResponse,
    UpdateRobotPartRequest,
    UpdateRobotPartResponse,
    UpdateRobotRequest,
    UpdateRobotResponse,
    UploadDevicePushTokenRequest,
    UploadDevicePushTokenResponse,
    UploadModuleFileRequest,
    UploadModuleFileResponse,
)
from viam.proto.app.assistant import (
    AssistantConversationStarted,
    AssistantTextDelta,
    AssistantTurnComplete,
    GetAssistantConversationRequest,
    GetAssistantConversationResponse,
    GetAssistantUsageRequest,
    GetAssistantUsageResponse,
    ListAssistantConversationsRequest,
    ListAssistantConversationsResponse,
    ListAssistantModelsRequest,
    ListAssistantModelsResponse,
    StopAssistantTurnRequest,
    StopAssistantTurnResponse,
    StreamAssistantTurnRequest,
    StreamAssistantTurnResponse,
    SubmitAssistantFeedbackRequest,
    SubmitAssistantFeedbackResponse,
)
from viam.proto.app.billing import (
    ChargeOrganizationRequest,
    ChargeOrganizationResponse,
    GetCurrentMonthUsageRequest,
    GetCurrentMonthUsageResponse,
    GetInvoicePdfRequest,
    GetInvoicePdfResponse,
    GetInvoicesSummaryRequest,
    GetInvoicesSummaryResponse,
    GetOrgBillingInformationRequest,
    GetOrgBillingInformationResponse,
    UnimplementedBillingServiceBase,
)
from viam.proto.app.data import (
    AddBinaryDataToDatasetByIDsRequest,
    AddBinaryDataToDatasetByIDsResponse,
    AddBoundingBoxToImageByIDRequest,
    AddBoundingBoxToImageByIDResponse,
    AddSequencesToDatasetRequest,
    AddSequencesToDatasetResponse,
    AddTagsToBinaryDataByFilterRequest,
    AddTagsToBinaryDataByFilterResponse,
    AddTagsToBinaryDataByIDsRequest,
    AddTagsToBinaryDataByIDsResponse,
    BinaryData,
    BinaryDataByFilterRequest,
    BinaryDataByFilterResponse,
    BinaryDataByIDsRequest,
    BinaryDataByIDsResponse,
    BoundingBoxLabelsByFilterRequest,
    BoundingBoxLabelsByFilterResponse,
    ConfigureDatabaseUserRequest,
    ConfigureDatabaseUserResponse,
    CreateBinaryDataSignedURLRequest,
    CreateBinaryDataSignedURLResponse,
    CreateIndexRequest,
    CreateIndexResponse,
    CreateSequenceRequest,
    CreateSequenceResponse,
    DeleteBinaryDataByFilterRequest,
    DeleteBinaryDataByFilterResponse,
    DeleteBinaryDataByIDsRequest,
    DeleteBinaryDataByIDsResponse,
    DeleteIndexRequest,
    DeleteIndexResponse,
    DeleteSequenceRequest,
    DeleteSequenceResponse,
    DeleteTabularDataRequest,
    DeleteTabularDataResponse,
    ExportTabularDataRequest,
    ExportTabularDataResponse,
    GetDatabaseConnectionRequest,
    GetDatabaseConnectionResponse,
    GetLatestTabularDataRequest,
    GetLatestTabularDataResponse,
    GetSequenceBinaryDataRequest,
    GetSequenceBinaryDataResponse,
    GetSequenceRequest,
    GetSequenceResponse,
    Index,
    ListIndexesRequest,
    ListIndexesResponse,
    ListSequencesRequest,
    ListSequencesResponse,
    RemoveBinaryDataFromDatasetByIDsRequest,
    RemoveBinaryDataFromDatasetByIDsResponse,
    RemoveBoundingBoxFromImageByIDRequest,
    RemoveBoundingBoxFromImageByIDResponse,
    RemoveSequencesFromDatasetRequest,
    RemoveSequencesFromDatasetResponse,
    RemoveTagsFromBinaryDataByFilterRequest,
    RemoveTagsFromBinaryDataByFilterResponse,
    RemoveTagsFromBinaryDataByIDsRequest,
    RemoveTagsFromBinaryDataByIDsResponse,
    SequencesByDatasetIDRequest,
    SequencesByDatasetIDResponse,
    TabularData,
    TabularDataByFilterRequest,
    TabularDataByFilterResponse,
    TabularDataByMQLRequest,
    TabularDataByMQLResponse,
    TabularDataBySQLRequest,
    TabularDataBySQLResponse,
    TagsByFilterRequest,
    TagsByFilterResponse,
    UnimplementedDataServiceBase,
    UpdateBoundingBoxRequest,
    UpdateBoundingBoxResponse,
    UpdateSequenceRequest,
    UpdateSequenceResponse,
)
from viam.proto.app.data import (
    Sequence as ProtoSequence,
)
from viam.proto.app.datapipelines import (
    CreateDataPipelineRequest,
    CreateDataPipelineResponse,
    DataPipeline,
    DataPipelineRun,
    DeleteDataPipelineRequest,
    DeleteDataPipelineResponse,
    DisableDataPipelineRequest,
    DisableDataPipelineResponse,
    EnableDataPipelineRequest,
    EnableDataPipelineResponse,
    GetDataPipelineRequest,
    GetDataPipelineResponse,
    ListDataPipelineRunsRequest,
    ListDataPipelineRunsResponse,
    ListDataPipelinesRequest,
    ListDataPipelinesResponse,
    RenameDataPipelineResponse,
    UnimplementedDataPipelinesServiceBase,
)
from viam.proto.app.dataset import (
    CreateDatasetRequest,
    CreateDatasetResponse,
    Dataset,
    DatasetServiceBase,
    DeleteDatasetRequest,
    DeleteDatasetResponse,
    GetSequenceDatasetExportRequest,
    GetSequenceDatasetExportResponse,
    ListDatasetsByIDsRequest,
    ListDatasetsByIDsResponse,
    ListDatasetsByOrganizationIDRequest,
    ListDatasetsByOrganizationIDResponse,
    MergeDatasetsRequest,
    MergeDatasetsResponse,
    RenameDatasetRequest,
    RenameDatasetResponse,
    StartSequenceDatasetExportRequest,
    StartSequenceDatasetExportResponse,
)
from viam.proto.app.datasync import (
    DataCaptureUploadRequest,
    DataCaptureUploadResponse,
    DataSyncServiceBase,
    FileUploadRequest,
    FileUploadResponse,
    StreamingDataCaptureUploadRequest,
    StreamingDataCaptureUploadResponse,
)
from viam.proto.app.mltraining import (
    CancelTrainingJobRequest,
    CancelTrainingJobResponse,
    Container,
    DeleteCompletedTrainingJobRequest,
    DeleteCompletedTrainingJobResponse,
    DeleteCustomTrainingContainerRequest,
    DeleteCustomTrainingContainerResponse,
    GetContainerRequest,
    GetContainerResponse,
    GetTrainingJobRequest,
    GetTrainingJobResponse,
    ListContainersRequest,
    ListContainersResponse,
    ListTrainingJobsRequest,
    ListTrainingJobsResponse,
    RegisterCustomTrainingContainerRequest,
    RegisterCustomTrainingContainerResponse,
    SubmitCustomTrainingJobRequest,
    SubmitCustomTrainingJobResponse,
    SubmitTrainingJobRequest,
    SubmitTrainingJobResponse,
    TrainingJobMetadata,
    UnimplementedMLTrainingServiceBase,
)
from viam.proto.app.packages import PackageType
from viam.proto.app.robot import ComponentConfig
from viam.proto.common import (
    DoCommandRequest,
    DoCommandResponse,
    LogEntry,
    PointCloudObject,
    Pose,
    PoseInFrame,
    Transform,
)
from viam.proto.provisioning import (
    GetNetworkListRequest,
    GetNetworkListResponse,
    GetSmartMachineStatusRequest,
    GetSmartMachineStatusResponse,
    NetworkInfo,
    SetNetworkCredentialsRequest,
    SetNetworkCredentialsResponse,
    SetSmartMachineCredentialsRequest,
    SetSmartMachineCredentialsResponse,
    UnimplementedProvisioningServiceBase,
)
from viam.proto.service.chatmodel import (
    AudioOutputParams,
    ChatResponse,
    CountTokensResponse,
    Embedding,
    EmbedResponse,
    FinishReason,
    Message,
    ModelInfo,
    ReasoningParams,
    ResponseFormat,
    SamplingParams,
    Tool,
    ToolChoice,
    Usage,
)
from viam.proto.service.mlmodel import (
    FlatTensor,
    FlatTensorDataDouble,
    FlatTensorDataFloat,
    FlatTensorDataInt8,
    FlatTensorDataInt16,
    FlatTensorDataInt32,
    FlatTensorDataInt64,
    FlatTensorDataUInt8,
    FlatTensorDataUInt16,
    FlatTensorDataUInt32,
    FlatTensorDataUInt64,
    FlatTensors,
)
from viam.proto.service.motion import (
    Constraints,
    GetPlanRequest,
    GetPlanResponse,
    GetPoseRequest,
    GetPoseResponse,
    ListPlanStatusesRequest,
    ListPlanStatusesResponse,
    MotionServiceBase,
    MoveOnGlobeRequest,
    MoveOnGlobeResponse,
    MoveOnMapRequest,
    MoveOnMapResponse,
    MoveRequest,
    MoveResponse,
    StopPlanRequest,
    StopPlanResponse,
)
from viam.proto.service.navigation import (
    GetCostmapResponse,
    MapType,
    Plan,
    Position,
    Properties,
    Route,
    Status,
    Waypoint,
    Zone,
)
from viam.proto.service.navigation import Location as NavLocation
from viam.proto.service.slam import MappingMode, SensorInfo, SensorType
from viam.proto.service.vision import Classification, Detection, Detection3D
from viam.services.chatmodel import ChatModel
from viam.services.discovery import Discovery
from viam.services.generic import Generic as GenericService
from viam.services.mlmodel import File, LabelType, Metadata, MLModel, TensorInfo
from viam.services.mlmodel.utils import flat_tensors_to_ndarrays, ndarrays_to_flat_tensors
from viam.services.navigation import Navigation
from viam.services.slam import SLAM
from viam.services.vision import CaptureAllResult, Vision
from viam.services.worldstatestore import StreamTransformChangesResponse, TransformChangeType, WorldStateStore
from viam.utils import ValueTypes, datetime_to_timestamp, dict_to_struct, struct_to_dict


class MockVision(Vision):
    def __init__(
        self,
        name,
        detectors: List[str],
        detections: List[Detection],
        classifiers: List[str],
        classifications: List[Classification],
        segmenters: List[str],
        point_clouds: List[PointCloudObject],
        image: ViamImage,
        properties: Vision.Properties,
        detections_3d: Optional[List[Detection3D]] = None,
    ):
        self.detectors = detectors
        self.detections = detections
        self.classifiers = classifiers
        self.classifications = classifications
        self.segmenters = segmenters
        self.point_clouds = point_clouds
        self.image = image
        self.properties = properties
        self.detections_3d = detections_3d or []
        self.extra: Optional[Mapping[str, Any]] = None
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def get_properties(
        self,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> Vision.Properties:
        self.extra = extra
        self.timeout = timeout
        return self.properties

    async def capture_all_from_camera(
        self,
        camera_name: str,
        return_image: bool = False,
        return_classifications: bool = False,
        return_detections: bool = False,
        return_object_point_clouds: bool = False,
        return_detections_3d: bool = False,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> CaptureAllResult:
        self.extra = extra
        self.timeout = timeout
        result = CaptureAllResult()
        if return_image:
            result.image = self.image
        if return_classifications:
            result.classifications = self.classifications
        if return_detections:
            result.detections = self.detections
        if return_object_point_clouds:
            result.objects = self.point_clouds
        if return_detections_3d:
            result.detections_3d = self.detections_3d
        return result

    async def get_detections_from_camera(
        self, camera_name: str, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> List[Detection]:
        self.extra = extra
        self.timeout = timeout
        return self.detections

    async def get_detections(
        self, image: ViamImage, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> List[Detection]:
        self.extra = extra
        self.timeout = timeout
        return self.detections

    async def get_classifications_from_camera(
        self, camera_name: str, count: int, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> List[Classification]:
        self.extra = extra
        self.timeout = timeout
        return self.classifications

    async def get_classifications(
        self, image: ViamImage, count: int, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> List[Classification]:
        self.extra = extra
        self.timeout = timeout
        return self.classifications

    async def get_detections_3d(
        self, camera_name: str, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> List[Detection3D]:
        self.extra = extra
        self.timeout = timeout
        return self.detections_3d

    async def get_object_point_clouds(
        self, camera_name: str, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> List[PointCloudObject]:
        self.extra = extra
        self.timeout = timeout
        return self.point_clouds

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        self.timeout = timeout
        return {"cmd": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockDiscovery(Discovery):
    def __init__(
        self,
        name: str,
    ):
        self.extra: Optional[Mapping[str, Any]] = None
        self.timeout: Optional[float] = None
        super().__init__(name)

    async def discover_resources(
        self,
        *,
        extra: Optional[Mapping[str, ValueTypes]] = None,
        timeout: Optional[float] = None,
    ) -> List[ComponentConfig]:
        self.extra = extra
        self.timeout = timeout
        result = ComponentConfig()
        return [result]

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        self.timeout = timeout
        return {"cmd": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockMLModel(MLModel):
    INT8_NDARRAY = np.array([[0, -1], [8, 8]], dtype=np.int8)
    INT16_NDARRAY = np.array([1, 0, 0, 69, -1, 16], dtype=np.int16)
    INT32_NDARRAY = np.array([0, -1, 32], dtype=np.int32)
    INT64_NDARRAY = np.array([(-2) ** 63, -1, 64], dtype=np.int64)
    UINT8_NDARRAY = np.array([0, 1, 8], dtype=np.uint8)
    UINT16_NDARRAY = np.array([[0, 1], [16, 16]], dtype=np.uint16)
    UINT32_NDARRAY = np.array([0, 1, 32], dtype=np.uint32)
    UINT64_NDARRAY = np.array([0, 1, 2**63], dtype=np.uint64)
    FLOAT_NDARRAY = np.array([[0, -88.8], [32, 32]], dtype=np.float32)
    DOUBLE_NDARRAY = np.array([0, -88.8, 88888888], dtype=np.float64)
    SQUARE_INT16_NDARRAY = np.array([[-257, 0, 256], [-257, 0, 256], [-257, 0, 256]], dtype=np.int16)

    EMPTY_NDARRAYS = {}
    EMPTY_TENSORS = FlatTensors(tensors=None)

    DOUBLE_NDARRAYS = {"0": DOUBLE_NDARRAY}
    DOUBLE_TENSORS = FlatTensors(tensors={"0": FlatTensor(shape=(3,), double_tensor=FlatTensorDataDouble(data=DOUBLE_NDARRAY))})

    DOUBLE_FLOAT_NDARRAYS = {"0": DOUBLE_NDARRAY, "1": FLOAT_NDARRAY}
    DOUBLE_FLOAT_TENSORS = FlatTensors(
        tensors={
            "0": FlatTensor(shape=(3,), double_tensor=FlatTensorDataDouble(data=DOUBLE_NDARRAY)),
            "1": FlatTensor(shape=(2, 2), float_tensor=FlatTensorDataFloat(data=FLOAT_NDARRAY.flatten())),
        }
    )

    INTS_NDARRAYS = {"0": INT8_NDARRAY, "1": INT16_NDARRAY, "2": INT32_NDARRAY, "3": INT64_NDARRAY}
    INTS_FLAT_TENSORS = FlatTensors(
        tensors={
            "0": FlatTensor(shape=(2, 2), int8_tensor=FlatTensorDataInt8(data=INT8_NDARRAY.tobytes())),
            "1": FlatTensor(shape=(6,), int16_tensor=FlatTensorDataInt16(data=INT16_NDARRAY.flatten().astype(np.uint32))),
            "2": FlatTensor(shape=(3,), int32_tensor=FlatTensorDataInt32(data=INT32_NDARRAY)),
            "3": FlatTensor(shape=(3,), int64_tensor=FlatTensorDataInt64(data=INT64_NDARRAY)),
        }
    )

    UINTS_NDARRAYS = {"0": UINT8_NDARRAY, "1": UINT16_NDARRAY, "2": UINT32_NDARRAY, "3": UINT64_NDARRAY}
    UINTS_FLAT_TENSORS = FlatTensors(
        tensors={
            "0": FlatTensor(shape=(3,), uint8_tensor=FlatTensorDataUInt8(data=UINT8_NDARRAY.tobytes())),
            "1": FlatTensor(shape=(2, 2), uint16_tensor=FlatTensorDataUInt16(data=UINT16_NDARRAY.flatten().astype(np.uint32))),
            "2": FlatTensor(shape=(3,), uint32_tensor=FlatTensorDataUInt32(data=UINT32_NDARRAY)),
            "3": FlatTensor(shape=(3,), uint64_tensor=FlatTensorDataUInt64(data=UINT64_NDARRAY)),
        }
    )

    SQUARE_INT_UINT_NDARRAYS = {"0": SQUARE_INT16_NDARRAY, "1": UINT64_NDARRAY}
    SQUARE_INT_UINT_TENSORS = {
        "0": FlatTensor(shape=(3, 3), int16_tensor=FlatTensorDataInt16(data=SQUARE_INT16_NDARRAY.flatten().astype(np.uint32))),
        "1": FlatTensor(shape=(3,), int64_tensor=FlatTensorDataInt64(data=INT64_NDARRAY)),
    }

    META_INPUTS = [TensorInfo(name="image", description="i0", data_type="uint8", shape=[300, 200])]
    META_OUTPUTS = [
        TensorInfo(name="n_detections", description="o0", data_type="int32", shape=[1]),
        TensorInfo(name="confidence_scores", description="o1", data_type="float32", shape=[3, 1]),
        TensorInfo(
            name="labels",
            description="o2",
            data_type="int32",
            shape=[3, 1],
            associated_files=[
                File(
                    name="category_labels.txt",
                    description="these labels represent types of plants",
                    label_type=LabelType.LABEL_TYPE_TENSOR_VALUE,
                )
            ],
        ),
        TensorInfo(name="locations", description="o3", data_type="float32", shape=[4, 3, 1]),
    ]
    META = Metadata(name="fake_detector", type="object_detector", description="desc", input_info=META_INPUTS, output_info=META_OUTPUTS)

    def __init__(self, name: str):
        self.timeout: Optional[float] = None

        super().__init__(name)

    async def infer(
        self,
        input_tensors: Dict[str, NDArray],
        *,
        extra: Optional[Mapping[str, ValueTypes]] = None,
        timeout: Optional[float] = None,
    ) -> Dict[str, NDArray]:
        self.timeout = timeout
        request_data = ndarrays_to_flat_tensors(input_tensors)
        response_data = flat_tensors_to_ndarrays(request_data)
        return response_data

    async def metadata(self, *, extra: Optional[Mapping[str, ValueTypes]] = None, timeout: Optional[float] = None) -> Metadata:
        self.timeout = timeout
        return self.META


class MockMotion(MotionServiceBase):
    def __init__(
        self,
        move_responses: Dict[str, bool],
        get_pose_responses: Dict[str, PoseInFrame],
        get_plan_response: GetPlanResponse,
        list_plan_statuses_response: ListPlanStatusesResponse,
    ):
        self.move_responses = move_responses
        self.get_pose_responses = get_pose_responses
        self.get_plan_response = get_plan_response
        self.list_plan_statuses_response = list_plan_statuses_response
        self.constraints: Optional[Constraints] = None
        self.extra: Optional[Mapping[str, Any]] = None
        self.timeout: Optional[float] = None

    async def Move(self, stream: Stream[MoveRequest, MoveResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        name: str = request.component_name
        self.constraints = request.constraints
        self.extra = struct_to_dict(request.extra)
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        success = self.move_responses[name]
        response = MoveResponse(success=success)
        await stream.send_message(response)

    async def MoveOnMap(self, stream: Stream[MoveOnMapRequest, MoveOnMapResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.component_name = request.component_name
        self.destination = request.destination
        self.slam_service = request.slam_service_name
        self.configuration = request.motion_configuration
        self.obstacles = request.obstacles
        self.extra = struct_to_dict(request.extra)
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        self.execution_id = "some execution id"
        await stream.send_message(MoveOnMapResponse(execution_id=self.execution_id))

    async def MoveOnGlobe(self, stream: Stream[MoveOnGlobeRequest, MoveOnGlobeResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.component_name = request.component_name
        self.destination = request.destination
        self.movement_sensor = request.movement_sensor_name
        self.obstacles = request.obstacles
        self.heading = request.heading
        self.configuration = request.motion_configuration
        self.bounding_regions = request.bounding_regions
        self.extra = struct_to_dict(request.extra)
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        self.execution_id = "some execution id"
        await stream.send_message(MoveOnGlobeResponse(execution_id=self.execution_id))

    async def GetPose(self, stream: Stream[GetPoseRequest, GetPoseResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        name: str = request.component_name
        self.extra = struct_to_dict(request.extra)
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        pose = self.get_pose_responses[name]
        response = GetPoseResponse(pose=pose)
        await stream.send_message(response)

    async def StopPlan(self, stream: Stream[StopPlanRequest, StopPlanResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.component_name = request.component_name
        self.extra = struct_to_dict(request.extra)
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        await stream.send_message(StopPlanResponse())

    async def ListPlanStatuses(self, stream: Stream[ListPlanStatusesRequest, ListPlanStatusesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.only_active_plans = request.only_active_plans
        self.extra = struct_to_dict(request.extra)
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        response = self.list_plan_statuses_response
        await stream.send_message(response)

    async def GetPlan(self, stream: Stream[GetPlanRequest, GetPlanResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.component_name = request.component_name
        self.last_plan_only = request.last_plan_only
        self.execution_id = request.execution_id
        self.extra = struct_to_dict(request.extra)
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        await stream.send_message(self.get_plan_response)

    async def DoCommand(self, stream: Stream[DoCommandRequest, DoCommandResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.timeout = stream.deadline.time_remaining() if stream.deadline else None
        await stream.send_message(DoCommandResponse(result=request.command))


class MockSLAM(SLAM):
    INTERNAL_STATE_CHUNKS = [bytes(5), bytes(2)]
    POINT_CLOUD_PCD_CHUNKS = [bytes(3), bytes(2)]
    POINT_CLOUD_PCD_CHUNKS_EDITED = [bytes(7), bytes(4)]
    POSITION = Pose(x=1, y=2, z=3, o_x=2, o_y=3, o_z=4, theta=20)
    CLOUD_SLAM = False
    MAPPING_MODE = MappingMode.MAPPING_MODE_UNSPECIFIED
    INTERNAL_STATE_FILE_TYPE = ".pbstream"
    SENSOR_INFO = [
        SensorInfo(name="my-camera", type=SensorType.SENSOR_TYPE_CAMERA),
        SensorInfo(name="my-movement-sensor", type=SensorType.SENSOR_TYPE_MOVEMENT_SENSOR),
    ]

    def __init__(self, name: str):
        self.name = name
        self.timeout: Optional[float] = None
        self.properties = SLAM.Properties(
            cloud_slam=self.CLOUD_SLAM,
            mapping_mode=self.MAPPING_MODE,
            internal_state_file_type=self.INTERNAL_STATE_FILE_TYPE,
            sensor_info=self.SENSOR_INFO,
        )
        super().__init__(name)

    async def get_internal_state(self, *, timeout: Optional[float] = None) -> List[bytes]:
        self.timeout = timeout
        return self.INTERNAL_STATE_CHUNKS

    async def get_point_cloud_map(self, return_edited_map: bool = False, *, timeout: Optional[float] = None) -> List[bytes]:
        self.timeout = timeout
        if return_edited_map:
            return self.POINT_CLOUD_PCD_CHUNKS_EDITED
        return self.POINT_CLOUD_PCD_CHUNKS

    async def get_position(self, *, timeout: Optional[float] = None) -> Pose:
        self.timeout = timeout
        return self.POSITION

    async def get_properties(self, *, timeout: Optional[float] = None) -> SLAM.Properties:
        self.timeout = timeout
        return self.properties

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockNavigation(Navigation):
    LOCATION = NavLocation(name="home", position=Position(pose=Pose(x=1.0, y=2.0, z=3.0)))
    ROUTE = Route(name="route1", waypoints=[Waypoint(location="home")])
    ZONE = Zone(name="zone1", type="keepout", geometry=dict_to_struct({"type": "circle", "radius_m": 1.0}))
    POSITION = Position(pose=Pose(x=1.0, y=2.0, z=3.0))
    STATUS = Status(position=POSITION, localized=True)
    PROPERTIES = Properties(map_type=MapType.MAP_TYPE_LOCAL, footprint_length_m=1.0, footprint_width_m=1.0)
    PLAN = Plan(path=[POSITION], length_m=5.0)
    COSTMAP = GetCostmapResponse(
        available=True, layer="local", width=2, height=2, resolution=0.1, encoding="uint8_row_major", data=b"\x00\x00\x00\x00"
    )

    def __init__(self, name: str):
        self.name = name
        self.timeout: Optional[float] = None
        self.extra: Optional[Dict[str, Any]] = None
        self.calls: Dict[str, Any] = {}
        super().__init__(name)

    async def add_location(
        self,
        location_name: str,
        position: Optional[Position] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> NavLocation:
        self.timeout = timeout
        self.extra = extra
        self.calls["add_location"] = (location_name, position)
        return self.LOCATION

    async def get_location(
        self, location_name: str, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> NavLocation:
        self.timeout = timeout
        self.extra = extra
        self.calls["get_location"] = (location_name,)
        return self.LOCATION

    async def list_locations(
        self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> List[NavLocation]:
        self.timeout = timeout
        self.extra = extra
        return [self.LOCATION]

    async def update_location(
        self,
        location_name: str,
        position: Optional[Position] = None,
        new_name: Optional[str] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> NavLocation:
        self.timeout = timeout
        self.extra = extra
        self.calls["update_location"] = (location_name, position, new_name)
        return self.LOCATION

    async def delete_location(
        self, location_name: str, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> None:
        self.timeout = timeout
        self.extra = extra
        self.calls["delete_location"] = (location_name,)

    async def add_route(
        self,
        route_name: str,
        waypoints: Optional[List[Waypoint]] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Route:
        self.timeout = timeout
        self.extra = extra
        self.calls["add_route"] = (route_name, waypoints)
        return self.ROUTE

    async def get_route(
        self, route_name: str, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Route:
        self.timeout = timeout
        self.extra = extra
        self.calls["get_route"] = (route_name,)
        return self.ROUTE

    async def list_routes(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> List[Route]:
        self.timeout = timeout
        self.extra = extra
        return [self.ROUTE]

    async def update_route(
        self,
        route_name: str,
        new_name: Optional[str] = None,
        waypoints: Optional[List[Waypoint]] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Route:
        self.timeout = timeout
        self.extra = extra
        self.calls["update_route"] = (route_name, new_name, waypoints)
        return self.ROUTE

    async def delete_route(
        self, route_name: str, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> None:
        self.timeout = timeout
        self.extra = extra
        self.calls["delete_route"] = (route_name,)

    async def add_zone(
        self,
        zone_name: str,
        type: str,
        geometry: Dict[str, Any],
        max_speed: Optional[float] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Zone:
        self.timeout = timeout
        self.extra = extra
        self.calls["add_zone"] = (zone_name, type, geometry, max_speed)
        return self.ZONE

    async def get_zone(self, zone_name: str, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Zone:
        self.timeout = timeout
        self.extra = extra
        self.calls["get_zone"] = (zone_name,)
        return self.ZONE

    async def list_zones(
        self, type: Optional[str] = None, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> List[Zone]:
        self.timeout = timeout
        self.extra = extra
        self.calls["list_zones"] = (type,)
        return [self.ZONE]

    async def update_zone(
        self,
        zone_name: str,
        type: Optional[str] = None,
        geometry: Optional[Dict[str, Any]] = None,
        max_speed: Optional[float] = None,
        new_name: Optional[str] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Zone:
        self.timeout = timeout
        self.extra = extra
        self.calls["update_zone"] = (zone_name, type, geometry, max_speed, new_name)
        return self.ZONE

    async def delete_zone(
        self, zone_name: str, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> None:
        self.timeout = timeout
        self.extra = extra
        self.calls["delete_zone"] = (zone_name,)

    async def navigate_to_location(
        self, location_name: str, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Status:
        self.timeout = timeout
        self.extra = extra
        self.calls["navigate_to_location"] = (location_name,)
        return self.STATUS

    async def navigate_to_point(
        self, destination: Position, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Status:
        self.timeout = timeout
        self.extra = extra
        self.calls["navigate_to_point"] = (destination,)
        return self.STATUS

    async def navigate_route(
        self,
        route_name: Optional[str] = None,
        waypoints: Optional[List[Waypoint]] = None,
        start_index: int = 0,
        start_nearest: bool = False,
        loop: bool = False,
        wait: bool = False,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Status:
        self.timeout = timeout
        self.extra = extra
        self.calls["navigate_route"] = (route_name, waypoints, start_index, start_nearest, loop, wait)
        return self.STATUS

    async def plan_to_point(
        self,
        destination: Position,
        start: Optional[Position] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Plan:
        self.timeout = timeout
        self.extra = extra
        self.calls["plan_to_point"] = (destination, start)
        return self.PLAN

    async def plan_to_location(
        self,
        location_name: str,
        start: Optional[Position] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Plan:
        self.timeout = timeout
        self.extra = extra
        self.calls["plan_to_location"] = (location_name, start)
        return self.PLAN

    async def execute_plan(
        self, plan: Plan, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Status:
        self.timeout = timeout
        self.extra = extra
        self.calls["execute_plan"] = (plan,)
        return self.STATUS

    async def go_to_location(
        self,
        location_name: str,
        wait: Optional[bool] = None,
        linear_m_per_sec: Optional[float] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Status:
        self.timeout = timeout
        self.extra = extra
        self.calls["go_to_location"] = (location_name, wait, linear_m_per_sec)
        return self.STATUS

    async def go_to_point(
        self,
        destination: Position,
        wait: Optional[bool] = None,
        linear_m_per_sec: Optional[float] = None,
        *,
        extra: Optional[Dict[str, Any]] = None,
        timeout: Optional[float] = None,
        **kwargs,
    ) -> Status:
        self.timeout = timeout
        self.extra = extra
        self.calls["go_to_point"] = (destination, wait, linear_m_per_sec)
        return self.STATUS

    async def suspend(
        self, reason: str = "", *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> Status:
        self.timeout = timeout
        self.extra = extra
        self.calls["suspend"] = (reason,)
        return self.STATUS

    async def resume(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Status:
        self.timeout = timeout
        self.extra = extra
        return self.STATUS

    async def cancel(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Status:
        self.timeout = timeout
        self.extra = extra
        return self.STATUS

    async def get_position(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Position:
        self.timeout = timeout
        self.extra = extra
        return self.POSITION

    async def get_navigation_status(self, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs) -> Status:
        self.timeout = timeout
        self.extra = extra
        return self.STATUS

    async def get_properties(self, *, timeout: Optional[float] = None, **kwargs) -> Properties:
        self.timeout = timeout
        return self.PROPERTIES

    async def get_costmap(
        self, layer: str = "", stride: int = 0, *, extra: Optional[Dict[str, Any]] = None, timeout: Optional[float] = None, **kwargs
    ) -> GetCostmapResponse:
        self.timeout = timeout
        self.extra = extra
        self.calls["get_costmap"] = (layer, stride)
        return self.COSTMAP

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {"command": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockProvisioning(UnimplementedProvisioningServiceBase):
    def __init__(
        self,
        smart_machine_status: GetSmartMachineStatusResponse,
        network_info: List[NetworkInfo],
    ):
        self.smart_machine_status = smart_machine_status
        self.network_info = network_info

    async def GetNetworkList(self, stream: Stream[GetNetworkListRequest, GetNetworkListResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetNetworkListResponse(networks=self.network_info))

    async def GetSmartMachineStatus(self, stream: Stream[GetSmartMachineStatusRequest, GetSmartMachineStatusResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(self.smart_machine_status)

    async def SetNetworkCredentials(self, stream: Stream[SetNetworkCredentialsRequest, SetNetworkCredentialsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.network_type = request.type
        self.ssid = request.ssid
        self.psk = request.psk
        await stream.send_message(SetNetworkCredentialsResponse())

    async def SetSmartMachineCredentials(
        self,
        stream: Stream[SetSmartMachineCredentialsRequest, SetSmartMachineCredentialsResponse],
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.cloud_config = request.cloud
        await stream.send_message(SetSmartMachineCredentialsResponse())


class MockData(UnimplementedDataServiceBase):
    def __init__(
        self,
        tabular_response: List[DataClient.TabularData],
        tabular_export_response: List[ExportTabularDataResponse],
        tabular_query_response: List[Dict[str, Union[ValueTypes, datetime]]],
        binary_response: List[BinaryData],
        delete_remove_response: int,
        tags_response: List[str],
        bbox_labels_response: List[str],
        hostname_response: str,
        additional_params: Mapping[str, ValueTypes],
        list_indexes_response: List[Index],
    ):
        self.tabular_response = tabular_response
        self.tabular_export_response = tabular_export_response
        self.tabular_query_response = tabular_query_response
        self.binary_response = binary_response
        self.delete_remove_response = delete_remove_response
        self.tags_response = tags_response
        self.bbox_labels_response = bbox_labels_response
        self.hostname_response = hostname_response
        self.was_tabular_data_requested = False
        self.was_binary_data_requested = False
        self.additional_params = additional_params
        self.list_indexes_response = list_indexes_response

    async def TabularDataByFilter(self, stream: Stream[TabularDataByFilterRequest, TabularDataByFilterResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        if self.was_tabular_data_requested:
            await stream.send_message(TabularDataByFilterResponse(data=None))
            return
        self.filter = request.data_request.filter
        self.order = request.data_request.sort_order
        self.limit = request.data_request.limit
        self.count_only = request.count_only
        self.last = request.data_request.last
        tabular_response_structs = []
        tabular_metadata = [data.metadata for data in self.tabular_response]
        for idx, tabular_data in enumerate(self.tabular_response):
            tabular_response_structs.append(
                TabularData(
                    data=dict_to_struct(tabular_data.data),
                    metadata_index=idx,
                    time_requested=datetime_to_timestamp(tabular_data.time_requested),
                    time_received=datetime_to_timestamp(tabular_data.time_received),
                )
            )
        await stream.send_message(
            TabularDataByFilterResponse(
                data=tabular_response_structs,
                metadata=tabular_metadata,
                count=len(tabular_response_structs),
                last="LAST_TABULAR_DATA_PAGE_ID",
            )
        )
        self.was_tabular_data_requested = True

    async def BinaryDataByFilter(self, stream: Stream[BinaryDataByFilterRequest, BinaryDataByFilterResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        if self.was_binary_data_requested:
            await stream.send_message(BinaryDataByFilterResponse())
            return
        self.filter = request.data_request.filter
        self.order = request.data_request.sort_order
        self.limit = request.data_request.limit
        self.include_binary = request.include_binary
        self.count_only = request.count_only
        self.include_internal_data = request.include_internal_data
        self.last = request.data_request.last
        await stream.send_message(
            BinaryDataByFilterResponse(
                data=self.binary_response,
                count=len(self.binary_response),
                last="LAST_BINARY_DATA_PAGE_ID",
            )
        )
        self.was_binary_data_requested = True

    async def BinaryDataByIDs(self, stream: Stream[BinaryDataByIDsRequest, BinaryDataByIDsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.binary_ids = request.binary_ids
        self.binary_data_ids = request.binary_data_ids
        self.include_binary = request.include_binary
        await stream.send_message(BinaryDataByIDsResponse(data=self.binary_response))

    async def DeleteTabularData(self, stream: Stream[DeleteTabularDataRequest, DeleteTabularDataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.organization_id = request.organization_id
        self.delete_older_than_days = request.delete_older_than_days
        self.delete_tabular_filter = request.filter if request.HasField("filter") else None
        await stream.send_message(DeleteTabularDataResponse(deleted_count=self.delete_remove_response))

    async def DeleteBinaryDataByFilter(self, stream: Stream[DeleteBinaryDataByFilterRequest, DeleteBinaryDataByFilterResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.filter = request.filter
        await stream.send_message(DeleteBinaryDataByFilterResponse(deleted_count=self.delete_remove_response))

    async def DeleteBinaryDataByIDs(self, stream: Stream[DeleteBinaryDataByIDsRequest, DeleteBinaryDataByIDsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.binary_ids = request.binary_ids
        self.binary_data_ids = request.binary_data_ids
        await stream.send_message(DeleteBinaryDataByIDsResponse(deleted_count=self.delete_remove_response))

    async def AddTagsToBinaryDataByIDs(self, stream: Stream[AddTagsToBinaryDataByIDsRequest, AddTagsToBinaryDataByIDsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.binary_ids = request.binary_ids
        self.binary_data_ids = request.binary_data_ids
        self.tags = request.tags
        await stream.send_message(AddTagsToBinaryDataByIDsResponse())

    async def AddTagsToBinaryDataByFilter(
        self, stream: Stream[AddTagsToBinaryDataByFilterRequest, AddTagsToBinaryDataByFilterResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.filter = request.filter
        self.tags = request.tags
        await stream.send_message(AddTagsToBinaryDataByFilterResponse())

    async def RemoveTagsFromBinaryDataByIDs(
        self, stream: Stream[RemoveTagsFromBinaryDataByIDsRequest, RemoveTagsFromBinaryDataByIDsResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.binary_ids = request.binary_ids
        self.binary_data_ids = request.binary_data_ids
        self.tags = request.tags
        await stream.send_message(RemoveTagsFromBinaryDataByIDsResponse(deleted_count=self.delete_remove_response))

    async def RemoveTagsFromBinaryDataByFilter(
        self, stream: Stream[RemoveTagsFromBinaryDataByFilterRequest, RemoveTagsFromBinaryDataByFilterResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.filter = request.filter
        self.tags = request.tags
        await stream.send_message(RemoveTagsFromBinaryDataByFilterResponse(deleted_count=len(request.tags)))

    async def TagsByFilter(self, stream: Stream[TagsByFilterRequest, TagsByFilterResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.filter = request.filter
        await stream.send_message(TagsByFilterResponse(tags=self.tags_response))

    async def AddBoundingBoxToImageByID(self, stream: Stream[AddBoundingBoxToImageByIDRequest, AddBoundingBoxToImageByIDResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(AddBoundingBoxToImageByIDResponse(bbox_id=self.bbox_labels_response[0]))

    async def UpdateBoundingBox(self, stream: Stream[UpdateBoundingBoxRequest, UpdateBoundingBoxResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.updated_label = request.bbox_id
        await stream.send_message(UpdateBoundingBoxResponse())

    async def RemoveBoundingBoxFromImageByID(
        self, stream: Stream[RemoveBoundingBoxFromImageByIDRequest, RemoveBoundingBoxFromImageByIDResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.removed_label = request.bbox_id
        self.removed_id = request.binary_id
        self.removed_binary_data_id = request.binary_data_id
        await stream.send_message(RemoveBoundingBoxFromImageByIDResponse())

    async def BoundingBoxLabelsByFilter(self, stream: Stream[BoundingBoxLabelsByFilterRequest, BoundingBoxLabelsByFilterResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.filter = request.filter
        await stream.send_message(BoundingBoxLabelsByFilterResponse(labels=self.bbox_labels_response))

    async def GetDatabaseConnection(self, stream: Stream[GetDatabaseConnectionRequest, GetDatabaseConnectionResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.organization_id = request.organization_id
        await stream.send_message(GetDatabaseConnectionResponse(hostname=self.hostname_response))

    async def ConfigureDatabaseUser(self, stream: Stream[ConfigureDatabaseUserRequest, ConfigureDatabaseUserResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.organization_id = request.organization_id
        self.password = request.password
        await stream.send_message(ConfigureDatabaseUserResponse())

    async def AddBinaryDataToDatasetByIDs(
        self, stream: Stream[AddBinaryDataToDatasetByIDsRequest, AddBinaryDataToDatasetByIDsResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.added_data_ids = request.binary_ids
        self.added_binary_data_ids = request.binary_data_ids
        self.dataset_id = request.dataset_id
        await stream.send_message(AddBinaryDataToDatasetByIDsResponse())

    async def RemoveBinaryDataFromDatasetByIDs(
        self, stream: Stream[RemoveBinaryDataFromDatasetByIDsRequest, RemoveBinaryDataFromDatasetByIDsResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.removed_data_ids = request.binary_ids
        self.removed_binary_data_ids = request.binary_data_ids
        self.dataset_id = request.dataset_id
        await stream.send_message(RemoveBinaryDataFromDatasetByIDsResponse())

    async def TabularDataBySQL(self, stream: Stream[TabularDataBySQLRequest, TabularDataBySQLResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(TabularDataBySQLResponse(raw_data=[bson.encode(dict) for dict in self.tabular_query_response]))

    async def TabularDataByMQL(self, stream: Stream[TabularDataByMQLRequest, TabularDataByMQLResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.query_prefix_name = request.query_prefix_name if request.HasField("query_prefix_name") else None
        await stream.send_message(TabularDataByMQLResponse(raw_data=[bson.encode(dict) for dict in self.tabular_query_response]))

    async def GetLatestTabularData(self, stream: Stream[GetLatestTabularDataRequest, GetLatestTabularDataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.part_id = request.part_id
        self.resource_name = request.resource_name
        self.resource_subtype = request.resource_subtype
        self.method_name = request.method_name
        timestamp = datetime_to_timestamp(datetime(2024, 12, 25))
        data = dict_to_struct(self.tabular_response[0].data)
        await stream.send_message(GetLatestTabularDataResponse(time_captured=timestamp, time_synced=timestamp, payload=data))

    async def ExportTabularData(self, stream: Stream[ExportTabularDataRequest, ExportTabularDataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.part_id = request.part_id
        self.resource_name = request.resource_name
        self.resource_subtype = request.resource_subtype
        self.method_name = request.method_name
        self.interval = request.interval
        self.additional_params = request.additional_parameters
        for tabular_data in self.tabular_export_response:
            await stream.send_message(tabular_data)

    async def CreateIndex(self, stream: Stream[CreateIndexRequest, CreateIndexResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.create_index_request = request
        await stream.send_message(CreateIndexResponse())

    async def ListIndexes(self, stream: Stream[ListIndexesRequest, ListIndexesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.list_indexes_request = request
        await stream.send_message(ListIndexesResponse(indexes=self.list_indexes_response))

    async def DeleteIndex(self, stream: Stream[DeleteIndexRequest, DeleteIndexResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.delete_index_request = request
        await stream.send_message(DeleteIndexResponse())

    async def CreateBinaryDataSignedURL(self, stream: Stream[CreateBinaryDataSignedURLRequest, CreateBinaryDataSignedURLResponse]) -> None:
        from google.protobuf.timestamp_pb2 import Timestamp

        request = await stream.recv_message()
        assert request is not None
        self.binary_data_id = request.binary_data_id
        self.expiration_minutes = request.expiration_minutes if request.HasField("expiration_minutes") else None
        expires_at = Timestamp()
        expires_at.FromDatetime(datetime(2024, 12, 25, 12, 0, 0))
        await stream.send_message(CreateBinaryDataSignedURLResponse(signed_url="https://example.com/signed-url", expires_at=expires_at))

    async def AddSequencesToDataset(self, stream: Stream[AddSequencesToDatasetRequest, AddSequencesToDatasetResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.dataset_id = request.dataset_id
        self.sequence_ids = request.sequence_ids
        await stream.send_message(AddSequencesToDatasetResponse())

    async def RemoveSequencesFromDataset(
        self, stream: Stream[RemoveSequencesFromDatasetRequest, RemoveSequencesFromDatasetResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.dataset_id = request.dataset_id
        self.sequence_ids = request.sequence_ids
        await stream.send_message(RemoveSequencesFromDatasetResponse())

    async def SequencesByDatasetID(self, stream: Stream[SequencesByDatasetIDRequest, SequencesByDatasetIDResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.dataset_id = request.dataset_id
        self.page_token = request.page_token
        self.page_size = request.page_size
        self.count_only = request.count_only
        # Return empty list for testing - tests can override this behavior
        await stream.send_message(SequencesByDatasetIDResponse(sequences=[], next_page_token="", count=0))

    async def GetSequenceBinaryData(self, stream: Stream[GetSequenceBinaryDataRequest, GetSequenceBinaryDataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.sequence_id = request.sequence_id
        self.page_token = request.page_token
        self.page_size = request.page_size
        # Return empty list for testing - tests can override this behavior
        await stream.send_message(GetSequenceBinaryDataResponse(data=[], next_page_token=""))

    async def CreateSequence(self, stream: Stream[CreateSequenceRequest, CreateSequenceResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.part_id = request.part_id
        self.resources = list(request.resources)
        self.sequence_tags = list(request.sequence_tags)
        self.start_time = request.start_time.ToDatetime() if request.HasField("start_time") else None
        self.end_time = request.end_time.ToDatetime() if request.HasField("end_time") else None
        await stream.send_message(CreateSequenceResponse(id="new-sequence-id"))

    async def GetSequence(self, stream: Stream[GetSequenceRequest, GetSequenceResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.sequence_id = request.id
        await stream.send_message(GetSequenceResponse(sequence=ProtoSequence(id=request.id)))

    async def UpdateSequence(self, stream: Stream[UpdateSequenceRequest, UpdateSequenceResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.sequence_id = request.id
        self.resources = list(request.resources)
        self.sequence_tags = list(request.sequence_tags)
        self.start_time = request.start_time.ToDatetime() if request.HasField("start_time") else None
        self.end_time = request.end_time.ToDatetime() if request.HasField("end_time") else None
        self.field_mask_paths = list(request.field_mask.paths)
        await stream.send_message(UpdateSequenceResponse())

    async def DeleteSequence(self, stream: Stream[DeleteSequenceRequest, DeleteSequenceResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.sequence_id = request.id
        await stream.send_message(DeleteSequenceResponse())

    async def ListSequences(self, stream: Stream[ListSequencesRequest, ListSequencesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.organization_id = request.organization_id
        self.page_token = request.page_token
        self.page_size = request.page_size
        await stream.send_message(ListSequencesResponse(sequences=[], next_page_token=""))


class MockDataset(DatasetServiceBase):
    def __init__(self, create_response: str, datasets_response: Sequence[Dataset], merged_response: Optional[str] = None):
        self.create_response = create_response
        self.datasets_response = datasets_response
        self.merged_response = merged_response

    async def CreateDataset(self, stream: Stream[CreateDatasetRequest, CreateDatasetResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        self.org_id = request.organization_id
        self.type = request.type if request.HasField("type") else None
        await stream.send_message(CreateDatasetResponse(id=self.create_response))

    async def DeleteDataset(self, stream: Stream[DeleteDatasetRequest, DeleteDatasetResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.deleted_id = request.id
        await stream.send_message(DeleteDatasetResponse())

    async def ListDatasetsByIDs(self, stream: Stream[ListDatasetsByIDsRequest, ListDatasetsByIDsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.ids = request.ids
        await stream.send_message(ListDatasetsByIDsResponse(datasets=self.datasets_response))

    async def ListDatasetsByOrganizationID(
        self, stream: Stream[ListDatasetsByOrganizationIDRequest, ListDatasetsByOrganizationIDResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.organization_id
        self.dataset_type = request.type if request.HasField("type") else None
        await stream.send_message(ListDatasetsByOrganizationIDResponse(datasets=self.datasets_response))

    async def MergeDatasets(self, stream: Stream[MergeDatasetsRequest, MergeDatasetsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        self.org_id = request.organization_id
        self.dataset_ids = request.dataset_ids
        self.merged_response = "".join(self.dataset_ids)
        await stream.send_message(MergeDatasetsResponse(dataset_id=self.merged_response))

    async def RenameDataset(self, stream: Stream[RenameDatasetRequest, RenameDatasetResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.id
        self.name = request.name
        await stream.send_message((RenameDatasetResponse()))

    async def StartSequenceDatasetExport(
        self, stream: Stream[StartSequenceDatasetExportRequest, StartSequenceDatasetExportResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.dataset_id = request.dataset_id
        await stream.send_message(StartSequenceDatasetExportResponse(job_id="test-job-id"))

    async def GetSequenceDatasetExport(self, stream: Stream[GetSequenceDatasetExportRequest, GetSequenceDatasetExportResponse]) -> None:
        from google.protobuf.timestamp_pb2 import Timestamp

        from viam.proto.app.dataset import SequenceDatasetExportStatus

        request = await stream.recv_message()
        assert request is not None
        self.job_id = request.job_id
        created_at = Timestamp()
        created_at.FromDatetime(datetime(2024, 12, 25, 10, 0, 0))
        completed_at = Timestamp()
        completed_at.FromDatetime(datetime(2024, 12, 25, 11, 0, 0))
        expires_at = Timestamp()
        expires_at.FromDatetime(datetime(2024, 12, 25, 18, 0, 0))
        await stream.send_message(
            GetSequenceDatasetExportResponse(
                job_id="test-job-id",
                status=SequenceDatasetExportStatus.SEQUENCE_DATASET_EXPORT_STATUS_COMPLETED,
                download_url="https://example.com/export.parquet",
                expires_at=expires_at,
                error_message="",
                created_at=created_at,
                completed_at=completed_at,
            )
        )


class MockDataSync(DataSyncServiceBase):
    def __init__(self, file_upload_response: str):
        self.file_upload_response = file_upload_response

    async def DataCaptureUpload(self, stream: Stream[DataCaptureUploadRequest, DataCaptureUploadResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.metadata = request.metadata
        self.sensor_contents = request.sensor_contents
        await stream.send_message(DataCaptureUploadResponse(binary_data_id=self.file_upload_response, file_id=self.file_upload_response))

    async def FileUpload(self, stream: Stream[FileUploadRequest, FileUploadResponse]) -> None:
        request_metadata = await stream.recv_message()
        assert request_metadata is not None
        self.metadata = request_metadata.metadata
        request_file_contents = await stream.recv_message()
        assert request_file_contents is not None
        self.binary_data = request_file_contents.file_contents.data
        await stream.send_message(FileUploadResponse(binary_data_id=self.file_upload_response))

    async def StreamingDataCaptureUpload(
        self, stream: Stream[StreamingDataCaptureUploadRequest, StreamingDataCaptureUploadResponse]
    ) -> None:
        request_metadata = await stream.recv_message()
        assert request_metadata is not None
        self.metadata = request_metadata.metadata.upload_metadata
        request_data_contents = await stream.recv_message()
        assert request_data_contents is not None
        self.binary_data = request_data_contents.data
        await stream.send_message(StreamingDataCaptureUploadResponse(binary_data_id=self.file_upload_response))


class MockDataPipelines(UnimplementedDataPipelinesServiceBase):
    def __init__(self, create_response: str, list_response: Sequence[DataPipeline], runs_response: Sequence[DataPipelineRun]):
        self.create_response = create_response
        self.list_response = list_response
        self.runs_response = runs_response

    async def CreateDataPipeline(self, stream: Stream[CreateDataPipelineRequest, CreateDataPipelineResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        self.mql_binary = request.mql_binary
        self.schedule = request.schedule
        self.org_id = request.organization_id
        self.enable_backfill = request.enable_backfill
        self.data_source_type = request.data_source_type
        await stream.send_message(CreateDataPipelineResponse(id=self.create_response))

    async def GetDataPipeline(self, stream: Stream[GetDataPipelineRequest, GetDataPipelineResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.id
        await stream.send_message(GetDataPipelineResponse(data_pipeline=self.list_response[0]))

    async def ListDataPipelines(self, stream: Stream[ListDataPipelinesRequest, ListDataPipelinesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.organization_id
        await stream.send_message(ListDataPipelinesResponse(data_pipelines=self.list_response))

    async def DeleteDataPipeline(self, stream: Stream[DeleteDataPipelineRequest, DeleteDataPipelineResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.deleted_id = request.id
        await stream.send_message(DeleteDataPipelineResponse())

    async def EnableDataPipeline(self, stream: Stream[EnableDataPipelineRequest, EnableDataPipelineResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.enabled_id = request.id
        await stream.send_message(EnableDataPipelineResponse())

    async def DisableDataPipeline(self, stream: Stream[DisableDataPipelineRequest, DisableDataPipelineResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.disabled_id = request.id
        await stream.send_message(DisableDataPipelineResponse())

    async def ListDataPipelineRuns(self, stream: Stream[ListDataPipelineRunsRequest, ListDataPipelineRunsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.id
        await stream.send_message(ListDataPipelineRunsResponse(pipeline_id=self.id, runs=self.runs_response))

    async def RenameDataPipeline(self, stream) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.id
        self.name = request.name
        await stream.send_message(RenameDataPipelineResponse())


class MockMLTraining(UnimplementedMLTrainingServiceBase):
    def __init__(self, job_id: str, training_metadata: TrainingJobMetadata, container: Container = Container()):
        self.job_id = job_id
        self.training_metadata = training_metadata
        self.container = container

    async def SubmitTrainingJob(self, stream: Stream[SubmitTrainingJobRequest, SubmitTrainingJobResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.dataset_id = request.dataset_id
        self.org_id = request.organization_id
        self.model_name = request.model_name
        self.model_version = request.model_version
        self.model_type = request.model_type
        self.tags = request.tags
        await stream.send_message(SubmitTrainingJobResponse(id=self.job_id))

    async def SubmitCustomTrainingJob(self, stream: Stream[SubmitCustomTrainingJobRequest, SubmitCustomTrainingJobResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.dataset_id = request.dataset_id
        self.registry_item_id = request.registry_item_id
        self.org_id = request.organization_id
        self.model_name = request.model_name
        self.model_version = request.model_version
        self.container_id = request.container_id
        await stream.send_message(SubmitCustomTrainingJobResponse(id=self.job_id))

    async def GetTrainingJob(self, stream: Stream[GetTrainingJobRequest, GetTrainingJobResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.training_job_id = request.id
        await stream.send_message(GetTrainingJobResponse(metadata=self.training_metadata))

    async def ListTrainingJobs(self, stream: Stream[ListTrainingJobsRequest, ListTrainingJobsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.training_status = request.status
        self.org_id = request.organization_id
        await stream.send_message(ListTrainingJobsResponse(jobs=[self.training_metadata]))

    async def CancelTrainingJob(self, stream: Stream[CancelTrainingJobRequest, CancelTrainingJobResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.cancel_job_id = request.id
        await stream.send_message(CancelTrainingJobResponse())

    async def DeleteCompletedTrainingJob(
        self, stream: Stream[DeleteCompletedTrainingJobRequest, DeleteCompletedTrainingJobResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.delete_id = request.id
        await stream.send_message(DeleteCompletedTrainingJobResponse())

    async def ListContainers(self, stream: Stream[ListContainersRequest, ListContainersResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.organization_id
        await stream.send_message(ListContainersResponse(containers=[self.container]))

    async def GetContainer(self, stream: Stream[GetContainerRequest, GetContainerResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.container_id = request.id
        await stream.send_message(GetContainerResponse(container=self.container))

    async def RegisterCustomTrainingContainer(
        self, stream: Stream[RegisterCustomTrainingContainerRequest, RegisterCustomTrainingContainerResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.organization_id
        self.image_uri = request.image_uri
        self.description = request.description
        await stream.send_message(RegisterCustomTrainingContainerResponse(id=self.container.id))

    async def DeleteCustomTrainingContainer(
        self, stream: Stream[DeleteCustomTrainingContainerRequest, DeleteCustomTrainingContainerResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.container_id = request.id
        await stream.send_message(DeleteCustomTrainingContainerResponse())


class MockBilling(UnimplementedBillingServiceBase):
    def __init__(
        self,
        pdf: bytes,
        curr_month_usage: GetCurrentMonthUsageResponse,
        invoices_summary: GetInvoicesSummaryResponse,
        billing_info: GetOrgBillingInformationResponse,
        invoice_id_response: ChargeOrganizationResponse,
    ):
        self.pdf = pdf
        self.curr_month_usage = curr_month_usage
        self.invoices_summary = invoices_summary
        self.billing_info = billing_info
        self.invoice_id_response = invoice_id_response
        self.disable_confirmation_email: bool = False

    async def GetCurrentMonthUsage(self, stream: Stream[GetCurrentMonthUsageRequest, GetCurrentMonthUsageResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.org_id
        await stream.send_message(self.curr_month_usage)

    async def GetInvoicePdf(self, stream: Stream[GetInvoicePdfRequest, GetInvoicePdfResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.org_id
        self.invoice_id = request.id
        response = GetInvoicePdfResponse(chunk=self.pdf)
        await stream.send_message(response)

    async def GetInvoicesSummary(self, stream: Stream[GetInvoicesSummaryRequest, GetInvoicesSummaryResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.org_id
        await stream.send_message(self.invoices_summary)

    async def GetOrgBillingInformation(self, stream: Stream[GetOrgBillingInformationRequest, GetOrgBillingInformationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id = request.org_id
        await stream.send_message(self.billing_info)

    async def ChargeOrganization(self, stream: Stream[ChargeOrganizationRequest, ChargeOrganizationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.org_id_to_charge = request.org_id_to_charge
        self.subtotal = request.subtotal
        self.tax = request.tax
        self.description = request.description
        self.org_id_for_branding = request.org_id_for_branding
        self.disable_confirmation_email = request.disable_confirmation_email
        await stream.send_message(self.invoice_id_response)


class MockApp(UnimplementedAppServiceBase):
    def __init__(
        self,
        organizations: List[Organization],
        location: Location,
        robot: Robot,
        robot_part: RobotPart,
        log_entry: LogEntry,
        id: str,
        name: str,
        fragment: Fragment,
        available: bool,
        location_auth: LocationAuth,
        robot_part_history: List[RobotPartHistoryEntry],
        fragment_history: List[FragmentHistoryEntry],
        authorizations: List[Authorization],
        url: str,
        module: Module,
        members: List[OrganizationMember],
        invite: OrganizationInvite,
        rover_rental_robots: List[RoverRentalRobot],
        api_key: str,
        api_keys_with_authorizations: List[APIKeyWithAuthorizations],
        items: List[RegistryItem],
        package_type: PackageType.ValueType,
    ):
        self.organizations = organizations
        self.location = location
        self.robot = robot
        self.robot_part = robot_part
        self.log_entry = log_entry
        self.id = id
        self.name = name
        self.fragment = fragment
        self.available = available
        self.location_auth = location_auth
        self.robot_part_history = robot_part_history
        self.fragment_history = fragment_history
        self.authorizations = authorizations
        self.url = url
        self.module = module
        self.members = members
        self.invite = invite
        self.rover_rental_robots = rover_rental_robots
        self.api_key = api_key
        self.api_keys_with_authorizations = api_keys_with_authorizations
        self.items = items
        self.package_type = package_type
        self.send_email_invite = False
        self.organization_metadata = {}
        self.location_metadata = {}
        self.robot_metadata = {}
        self.robot_part_metadata = {}
        self.device_push_tokens = {}
        self.firebase_configs = {}
        self.assistant_conversations: Dict[str, GetAssistantConversationResponse] = {}
        self.assistant_conversations_response = ListAssistantConversationsResponse(conversations=[], next_page_token="")
        self.assistant_models_response = ListAssistantModelsResponse(models=[], default_model="")
        self.assistant_usage_response = GetAssistantUsageResponse(organization_month_cost_usd=0.0)
        self.assistant_feedback: List[SubmitAssistantFeedbackRequest] = []
        self.stopped_assistant_conversation_id = ""
        self.last_stream_assistant_turn_request: Optional[StreamAssistantTurnRequest] = None
        self.last_list_assistant_conversations_request: Optional[ListAssistantConversationsRequest] = None
        self.last_get_assistant_usage_request: Optional[GetAssistantUsageRequest] = None

    async def GetUserIDByEmail(self, stream: Stream[GetUserIDByEmailRequest, GetUserIDByEmailResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetUserIDByEmailResponse(user_id=self.id))

    async def CreateOrganization(self, stream: Stream[CreateOrganizationRequest, CreateOrganizationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(CreateOrganizationResponse(organization=self.organizations[0]))

    async def ListOrganizations(self, stream: Stream[ListOrganizationsRequest, ListOrganizationsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListOrganizationsResponse(organizations=self.organizations))

    async def ListOrganizationsByUser(self, stream: Stream[ListOrganizationsByUserRequest, ListOrganizationsByUserResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListOrganizationsByUserResponse(orgs=[OrgDetails(org_id=self.id, org_name=self.name)]))

    async def GetOrganization(self, stream: Stream[GetOrganizationRequest, GetOrganizationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetOrganizationResponse(organization=self.organizations[0]))

    async def GetOrganizationNamespaceAvailability(
        self, stream: Stream[GetOrganizationNamespaceAvailabilityRequest, GetOrganizationNamespaceAvailabilityResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.namespace = request.public_namespace
        await stream.send_message(GetOrganizationNamespaceAvailabilityResponse(available=self.available))

    async def UpdateOrganization(self, stream: Stream[UpdateOrganizationRequest, UpdateOrganizationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.update_region = request.region
        self.update_cid = request.cid
        self.update_name = request.name
        self.update_namespace = request.public_namespace
        await stream.send_message(UpdateOrganizationResponse(organization=self.organizations[0]))

    async def DeleteOrganization(self, stream: Stream[DeleteOrganizationRequest, DeleteOrganizationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.delete_org_called = True
        await stream.send_message(DeleteOrganizationResponse())

    async def ListOrganizationMembers(self, stream: Stream[ListOrganizationMembersRequest, ListOrganizationMembersResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListOrganizationMembersResponse(members=self.members, invites=[self.invite]))

    async def CreateOrganizationInvite(self, stream: Stream[CreateOrganizationInviteRequest, CreateOrganizationInviteResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.send_email_invite = request.send_email_invite
        await stream.send_message(CreateOrganizationInviteResponse(invite=self.invite))

    async def UpdateOrganizationInviteAuthorizations(
        self, stream: Stream[UpdateOrganizationInviteAuthorizationsRequest, UpdateOrganizationInviteAuthorizationsResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.email = request.email
        self.add_authorizations = request.add_authorizations
        self.remove_authorizations = request.remove_authorizations
        await stream.send_message(UpdateOrganizationInviteAuthorizationsResponse(invite=self.invite))

    async def DeleteOrganizationMember(self, stream: Stream[DeleteOrganizationMemberRequest, DeleteOrganizationMemberResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.deleted_member_id = request.user_id
        await stream.send_message(DeleteOrganizationMemberResponse())

    async def DeleteOrganizationInvite(self, stream: Stream[DeleteOrganizationInviteRequest, DeleteOrganizationInviteResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.deleted_invite_email = request.email
        await stream.send_message(DeleteOrganizationInviteResponse())

    async def ResendOrganizationInvite(self, stream: Stream[ResendOrganizationInviteRequest, ResendOrganizationInviteResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.resent_invite_email = request.email
        await stream.send_message(ResendOrganizationInviteResponse())

    async def CreateOAuthAppUser(self, stream: Stream[CreateOAuthAppUserRequest, CreateOAuthAppUserResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.oauth_app_org_id = request.org_id
        self.oauth_app_application_id = request.application_id
        self.oauth_app_email = request.email
        self.oauth_app_first_name = request.first_name
        self.oauth_app_last_name = request.last_name
        self.oauth_app_password = request.password
        await stream.send_message(
            CreateOAuthAppUserResponse(
                auth_token="test_auth_token",
                registration_id="test_registration_id",
                user_id="test_user_id",
                refresh_token="test_refresh_token",
            )
        )

    async def CreateLocation(self, stream: Stream[CreateLocationRequest, CreateLocationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        self.parent_location_id = request.parent_location_id
        await stream.send_message(CreateLocationResponse(location=self.location))

    async def GetLocation(self, stream: Stream[GetLocationRequest, GetLocationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_id = request.location_id
        await stream.send_message(GetLocationResponse(location=self.location))

    async def UpdateLocation(self, stream: Stream[UpdateLocationRequest, UpdateLocationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_id = request.location_id
        self.name = request.name
        self.parent_location_id = request.parent_location_id
        await stream.send_message(UpdateLocationResponse(location=self.location))

    async def DeleteLocation(self, stream: Stream[DeleteLocationRequest, DeleteLocationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_id = request.location_id
        await stream.send_message(DeleteLocationResponse())

    async def ListLocations(self, stream: Stream[ListLocationsRequest, ListLocationsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListLocationsResponse(locations=[self.location]))

    async def ShareLocation(self, stream: Stream[ShareLocationRequest, ShareLocationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.organization_id = request.organization_id
        self.location_id = request.location_id
        await stream.send_message(ShareLocationResponse())

    async def UnshareLocation(self, stream: Stream[UnshareLocationRequest, UnshareLocationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.organization_id = request.organization_id
        self.location_id = request.location_id
        await stream.send_message(UnshareLocationResponse())

    async def LocationAuth(self, stream: Stream[LocationAuthRequest, LocationAuthResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_id = request.location_id
        await stream.send_message(LocationAuthResponse(auth=self.location_auth))

    async def CreateLocationSecret(self, stream: Stream[CreateLocationSecretRequest, CreateLocationSecretResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_id = request.location_id
        await stream.send_message(CreateLocationSecretResponse(auth=self.location_auth))

    async def DeleteLocationSecret(self, stream: Stream[DeleteLocationSecretRequest, DeleteLocationSecretResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_id = request.location_id
        self.secret_id = request.secret_id
        await stream.send_message(DeleteLocationSecretResponse())

    async def GetRobot(self, stream: Stream[GetRobotRequest, GetRobotResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_id = request.id
        await stream.send_message(GetRobotResponse(robot=self.robot))

    async def GetRoverRentalRobots(self, stream: Stream[GetRoverRentalRobotsRequest, GetRoverRentalRobotsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetRoverRentalRobotsResponse(robots=self.rover_rental_robots))

    async def GetRobotParts(self, stream: Stream[GetRobotPartsRequest, GetRobotPartsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_id = request.robot_id
        await stream.send_message(GetRobotPartsResponse(parts=[self.robot_part]))

    async def GetRobotPart(self, stream: Stream[GetRobotPartRequest, GetRobotPartResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.id
        await stream.send_message(GetRobotPartResponse(part=self.robot_part))

    async def GetRobotPartLogs(self, stream: Stream[GetRobotPartLogsRequest, GetRobotPartLogsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.id
        self.filter = request.filter
        self.errors_only = request.errors_only
        self.levels = request.levels
        self.start = request.start
        self.end = request.end
        self.order = request.order if request.HasField("order") else None
        self.range = request.range if request.HasField("range") else None
        await stream.send_message(GetRobotPartLogsResponse(logs=[self.log_entry]))

    async def TailRobotPartLogs(self, stream: Stream[TailRobotPartLogsRequest, TailRobotPartLogsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.id
        self.errors_only = request.errors_only
        self.filter = request.filter
        await stream.send_message(TailRobotPartLogsResponse(logs=[]))

    async def GetRobotPartHistory(self, stream: Stream[GetRobotPartHistoryRequest, GetRobotPartHistoryResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.id
        self.robot_part_history_request = request
        await stream.send_message(GetRobotPartHistoryResponse(history=self.robot_part_history))

    async def UpdateRobotPart(self, stream: Stream[UpdateRobotPartRequest, UpdateRobotPartResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.id
        self.name = request.name
        self.robot_config = request.robot_config
        self.last_known_update = request.last_known_update
        self.robot_config_json = request.robot_config_json if request.HasField("robot_config_json") else None
        await stream.send_message(UpdateRobotPartResponse(part=self.robot_part))

    async def NewRobotPart(self, stream: Stream[NewRobotPartRequest, NewRobotPartResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_id = request.robot_id
        self.part_name = request.part_name
        await stream.send_message(NewRobotPartResponse(part_id=self.id))

    async def DeleteRobotPart(self, stream: Stream[DeleteRobotPartRequest, DeleteRobotPartResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.part_id
        await stream.send_message(DeleteRobotPartResponse())

    async def MarkPartAsMain(self, stream: Stream[MarkPartAsMainRequest, MarkPartAsMainResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.part_id
        await stream.send_message(MarkPartAsMainResponse())

    async def MarkPartForRestart(self, stream: Stream[MarkPartForRestartRequest, MarkPartForRestartResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.part_id
        await stream.send_message(MarkPartForRestartResponse())

    async def CreateRobotPartSecret(self, stream: Stream[CreateRobotPartSecretRequest, CreateRobotPartSecretResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.part_id
        await stream.send_message(CreateRobotPartSecretResponse(part=self.robot_part))

    async def DeleteRobotPartSecret(self, stream: Stream[DeleteRobotPartSecretRequest, DeleteRobotPartSecretResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.part_id
        self.secret_id = request.secret_id
        await stream.send_message(DeleteRobotPartSecretResponse())

    async def SetConfigProperty(self, stream: Stream[SetConfigPropertyRequest, SetConfigPropertyResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_id = request.robot_part_id
        self.property_changes = list(request.property_changes)
        results = [ConfigPropertyChangeResult(path=change.path, value=change.value, success=True) for change in self.property_changes]
        await stream.send_message(SetConfigPropertyResponse(property_changes=results))

    async def ListRobots(self, stream: Stream[ListRobotsRequest, ListRobotsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_id = request.location_id
        await stream.send_message(ListRobotsResponse(robots=[self.robot]))

    async def ListRobotsForLocations(self, stream: Stream[ListRobotsForLocationsRequest, ListRobotsForLocationsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_ids = list(request.location_ids)
        await stream.send_message(ListRobotsForLocationsResponse(robots=[self.robot]))

    async def NewRobot(self, stream: Stream[NewRobotRequest, NewRobotResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        self.location_id = request.location
        await stream.send_message(NewRobotResponse(id=self.id))

    async def UpdateRobot(self, stream: Stream[UpdateRobotRequest, UpdateRobotResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_id = request.id
        self.name = request.name
        self.location_id = request.location
        await stream.send_message(UpdateRobotResponse(robot=self.robot))

    async def DeleteRobot(self, stream: Stream[DeleteRobotRequest, DeleteRobotResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_id = request.id
        await stream.send_message(DeleteRobotResponse())

    async def AddFavoriteMachine(self, stream: Stream[AddFavoriteMachineRequest, AddFavoriteMachineResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.machine_id = request.machine_id
        await stream.send_message(AddFavoriteMachineResponse())

    async def RemoveFavoriteMachine(self, stream: Stream[RemoveFavoriteMachineRequest, RemoveFavoriteMachineResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.machine_id = request.machine_id
        await stream.send_message(RemoveFavoriteMachineResponse())

    async def ListFavoriteMachines(self, stream: Stream[ListFavoriteMachinesRequest, ListFavoriteMachinesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListFavoriteMachinesResponse(favorites=[FavoriteMachine(machine=self.robot)]))

    async def ListFragments(self, stream: Stream[ListFragmentsRequest, ListFragmentsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.fragment_visibility = request.fragment_visibility
        await stream.send_message(ListFragmentsResponse(fragments=[self.fragment]))

    async def GetFragment(self, stream: Stream[GetFragmentRequest, GetFragmentResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.fragment_id = request.id
        self.version = request.version
        await stream.send_message(GetFragmentResponse(fragment=self.fragment))

    async def GetFragmentHistory(self, stream: Stream[GetFragmentHistoryRequest, GetFragmentHistoryResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.id
        self.page_token = request.page_token
        self.page_limit = request.page_limit
        await stream.send_message(GetFragmentHistoryResponse(history=self.fragment_history))

    async def CreateFragment(self, stream: Stream[CreateFragmentRequest, CreateFragmentResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        await stream.send_message(CreateFragmentResponse(fragment=self.fragment))

    async def UpdateFragment(self, stream: Stream[UpdateFragmentRequest, UpdateFragmentResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.fragment_id = request.id
        self.name = request.name
        self.public = request.public
        self.last_known_update = request.last_known_update
        await stream.send_message(UpdateFragmentResponse(fragment=self.fragment))

    async def DeleteFragment(self, stream: Stream[DeleteFragmentRequest, DeleteFragmentResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.fragment_id = request.id
        await stream.send_message(DeleteFragmentResponse())

    async def AddRole(self, stream: Stream[AddRoleRequest, AddRoleResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.identity_id = request.authorization.identity_id
        self.role = request.authorization.authorization_id.split("_")[-1]
        self.resource_type = request.authorization.resource_type
        self.resource_id = request.authorization.resource_id
        await stream.send_message(AddRoleResponse())

    async def RemoveRole(self, stream: Stream[RemoveRoleRequest, RemoveRoleResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.identity_id = request.authorization.identity_id
        self.role = request.authorization.authorization_id.split("_")[-1]
        self.resource_type = request.authorization.resource_type
        self.resource_id = request.authorization.resource_id
        await stream.send_message(RemoveRoleResponse())

    async def ChangeRole(self, stream: Stream[ChangeRoleRequest, ChangeRoleResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.change_role_called = True
        await stream.send_message(ChangeRoleResponse())

    async def ListAuthorizations(self, stream: Stream[ListAuthorizationsRequest, ListAuthorizationsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.resource_ids = request.resource_ids
        await stream.send_message(ListAuthorizationsResponse(authorizations=self.authorizations))

    async def CheckPermissions(self, stream: Stream[CheckPermissionsRequest, CheckPermissionsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(CheckPermissionsResponse(authorized_permissions=request.permissions))

    async def CreateModule(self, stream: Stream[CreateModuleRequest, CreateModuleResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        await stream.send_message(CreateModuleResponse(module_id=self.id, url=self.url))

    async def UpdateModule(self, stream: Stream[UpdateModuleRequest, UpdateModuleResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.module_id = request.module_id
        self.module_url = request.url
        self.description = request.description
        self.models = request.models
        self.entrypoint = request.entrypoint
        self.visibility = request.visibility
        await stream.send_message(UpdateModuleResponse(url=self.url))

    async def UploadModuleFile(self, stream: Stream[UploadModuleFileRequest, UploadModuleFileResponse]) -> None:
        request_file_info = await stream.recv_message()
        assert request_file_info is not None
        self.module_file_info = request_file_info.module_file_info
        request_file = await stream.recv_message()
        assert request_file is not None
        self.file = request_file.file
        await stream.send_message(UploadModuleFileResponse(url=self.id))

    async def GetModule(self, stream: Stream[GetModuleRequest, GetModuleResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.module_id = request.module_id
        await stream.send_message(GetModuleResponse(module=self.module))

    async def ListModules(self, stream: Stream[ListModulesRequest, ListModulesResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListModulesResponse(modules=[self.module]))

    async def CreateKey(self, stream: Stream[CreateKeyRequest, CreateKeyResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(CreateKeyResponse(key=self.api_key, id=self.id))

    async def GetRobotAPIKeys(self, stream: Stream[GetRobotAPIKeysRequest, GetRobotAPIKeysResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetRobotAPIKeysResponse(api_keys=self.api_keys_with_authorizations))

    async def DeleteKey(self, stream: Stream[DeleteKeyRequest, DeleteKeyResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.id
        self.delete_key_called = True
        await stream.send_message((DeleteKeyResponse()))

    async def ListKeys(self, stream: Stream[ListKeysRequest, ListKeysResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListKeysResponse(api_keys=self.api_keys_with_authorizations))

    async def RotateKey(self, stream: Stream[RotateKeyRequest, RotateKeyResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(RotateKeyResponse(id=self.id, key=self.api_key))

    async def CreateKeyFromExistingKeyAuthorizations(
        self, stream: Stream[CreateKeyFromExistingKeyAuthorizationsRequest, CreateKeyFromExistingKeyAuthorizationsResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(CreateKeyFromExistingKeyAuthorizationsResponse(key=self.api_key, id=self.id))

    async def CreateRegistryItem(self, stream: Stream[CreateRegistryItemRequest, CreateRegistryItemResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.name = request.name
        self.package_type = request.type
        self.organization_id = request.organization_id
        await stream.send_message(CreateRegistryItemResponse())

    async def GetOrganizationsWithAccessToLocation(
        self, stream: Stream[GetOrganizationsWithAccessToLocationRequest, GetOrganizationsWithAccessToLocationResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(
            GetOrganizationsWithAccessToLocationResponse(organization_identities=[OrganizationIdentity(id=self.id, name=self.name)])
        )

    async def ListRegistryItems(self, stream: Stream[ListRegistryItemsRequest, ListRegistryItemsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(ListRegistryItemsResponse(items=self.items))

    async def UpdateRegistryItem(self, stream: Stream[UpdateRegistryItemRequest, UpdateRegistryItemResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.item_id
        self.package_type = request.type
        self.description = request.description
        self.visibility = request.visibility
        await stream.send_message(UpdateRegistryItemResponse())

    async def DeleteRegistryItem(self, stream: Stream[DeleteRegistryItemRequest, DeleteRegistryItemResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.delete_item_called = True
        await stream.send_message(DeleteRegistryItemResponse())

    async def DeprecateRegistryItem(self, stream: Stream[DeprecateRegistryItemRequest, DeprecateRegistryItemResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.item_id
        self.deprecation_message = request.message
        await stream.send_message(DeprecateRegistryItemResponse())

    async def UndeprecateRegistryItem(self, stream: Stream[UndeprecateRegistryItemRequest, UndeprecateRegistryItemResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.item_id
        await stream.send_message(UndeprecateRegistryItemResponse())

    async def DeprecateRegistryItemVersion(
        self, stream: Stream[DeprecateRegistryItemVersionRequest, DeprecateRegistryItemVersionResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.item_id
        self.version = request.version
        self.version_deprecation_message = request.message
        await stream.send_message(DeprecateRegistryItemVersionResponse())

    async def UndeprecateRegistryItemVersion(
        self, stream: Stream[UndeprecateRegistryItemVersionRequest, UndeprecateRegistryItemVersionResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.id = request.item_id
        self.version = request.version
        await stream.send_message(UndeprecateRegistryItemVersionResponse())

    async def GetRegistryItem(self, stream: Stream[GetRegistryItemRequest, GetRegistryItemResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.include_markdown_documentation = request.include_markdown_documentation
        await stream.send_message(GetRegistryItemResponse(item=self.items[0]))

    async def GetOrganizationMetadata(self, stream: Stream[GetOrganizationMetadataRequest, GetOrganizationMetadataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(
            GetOrganizationMetadataResponse(data=self.organization_metadata.get(request.organization_id, dict_to_struct({})))
        )

    async def UpdateOrganizationMetadata(
        self, stream: Stream[UpdateOrganizationMetadataRequest, UpdateOrganizationMetadataResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.organization_metadata[request.organization_id] = request.data
        await stream.send_message(UpdateOrganizationMetadataResponse())

    async def GetLocationMetadata(self, stream: Stream[GetLocationMetadataRequest, GetLocationMetadataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetLocationMetadataResponse(data=self.location_metadata.get(request.location_id, dict_to_struct({}))))

    async def UpdateLocationMetadata(self, stream: Stream[UpdateLocationMetadataRequest, UpdateLocationMetadataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.location_metadata[request.location_id] = request.data
        await stream.send_message(UpdateLocationMetadataResponse())

    async def GetRobotMetadata(self, stream: Stream[GetRobotMetadataRequest, GetRobotMetadataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetRobotMetadataResponse(data=self.robot_metadata.get(request.id, dict_to_struct({}))))

    async def UpdateRobotMetadata(self, stream: Stream[UpdateRobotMetadataRequest, UpdateRobotMetadataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_metadata[request.id] = request.data
        await stream.send_message(UpdateRobotMetadataResponse())

    async def GetRobotPartMetadata(self, stream: Stream[GetRobotPartMetadataRequest, GetRobotPartMetadataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(GetRobotPartMetadataResponse(data=self.robot_part_metadata.get(request.id, dict_to_struct({}))))

    async def UpdateRobotPartMetadata(self, stream: Stream[UpdateRobotPartMetadataRequest, UpdateRobotPartMetadataResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.robot_part_metadata[request.id] = request.data
        await stream.send_message(UpdateRobotPartMetadataResponse())

    async def UploadDevicePushToken(self, stream: Stream[UploadDevicePushTokenRequest, UploadDevicePushTokenResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        if request.app_id not in self.device_push_tokens:
            self.device_push_tokens[request.app_id] = {}
        self.device_push_tokens[request.app_id][request.device_uuid] = request.device_token
        await stream.send_message(UploadDevicePushTokenResponse())

    async def DeleteDevicePushToken(self, stream: Stream[DeleteDevicePushTokenRequest, DeleteDevicePushTokenResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        if request.app_id in self.device_push_tokens and request.device_uuid in self.device_push_tokens[request.app_id]:
            del self.device_push_tokens[request.app_id][request.device_uuid]
        await stream.send_message(DeleteDevicePushTokenResponse())

    async def GetDevicePushTokens(self, stream: Stream[GetDevicePushTokensRequest, GetDevicePushTokensResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        tokens = list(self.device_push_tokens.get(request.app_id, {}).values())
        await stream.send_message(GetDevicePushTokensResponse(device_tokens=tokens))

    async def SetFirebaseConfig(self, stream: Stream[SetFirebaseConfigRequest, SetFirebaseConfigResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.firebase_configs[request.org_id] = {"app_id": request.app_id, "config_json": request.config_json}
        await stream.send_message(SetFirebaseConfigResponse())

    async def GetFirebaseConfig(self, stream: Stream[GetFirebaseConfigRequest, GetFirebaseConfigResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        config = self.firebase_configs.get(request.org_id, {})
        app_id = config.get("app_id", "")
        await stream.send_message(GetFirebaseConfigResponse(app_id=app_id))

    async def DeleteFirebaseConfig(self, stream: Stream[DeleteFirebaseConfigRequest, DeleteFirebaseConfigResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        if request.org_id in self.firebase_configs:
            del self.firebase_configs[request.org_id]
        await stream.send_message(DeleteFirebaseConfigResponse())

    async def StreamAssistantTurn(self, stream: Stream[StreamAssistantTurnRequest, StreamAssistantTurnResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.last_stream_assistant_turn_request = request
        conversation_id = request.conversation_id or "new-conversation-id"
        await stream.send_message(StreamAssistantTurnResponse(conversation=AssistantConversationStarted(conversation_id=conversation_id)))
        await stream.send_message(StreamAssistantTurnResponse(text_delta=AssistantTextDelta(text="hello", block_index=0)))
        await stream.send_message(StreamAssistantTurnResponse(complete=AssistantTurnComplete(answer_block_index=0)))

    async def StopAssistantTurn(self, stream: Stream[StopAssistantTurnRequest, StopAssistantTurnResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.stopped_assistant_conversation_id = request.conversation_id
        await stream.send_message(StopAssistantTurnResponse())

    async def ListAssistantConversations(
        self, stream: Stream[ListAssistantConversationsRequest, ListAssistantConversationsResponse]
    ) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.last_list_assistant_conversations_request = request
        await stream.send_message(self.assistant_conversations_response)

    async def GetAssistantConversation(self, stream: Stream[GetAssistantConversationRequest, GetAssistantConversationResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        response = self.assistant_conversations.get(request.conversation_id, GetAssistantConversationResponse())
        await stream.send_message(response)

    async def ListAssistantModels(self, stream: Stream[ListAssistantModelsRequest, ListAssistantModelsResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        await stream.send_message(self.assistant_models_response)

    async def SubmitAssistantFeedback(self, stream: Stream[SubmitAssistantFeedbackRequest, SubmitAssistantFeedbackResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.assistant_feedback.append(request)
        await stream.send_message(SubmitAssistantFeedbackResponse())

    async def GetAssistantUsage(self, stream: Stream[GetAssistantUsageRequest, GetAssistantUsageResponse]) -> None:
        request = await stream.recv_message()
        assert request is not None
        self.last_get_assistant_usage_request = request
        await stream.send_message(self.assistant_usage_response)


class MockGenericService(GenericService):
    timeout: Optional[float] = None

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        self.timeout = timeout
        return {key: True for key in command.keys()}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockWorldStateStore(WorldStateStore):
    def __init__(self, name: str):
        self.extra: Optional[Mapping[str, Any]] = None
        self.timeout: Optional[float] = None
        self.uuid: Optional[bytes] = None
        super().__init__(name)

    async def list_uuids(
        self,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> List[bytes]:
        self.extra = extra
        self.timeout = timeout
        return [b"uuid1", b"uuid2", b"uuid3"]

    async def get_transform(
        self, uuid: bytes, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> "Transform":
        self.uuid = uuid
        self.extra = extra
        self.timeout = timeout
        return Transform(
            reference_frame="test_frame",
            pose_in_observer_frame=PoseInFrame(
                reference_frame="observer_frame", pose=Pose(x=1.0, y=2.0, z=3.0, o_x=0.0, o_y=0.0, o_z=1.0, theta=0.0)
            ),
            uuid=uuid,
        )

    async def stream_transform_changes(  # type: ignore
        self, *, extra: Optional[Mapping[str, Any]] = None, timeout: Optional[float] = None
    ) -> AsyncGenerator[StreamTransformChangesResponse, None]:
        self.extra = extra
        self.timeout = timeout

        changes = [
            StreamTransformChangesResponse(change_type=TransformChangeType.TRANSFORM_CHANGE_TYPE_ADDED, transform=Transform(uuid=b"uuid1")),
            StreamTransformChangesResponse(
                change_type=TransformChangeType.TRANSFORM_CHANGE_TYPE_UPDATED, transform=Transform(uuid=b"uuid2")
            ),
        ]

        for change in changes:
            yield change

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        self.timeout = timeout
        return {"cmd": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}


class MockChatModel(ChatModel):
    def __init__(self, name: str):
        self.extra: Optional[Mapping[str, Any]] = None
        self.timeout: Optional[float] = None
        self.messages: Optional[List[Message]] = None
        self.model: Optional[str] = None
        self.tools: Optional[List[Tool]] = None
        self.tool_choice: Optional[ToolChoice] = None
        self.sampling: Optional[SamplingParams] = None
        self.response_format: Optional[ResponseFormat] = None
        self.reasoning: Optional[ReasoningParams] = None
        self.audio_output: Optional[AudioOutputParams] = None
        self.inputs: Optional[List[str]] = None
        self.dimensions: Optional[int] = None
        self.adapter_name: Optional[str] = None
        self.path: Optional[str] = None
        self.base_model: Optional[str] = None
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
    ) -> AsyncGenerator[ChatResponse, None]:
        self.messages = messages
        self.model = model
        self.tools = tools
        self.tool_choice = tool_choice
        self.sampling = sampling
        self.response_format = response_format
        self.reasoning = reasoning
        self.audio_output = audio_output
        self.extra = extra
        self.timeout = timeout

        chunks = [
            ChatResponse(model="test-model", content_delta="Hello"),
            ChatResponse(
                content_delta=", world!",
                finish_reason=FinishReason.FINISH_REASON_STOP,
                usage=Usage(prompt_tokens=1, completion_tokens=2, total_tokens=3),
            ),
        ]

        for chunk in chunks:
            yield chunk

    async def list_models(
        self,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> List[ModelInfo]:
        self.extra = extra
        self.timeout = timeout
        return [ModelInfo(id="test-model", is_default=True)]

    async def count_tokens(
        self,
        messages: List[Message],
        *,
        model: str = "",
        tools: Optional[List[Tool]] = None,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> CountTokensResponse:
        self.messages = messages
        self.model = model
        self.tools = tools
        self.extra = extra
        self.timeout = timeout
        return CountTokensResponse(token_count=42, context_length=4096)

    async def embed(
        self,
        inputs: List[str],
        *,
        model: str = "",
        dimensions: Optional[int] = None,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> EmbedResponse:
        self.inputs = inputs
        self.model = model
        self.dimensions = dimensions
        self.extra = extra
        self.timeout = timeout
        return EmbedResponse(
            embeddings=[Embedding(values=[0.1, 0.2, 0.3]) for _ in inputs],
            usage=Usage(prompt_tokens=len(inputs), total_tokens=len(inputs)),
        )

    async def load_adapter(
        self,
        adapter_name: str,
        path: str,
        *,
        base_model: str = "",
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> None:
        self.adapter_name = adapter_name
        self.path = path
        self.base_model = base_model
        self.extra = extra
        self.timeout = timeout

    async def unload_adapter(
        self,
        adapter_name: str,
        *,
        extra: Optional[Mapping[str, Any]] = None,
        timeout: Optional[float] = None,
    ) -> None:
        self.adapter_name = adapter_name
        self.extra = extra
        self.timeout = timeout

    async def do_command(self, command: Mapping[str, ValueTypes], *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        self.timeout = timeout
        return {"cmd": command}

    async def get_status(self, *, timeout: Optional[float] = None, **kwargs) -> Mapping[str, ValueTypes]:
        return {}
