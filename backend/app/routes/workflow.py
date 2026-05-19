from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.workflow import WorkflowStart, WorkflowApproval, WorkflowStatusResponse, WorkflowStepResponse
from app.database import get_database
from app.utils.auth import get_current_active_user
from app.workflows.workflow_engine import WorkflowEngine
from bson import ObjectId

router = APIRouter(prefix="/workflow", tags=["Workflow"])


@router.post("/start")
async def start_workflow(workflow_data: WorkflowStart, current_user: dict = Depends(get_current_active_user)):
    """Start a new workflow"""
    engine = WorkflowEngine()

    workflow_id = await engine.start_workflow(
        user_id=str(current_user["_id"]),
        product_ids=workflow_data.product_ids,
        workflow_type=workflow_data.workflow_type,
        target_marketplace=workflow_data.target_marketplace,
    )

    return {"workflow_id": workflow_id, "message": "Workflow started successfully"}


@router.post("/approve-action")
async def approve_action(
    workflow_id: str, step_id: str, approval: WorkflowApproval, current_user: dict = Depends(get_current_active_user)
):
    """Approve or reject a workflow action"""
    db = get_database()

    # Validate workflow ID
    if not ObjectId.is_valid(workflow_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid workflow ID")

    # Check if workflow exists and belongs to user
    workflow = await db.workflow_runs.find_one({"_id": ObjectId(workflow_id), "user_id": str(current_user["_id"])})

    if not workflow:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workflow not found")

    # Approve step
    engine = WorkflowEngine()
    await engine.approve_step(workflow_id, step_id, approval.approved, approval.feedback)

    return {"message": "Action approved successfully" if approval.approved else "Action rejected"}


@router.get("/status/{workflow_id}", response_model=WorkflowStatusResponse)
async def get_workflow_status(workflow_id: str, current_user: dict = Depends(get_current_active_user)):
    """Get workflow status"""
    if not ObjectId.is_valid(workflow_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid workflow ID")

    engine = WorkflowEngine()
    workflow = await engine.get_workflow_status(workflow_id)

    if not workflow:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workflow not found")

    # Check if workflow belongs to user
    if workflow["user_id"] != str(current_user["_id"]):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    # Convert steps to response format
    steps = [
        WorkflowStepResponse(
            id=step["id"],
            workflow_id=step["workflow_id"],
            step_number=step["step_number"],
            agent_type=step["agent_type"],
            agent_name=step["agent_name"],
            input_data=step["input_data"],
            output_data=step["output_data"],
            status=step["status"],
            requires_approval=step["requires_approval"],
            user_approved=step["user_approved"],
            error_message=step.get("error_message"),
            created_at=step["created_at"],
        )
        for step in workflow.get("steps", [])
    ]

    return WorkflowStatusResponse(
        id=workflow["id"],
        user_id=workflow["user_id"],
        product_ids=workflow["product_ids"],
        workflow_type=workflow["workflow_type"],
        target_marketplace=workflow["target_marketplace"],
        status=workflow["status"],
        current_step=workflow["current_step"],
        total_steps=workflow["total_steps"],
        steps=steps,
        metadata=workflow.get("metadata", {}),
        created_at=workflow["created_at"],
        updated_at=workflow["updated_at"],
        completed_at=workflow.get("completed_at"),
    )
