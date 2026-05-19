from typing import Dict, Any, List
from .base_agent import BaseAgent
from app.models.workflow import AgentType, WorkflowStatus
from app.database import get_database
from bson import ObjectId
from datetime import datetime


class OrchestratorAgent(BaseAgent):
    """Agent to orchestrate workflow execution"""

    def __init__(self):
        super().__init__(
            agent_type=AgentType.ORCHESTRATOR,
            name="Orchestrator Agent"
        )

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Orchestrate workflow execution"""
        workflow_id = input_data.get("workflow_id")
        workflow_type = input_data.get("workflow_type", "listing_generation")

        if not workflow_id:
            return {
                "success": False,
                "error": "Workflow ID is required",
            }

        # Determine next steps based on workflow type
        if workflow_type == "listing_generation":
            next_steps = self._get_listing_workflow_steps()
        elif workflow_type == "instagram_post":
            next_steps = self._get_instagram_workflow_steps()
        else:
            return {
                "success": False,
                "error": f"Unknown workflow type: {workflow_type}",
            }

        return {
            "success": True,
            "workflow_id": workflow_id,
            "next_steps": next_steps,
        }

    def _get_listing_workflow_steps(self) -> List[str]:
        """Get workflow steps for listing generation"""
        return [
            "product_validation",
            "content_generation",
            "marketplace_mapping",
        ]

    def _get_instagram_workflow_steps(self) -> List[str]:
        """Get workflow steps for Instagram post generation"""
        return [
            "instagram_marketing",
        ]

    def requires_approval(self) -> bool:
        """Orchestrator doesn't require approval"""
        return False
