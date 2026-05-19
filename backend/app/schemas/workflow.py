from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class WorkflowStart(BaseModel):
    product_ids: List[str] = Field(..., min_items=1)
    workflow_type: str = "listing_generation"  # listing_generation, instagram_post
    target_marketplace: str = "amazon"
    metadata: Dict[str, Any] = {}


class WorkflowApproval(BaseModel):
    approved: bool
    feedback: Optional[str] = None


class WorkflowStepResponse(BaseModel):
    id: str
    workflow_id: str
    step_number: int
    agent_type: str
    agent_name: str
    input_data: Dict[str, Any]
    output_data: Dict[str, Any]
    status: str
    requires_approval: bool
    user_approved: bool
    error_message: Optional[str]
    created_at: str


class WorkflowStatusResponse(BaseModel):
    id: str
    user_id: str
    product_ids: List[str]
    workflow_type: str
    target_marketplace: str
    status: str
    current_step: int
    total_steps: int
    steps: List[WorkflowStepResponse]
    metadata: Dict[str, Any]
    created_at: str
    updated_at: str
    completed_at: Optional[str]
