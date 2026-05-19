from typing import Dict, Any
from .base_agent import BaseAgent
from app.models.workflow import AgentType
from app.services.ai import get_ai_provider
from app.database import get_database
from bson import ObjectId


class ProductValidationAgent(BaseAgent):
    """Agent to validate product data"""

    def __init__(self):
        super().__init__(
            agent_type=AgentType.PRODUCT_VALIDATION,
            name="Product Validation Agent"
        )
        self.ai_provider = get_ai_provider()

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate product data"""
        product_id = input_data.get("product_id")

        if not product_id:
            return {
                "success": False,
                "error": "Product ID is required",
            }

        # Fetch product from database
        db = get_database()
        product = await db.products.find_one({"_id": ObjectId(product_id)})

        if not product:
            return {
                "success": False,
                "error": "Product not found",
            }

        # Validate using AI provider
        validation_result = await self.ai_provider.validate_product(product)

        return {
            "success": True,
            "product_id": product_id,
            "validation": validation_result,
        }

    def requires_approval(self) -> bool:
        """Product validation doesn't require approval"""
        return False
