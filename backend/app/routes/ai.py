from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.ai_content import (
    AIContentGenerationRequest,
    AIContentResponse,
    InstagramPostRequest,
    InstagramPostResponse,
    ProductValidationResponse,
)
from app.database import get_database
from app.utils.auth import get_current_active_user
from app.services.agents import ProductValidationAgent, ContentGenerationAgent, InstagramMarketingAgent
from bson import ObjectId

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/generate-listing/{product_id}", response_model=AIContentResponse)
async def generate_listing(product_id: str, current_user: dict = Depends(get_current_active_user)):
    """Generate AI listing content for a product"""
    db = get_database()

    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid product ID")

    # Check if product exists
    product = await db.products.find_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    # Generate content using agent
    agent = ContentGenerationAgent()
    result = await agent.execute({"product_id": product_id})

    if not result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=result.get("error"))

    # Get generated content
    ai_content = await db.ai_generated_content.find_one({"_id": ObjectId(result["ai_content_id"])})

    return AIContentResponse(
        id=str(ai_content["_id"]),
        product_id=ai_content["product_id"],
        content_type=ai_content["content_type"],
        title=ai_content.get("title"),
        description=ai_content.get("description"),
        bullet_points=ai_content.get("bullet_points", []),
        seo_keywords=ai_content.get("seo_keywords", []),
        instagram_caption=ai_content.get("instagram_caption"),
        instagram_hashtags=ai_content.get("instagram_hashtags", []),
        instagram_banner_text=ai_content.get("instagram_banner_text"),
        instagram_promotional_copy=ai_content.get("instagram_promotional_copy"),
        user_approved=ai_content.get("user_approved", False),
        created_at=ai_content["created_at"].isoformat(),
    )


@router.post("/generate-instagram-post", response_model=InstagramPostResponse)
async def generate_instagram_post(request: InstagramPostRequest, current_user: dict = Depends(get_current_active_user)):
    """Generate an Instagram post from selected products, a prompt, or a template"""
    db = get_database()

    if not request.product_ids and not request.post_description:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Select products or describe the post you want to create",
        )

    for product_id in request.product_ids:
        if not ObjectId.is_valid(product_id):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid product ID: {product_id}")
        product = await db.products.find_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Product not found: {product_id}")

    # Generate Instagram content using agent
    agent = InstagramMarketingAgent()
    context = {
        "post_description": request.post_description,
        "template_id": request.template_id,
        "discount": request.discount,
        "target_audience": request.target_audience,
        "tone": request.tone,
    }

    result = await agent.execute(
        {"product_ids": request.product_ids, "context": context, "user_id": str(current_user["_id"])}
    )

    if not result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=result.get("error"))

    # Get Instagram post
    instagram_post = await db.instagram_posts.find_one({"_id": ObjectId(result["instagram_post_id"])})

    return InstagramPostResponse(
        id=str(instagram_post["_id"]),
        product_ids=instagram_post["product_ids"],
        caption=instagram_post["caption"],
        hashtags=instagram_post.get("hashtags", []),
        banner_text=instagram_post.get("banner_text"),
        promotional_copy=instagram_post.get("promotional_copy"),
        post_description=instagram_post.get("post_description"),
        template_id=instagram_post.get("template_id"),
        discount=instagram_post.get("discount"),
        target_audience=instagram_post.get("target_audience"),
        tone=instagram_post.get("tone", "friendly"),
        status=instagram_post["status"],
        created_at=instagram_post["created_at"].isoformat(),
    )


@router.post("/validate-product/{product_id}", response_model=ProductValidationResponse)
async def validate_product(product_id: str, current_user: dict = Depends(get_current_active_user)):
    """Validate product data"""
    db = get_database()

    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid product ID")

    # Check if product exists
    product = await db.products.find_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    # Validate using agent
    agent = ProductValidationAgent()
    result = await agent.execute({"product_id": product_id})

    if not result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=result.get("error"))

    validation = result["validation"]

    return ProductValidationResponse(
        product_id=product_id,
        is_valid=validation["is_valid"],
        missing_fields=validation["missing_fields"],
        suggestions=validation["suggestions"],
        warnings=validation["warnings"],
    )
