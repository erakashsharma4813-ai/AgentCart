from typing import Dict, Any, List
from .base_ai_provider import BaseAIProvider


class MockAIProvider(BaseAIProvider):
    """Mock AI provider for testing and development"""

    def __init__(self, api_key: str = None):
        super().__init__(api_key)

    async def generate_text(self, prompt: str, **kwargs) -> str:
        """Generate mock text"""
        return f"Mock AI generated response for: {prompt[:50]}..."

    async def generate_listing_content(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate mock product listing content"""
        product_name = product_data.get("product_name", "Product")
        brand = product_data.get("brand", "Brand")
        category = product_data.get("category", "Category")
        price = product_data.get("price", 0)

        title = f"{brand} {product_name} - Premium Quality {category}"

        description = f"""Discover the exceptional {product_name} from {brand}, designed to meet your highest expectations.

This premium {category} offers outstanding quality and value at just ${price}. Perfect for both everyday use and special occasions, this product combines durability with style.

Key Features:
- High-quality construction
- Premium materials
- Reliable performance
- Great value for money
- Trusted brand quality

Whether you're looking for {category} for personal use or as a gift, this {product_name} is an excellent choice. Order now and experience the difference quality makes!"""

        bullet_points = [
            f"Premium {category} from trusted brand {brand}",
            "High-quality materials ensure long-lasting durability",
            "Perfect for daily use and special occasions",
            f"Excellent value at ${price}",
            "Easy to use and maintain",
        ]

        seo_keywords = [
            product_name.lower(),
            brand.lower(),
            category.lower(),
            "premium",
            "quality",
            "best",
            "buy online",
            "affordable",
            "durable",
            "reliable",
        ]

        return {
            "title": title,
            "description": description,
            "bullet_points": bullet_points,
            "seo_keywords": seo_keywords,
        }

    async def generate_instagram_content(
        self, products_data: List[Dict[str, Any]], context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate mock Instagram post content"""
        tone = context.get("tone", "friendly")
        post_description = context.get("post_description")
        template_id = context.get("template_id") or "fresh_ai"
        discount = context.get("discount")
        target_audience = context.get("target_audience", "everyone")

        product_names = [p.get("product_name", "Product") for p in products_data]
        if product_names:
            products_text = ", ".join(product_names[:3])
            if len(product_names) > 3:
                products_text += f" and {len(product_names) - 3} more"
        else:
            products_text = "your brand"

        templates = {
            "product_launch": "Announce what is new and make the product the hero.",
            "storytelling": "Tell a simple brand story that connects emotionally.",
            "educational": "Teach the audience how this helps or solves a problem.",
            "social_proof": "Build trust with quality, customer value, and credibility.",
            "fresh_ai": "Create an original post from the user's brief.",
        }
        template_direction = templates.get(template_id, templates["fresh_ai"])

        if tone == "luxury":
            caption = f"Elevate your everyday with {products_text}. "
        elif tone == "professional":
            caption = f"Discover our professional-grade products: {products_text}. "
        elif tone == "festive":
            caption = f"Bring fresh energy to your feed with {products_text}. "
        elif tone == "local_shop":
            caption = f"Support local! Check out our handpicked {products_text}. "
        else:
            caption = f"Hey friends! We've got something special for you: {products_text}. "

        if post_description:
            caption += f"\n\n{post_description.strip()}"

        if discount:
            caption += f"\nSpecial discount: {discount}"

        caption += f"\n\nPerfect for {target_audience}. {template_direction}"
        caption += "\n\n#ShopNow #QualityProducts #BestDeals"

        hashtags = [
            "shopping",
            "onlineshopping",
            "products",
            "deals",
            "sale",
            "quality",
            "trending",
            "newcollection",
            "shoplocal",
            "smallbusiness",
        ]

        if template_id == "product_launch":
            hashtags.extend(["newarrival", "productlaunch"])
        elif template_id == "educational":
            hashtags.extend(["tips", "learnmore"])
        elif template_id == "social_proof":
            hashtags.extend(["trusted", "customerfavorite"])

        banner_text = products_text.upper()
        if discount:
            banner_text += f"\n{discount}"

        promotional_copy = f"Create a clean Instagram visual for {products_text}. "
        if post_description:
            promotional_copy += f"Focus on: {post_description.strip()} "
        if discount:
            promotional_copy += f"Include {discount}. "
        promotional_copy += template_direction

        return {
            "caption": caption,
            "hashtags": hashtags,
            "banner_text": banner_text,
            "promotional_copy": promotional_copy,
        }

    async def validate_product(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate mock product data"""
        required_fields = [
            "product_name",
            "price",
            "category",
            "short_description",
        ]

        missing_fields = []
        suggestions = []
        warnings = []

        for field in required_fields:
            if not product_data.get(field):
                missing_fields.append(field)

        if not product_data.get("brand"):
            suggestions.append("Consider adding a brand name for better visibility")

        if not product_data.get("product_images") or len(product_data.get("product_images", [])) == 0:
            suggestions.append("Add product images to improve conversion rates")

        if not product_data.get("seo_keywords") or len(product_data.get("seo_keywords", [])) < 5:
            suggestions.append("Add at least 5 SEO keywords for better searchability")

        if not product_data.get("bullet_points") or len(product_data.get("bullet_points", [])) < 3:
            suggestions.append("Add at least 3 bullet points highlighting key features")

        price = product_data.get("price", 0)
        discount_price = product_data.get("discount_price")

        if discount_price and discount_price >= price:
            warnings.append("Discount price should be less than regular price")

        if product_data.get("stock_quantity", 0) <= 0:
            warnings.append("Product is out of stock")

        is_valid = len(missing_fields) == 0 and len(warnings) == 0

        return {
            "is_valid": is_valid,
            "missing_fields": missing_fields,
            "suggestions": suggestions,
            "warnings": warnings,
        }
