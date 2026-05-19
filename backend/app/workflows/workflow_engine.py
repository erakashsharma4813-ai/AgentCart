from typing import Dict, Any, List
from app.database import get_database
from app.models.workflow import WorkflowStatus, AgentType
from app.services.agents import (
    ProductValidationAgent,
    ContentGenerationAgent,
    MarketplaceMappingAgent,
    InstagramMarketingAgent,
    ReportAgent,
    OrchestratorAgent,
)
from bson import ObjectId
from datetime import datetime


class WorkflowEngine:
    """Engine to execute and manage workflows"""

    def __init__(self):
        self.agents = {
            "product_validation": ProductValidationAgent(),
            "content_generation": ContentGenerationAgent(),
            "marketplace_mapping": MarketplaceMappingAgent(),
            "instagram_marketing": InstagramMarketingAgent(),
            "report": ReportAgent(),
            "orchestrator": OrchestratorAgent(),
        }

    async def start_workflow(
        self, user_id: str, product_ids: List[str], workflow_type: str, target_marketplace: str = "amazon"
    ) -> str:
        """Start a new workflow"""
        db = get_database()

        # Create workflow run
        workflow_doc = {
            "user_id": user_id,
            "product_ids": product_ids,
            "workflow_type": workflow_type,
            "target_marketplace": target_marketplace,
            "status": WorkflowStatus.PENDING,
            "current_step": 0,
            "total_steps": 0,
            "steps": [],
            "metadata": {},
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }

        result = await db.workflow_runs.insert_one(workflow_doc)
        workflow_id = str(result.inserted_id)

        # Execute orchestrator to determine workflow steps
        orchestrator_input = {
            "workflow_id": workflow_id,
            "workflow_type": workflow_type,
        }

        orchestrator_result = await self.agents["orchestrator"].execute(orchestrator_input)

        if not orchestrator_result.get("success"):
            await db.workflow_runs.update_one(
                {"_id": ObjectId(workflow_id)},
                {"$set": {"status": WorkflowStatus.FAILED, "updated_at": datetime.utcnow()}}
            )
            return workflow_id

        # Start executing workflow steps
        await self._execute_workflow(workflow_id, product_ids, orchestrator_result.get("next_steps", []))

        return workflow_id

    async def _execute_workflow(self, workflow_id: str, product_ids: List[str], step_names: List[str]):
        """Execute workflow steps"""
        db = get_database()

        # Update total steps
        await db.workflow_runs.update_one(
            {"_id": ObjectId(workflow_id)},
            {
                "$set": {
                    "total_steps": len(step_names) * len(product_ids),
                    "status": WorkflowStatus.IN_PROGRESS,
                    "updated_at": datetime.utcnow(),
                }
            }
        )

        step_number = 1

        for product_id in product_ids:
            for step_name in step_names:
                # Execute step
                await self._execute_step(workflow_id, step_number, step_name, product_id)
                step_number += 1

        # Mark workflow as complete
        await db.workflow_runs.update_one(
            {"_id": ObjectId(workflow_id)},
            {
                "$set": {
                    "status": WorkflowStatus.COMPLETED,
                    "updated_at": datetime.utcnow(),
                    "completed_at": datetime.utcnow(),
                }
            }
        )

    async def _execute_step(self, workflow_id: str, step_number: int, step_name: str, product_id: str):
        """Execute a single workflow step"""
        db = get_database()

        agent = self.agents.get(step_name)
        if not agent:
            return

        # Create workflow step
        step_doc = {
            "workflow_id": workflow_id,
            "step_number": step_number,
            "agent_type": agent.agent_type,
            "agent_name": agent.name,
            "input_data": {"product_id": product_id},
            "output_data": {},
            "status": WorkflowStatus.IN_PROGRESS,
            "requires_approval": agent.requires_approval(),
            "user_approved": False,
            "started_at": datetime.utcnow(),
            "created_at": datetime.utcnow(),
        }

        result = await db.workflow_steps.insert_one(step_doc)
        step_id = str(result.inserted_id)

        # Execute agent
        try:
            output = await agent.execute({"product_id": product_id})

            # Update step with output
            await db.workflow_steps.update_one(
                {"_id": ObjectId(step_id)},
                {
                    "$set": {
                        "output_data": output,
                        "status": WorkflowStatus.WAITING_APPROVAL if agent.requires_approval() else WorkflowStatus.COMPLETED,
                        "completed_at": datetime.utcnow(),
                    }
                }
            )

            # Update workflow run
            await db.workflow_runs.update_one(
                {"_id": ObjectId(workflow_id)},
                {
                    "$push": {"steps": step_id},
                    "$set": {"current_step": step_number, "updated_at": datetime.utcnow()},
                }
            )

        except Exception as e:
            # Update step with error
            await db.workflow_steps.update_one(
                {"_id": ObjectId(step_id)},
                {
                    "$set": {
                        "status": WorkflowStatus.FAILED,
                        "error_message": str(e),
                        "completed_at": datetime.utcnow(),
                    }
                }
            )

    async def approve_step(self, workflow_id: str, step_id: str, approved: bool, feedback: str = None):
        """Approve or reject a workflow step"""
        db = get_database()

        # Update step
        await db.workflow_steps.update_one(
            {"_id": ObjectId(step_id)},
            {
                "$set": {
                    "user_approved": approved,
                    "status": WorkflowStatus.COMPLETED if approved else WorkflowStatus.FAILED,
                }
            }
        )

    async def get_workflow_status(self, workflow_id: str) -> Dict[str, Any]:
        """Get workflow status"""
        db = get_database()

        workflow = await db.workflow_runs.find_one({"_id": ObjectId(workflow_id)})
        if not workflow:
            return None

        # Get all steps
        steps = []
        for step_id in workflow.get("steps", []):
            step = await db.workflow_steps.find_one({"_id": ObjectId(step_id)})
            if step:
                step["id"] = str(step.pop("_id"))
                step["created_at"] = step["created_at"].isoformat()
                steps.append(step)

        workflow["id"] = str(workflow.pop("_id"))
        workflow["created_at"] = workflow["created_at"].isoformat()
        workflow["updated_at"] = workflow["updated_at"].isoformat()
        if workflow.get("completed_at"):
            workflow["completed_at"] = workflow["completed_at"].isoformat()
        workflow["steps"] = steps

        return workflow
