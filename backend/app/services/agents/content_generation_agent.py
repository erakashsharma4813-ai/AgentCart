from typing import Dict, Any
from .base_agent import BaseAgent
from app.models.workflow import AgentType
from app.services.ai import get_ai_provider
from app.database import get_database
from bson import ObjectId
from datetime import datetime


class ContentGenerationAgent(BaseAgent):
    """Agent to generate product listing content"""

    def __init__(self):
        super().__init__(
            agent_type=AgentType.CONTENT_GENERATION,
            name="Content Generation Agent"
        )
        self.ai_provider = get_ai_provider()

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate content for product listing"""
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

        # Generate content using AI provider
        generated_content = await self.ai_provider.generate_listing_content(product)

        # Store generated content in database
        ai_content_doc = {
            "product_id": product_id,
            "user_id": product.get("user_id"),
            "content_type": "listing",
            "title": generated_content.get("title"),
            "description": generated_content.get("description"),
            "bullet_points": generated_content.get("bullet_points", []),
            "seo_keywords": generated_content.get("seo_keywords", []),
            "ai_provider": "mock",
            "user_approved": False,
            "applied_to_product": False,
            "created_at": datetime.utcnow(),
        }

        result = await db.ai_generated_content.insert_one(ai_content_doc)
        ai_content_id = str(result.inserted_id)

        return {
            "success": True,
            "product_id": product_id,
            "ai_content_id": ai_content_id,
            "generated_content": generated_content,
        }

    def requires_approval(self) -> bool:
        """Content generation requires user approval"""
        return True
