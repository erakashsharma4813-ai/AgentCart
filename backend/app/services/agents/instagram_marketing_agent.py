from typing import Dict, Any, List
from .base_agent import BaseAgent
from app.models.workflow import AgentType
from app.services.ai import get_ai_provider
from app.database import get_database
from bson import ObjectId
from datetime import datetime


class InstagramMarketingAgent(BaseAgent):
    """Agent to generate Instagram marketing content"""

    def __init__(self):
        super().__init__(
            agent_type=AgentType.INSTAGRAM_MARKETING,
            name="Instagram Marketing Agent"
        )
        self.ai_provider = get_ai_provider()

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate Instagram marketing content"""
        product_ids = input_data.get("product_ids", [])
        context = input_data.get("context", {})
        user_id = input_data.get("user_id")
        post_description = context.get("post_description")

        # Fetch products from database
        db = get_database()
        products = []
        for product_id in product_ids:
            product = await db.products.find_one({"_id": ObjectId(product_id)})
            if product:
                products.append(product)

        if product_ids and not products:
            return {
                "success": False,
                "error": "No valid products found",
            }

        if not products and not post_description:
            return {
                "success": False,
                "error": "Provide product IDs or a post description",
            }

        # Generate Instagram content using AI provider
        generated_content = await self.ai_provider.generate_instagram_content(
            products, context
        )

        # Store Instagram post in database
        instagram_post_doc = {
            "product_ids": product_ids,
            "user_id": products[0].get("user_id") if products else user_id,
            "caption": generated_content.get("caption"),
            "hashtags": generated_content.get("hashtags", []),
            "banner_text": generated_content.get("banner_text"),
            "promotional_copy": generated_content.get("promotional_copy"),
            "post_description": post_description,
            "template_id": context.get("template_id"),
            "discount": context.get("discount"),
            "target_audience": context.get("target_audience"),
            "tone": context.get("tone", "friendly"),
            "status": "draft",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }

        result = await db.instagram_posts.insert_one(instagram_post_doc)
        instagram_post_id = str(result.inserted_id)

        return {
            "success": True,
            "instagram_post_id": instagram_post_id,
            "generated_content": generated_content,
        }

    def requires_approval(self) -> bool:
        """Instagram marketing content requires user approval"""
        return True
