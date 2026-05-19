from typing import Dict, Any, List
from .base_agent import BaseAgent
from app.models.workflow import AgentType
from app.database import get_database
from bson import ObjectId


class ReportAgent(BaseAgent):
    """Agent to generate reports"""

    def __init__(self):
        super().__init__(
            agent_type=AgentType.REPORT_GENERATION,
            name="Report Generation Agent"
        )

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate report for products"""
        product_ids = input_data.get("product_ids", [])

        if not product_ids:
            return {
                "success": False,
                "error": "At least one product ID is required",
            }

        # Fetch products from database
        db = get_database()
        products = []
        for product_id in product_ids:
            product = await db.products.find_one({"_id": ObjectId(product_id)})
            if product:
                products.append(product)

        if not products:
            return {
                "success": False,
                "error": "No valid products found",
            }

        # Generate report data
        report_data = []
        for product in products:
            report_data.append({
                "product_id": str(product.get("_id")),
                "product_name": product.get("product_name"),
                "sku": product.get("sku", ""),
                "marketplace": product.get("target_marketplace"),
                "listing_status": product.get("status"),
                "instagram_post_status": "generated" if product.get("status") == "instagram_post_generated" else "pending",
                "error_message": product.get("error_message", ""),
                "created_date": product.get("created_at").isoformat() if product.get("created_at") else "",
                "updated_date": product.get("updated_at").isoformat() if product.get("updated_at") else "",
                "approved_by_user": product.get("approved_by_user", False),
                "final_notes": product.get("final_notes", ""),
            })

        return {
            "success": True,
            "report_data": report_data,
        }

    def requires_approval(self) -> bool:
        """Report generation doesn't require approval"""
        return False
