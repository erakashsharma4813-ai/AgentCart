from typing import Dict, Any
from .base_agent import BaseAgent
from app.models.workflow import AgentType
from app.database import get_database
from bson import ObjectId


class MarketplaceMappingAgent(BaseAgent):
    """Agent to map product data to marketplace-specific format"""

    def __init__(self):
        super().__init__(
            agent_type=AgentType.MARKETPLACE_MAPPING,
            name="Marketplace Mapping Agent"
        )

    async def execute(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Map product to marketplace format"""
        product_id = input_data.get("product_id")
        marketplace = input_data.get("marketplace", "amazon")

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

        # Map to marketplace-specific format
        if marketplace == "amazon":
            mapped_data = self._map_to_amazon_format(product)
        else:
            return {
                "success": False,
                "error": f"Marketplace {marketplace} not supported yet",
            }

        return {
            "success": True,
            "product_id": product_id,
            "marketplace": marketplace,
            "mapped_data": mapped_data,
        }

    def _map_to_amazon_format(self, product: Dict[str, Any]) -> Dict[str, Any]:
        """Map product to Amazon listing format"""
        return {
            "sku": product.get("sku", ""),
            "product-id": product.get("sku", ""),
            "product-id-type": "SKU",
            "item-name": product.get("product_name", ""),
            "brand-name": product.get("brand", ""),
            "item-description": product.get("long_description", ""),
            "bullet-point1": product.get("bullet_points", [])[0] if len(product.get("bullet_points", [])) > 0 else "",
            "bullet-point2": product.get("bullet_points", [])[1] if len(product.get("bullet_points", [])) > 1 else "",
            "bullet-point3": product.get("bullet_points", [])[2] if len(product.get("bullet_points", [])) > 2 else "",
            "bullet-point4": product.get("bullet_points", [])[3] if len(product.get("bullet_points", [])) > 3 else "",
            "bullet-point5": product.get("bullet_points", [])[4] if len(product.get("bullet_points", [])) > 4 else "",
            "standard-price": product.get("price", 0),
            "sale-price": product.get("discount_price", ""),
            "quantity": product.get("stock_quantity", 0),
            "main-image-url": product.get("product_images", [])[0] if len(product.get("product_images", [])) > 0 else "",
            "other-image-url1": product.get("product_images", [])[1] if len(product.get("product_images", [])) > 1 else "",
            "other-image-url2": product.get("product_images", [])[2] if len(product.get("product_images", [])) > 2 else "",
            "generic-keywords": ", ".join(product.get("seo_keywords", [])),
            "item-weight": product.get("weight", ""),
            "item-dimensions": product.get("dimensions", ""),
            "material": product.get("material", ""),
            "color": product.get("color", ""),
            "warranty-description": product.get("warranty", ""),
        }

    def requires_approval(self) -> bool:
        """Marketplace mapping doesn't require approval"""
        return False
