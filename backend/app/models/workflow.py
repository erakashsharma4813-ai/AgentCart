from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from bson import ObjectId
from enum import Enum
from app.models.object_id import PyObjectId


class WorkflowStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    WAITING_APPROVAL = "waiting_approval"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class AgentType(str, Enum):
    PRODUCT_VALIDATION = "product_validation"
    CONTENT_GENERATION = "content_generation"
    MARKETPLACE_MAPPING = "marketplace_mapping"
    INSTAGRAM_MARKETING = "instagram_marketing"
    REPORT_GENERATION = "report_generation"
    ORCHESTRATOR = "orchestrator"


class WorkflowStep(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        use_enum_values=True,
    )

    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    workflow_id: str
    step_number: int
    agent_type: AgentType
    agent_name: str
    input_data: Dict[str, Any] = {}
    output_data: Dict[str, Any] = {}
    status: WorkflowStatus = WorkflowStatus.PENDING
    requires_approval: bool = False
    user_approved: bool = False
    error_message: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class WorkflowRun(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        use_enum_values=True,
    )

    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    user_id: str
    product_ids: List[str]
    workflow_type: str  # e.g., "listing_generation", "instagram_post"
    target_marketplace: str = "amazon"
    status: WorkflowStatus = WorkflowStatus.PENDING
    current_step: int = 0
    total_steps: int = 0
    steps: List[str] = []  # List of WorkflowStep IDs
    metadata: Dict[str, Any] = {}
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = None
