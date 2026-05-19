from fastapi import APIRouter, Depends, HTTPException, status
from app.database import get_database
from app.utils.auth import get_current_active_user
from app.services.marketplace.amazon_service import AmazonMarketplaceService
from app.services.agents import MarketplaceMappingAgent
from app.models.product import ProductStatus
from bson import ObjectId
from datetime import datetime

router = APIRouter(prefix="/marketplace", tags=["Marketplace"])


@router.post("/amazon/prepare-listing")
async def prepare_amazon_listing(product_id: str, current_user: dict = Depends(get_current_active_user)):
    """Prepare Amazon listing for a product"""
    db = get_database()

    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid product ID")

    # Check if product exists
    product = await db.products.find_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    # Map product to Amazon format using agent
    agent = MarketplaceMappingAgent()
    result = await agent.execute({"product_id": product_id, "marketplace": "amazon"})

    if not result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=result.get("error"))

    # Prepare listing using Amazon service
    amazon_service = AmazonMarketplaceService()
    listing_result = await amazon_service.prepare_listing(product, result["mapped_data"])

    if not listing_result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to prepare listing")

    # Update product status
    await db.products.update_one(
        {"_id": ObjectId(product_id)}, {"$set": {"status": ProductStatus.READY_FOR_AMAZON, "updated_at": datetime.utcnow()}}
    )

    return listing_result


@router.post("/amazon/submit-listing")
async def submit_amazon_listing(product_id: str, current_user: dict = Depends(get_current_active_user)):
    """Submit listing to Amazon (Mock for MVP)"""
    db = get_database()

    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid product ID")

    # Check if product exists
    product = await db.products.find_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    # Check if product is ready for Amazon
    if product.get("status") != ProductStatus.READY_FOR_AMAZON and product.get("status") != ProductStatus.USER_APPROVED:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Product is not ready for Amazon submission"
        )

    # Map and prepare listing
    agent = MarketplaceMappingAgent()
    map_result = await agent.execute({"product_id": product_id, "marketplace": "amazon"})

    if not map_result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=map_result.get("error"))

    amazon_service = AmazonMarketplaceService()
    listing_result = await amazon_service.prepare_listing(product, map_result["mapped_data"])

    if not listing_result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to prepare listing")

    # Submit listing
    submission_result = await amazon_service.submit_listing(listing_result["listing_data"])

    if not submission_result.get("success"):
        # Update product status to failed
        await db.products.update_one(
            {"_id": ObjectId(product_id)},
            {
                "$set": {
                    "status": ProductStatus.FAILED,
                    "error_message": "Failed to submit listing",
                    "updated_at": datetime.utcnow(),
                }
            },
        )
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to submit listing")

    # Update product status to submitted
    await db.products.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": {"status": ProductStatus.LISTING_SUBMITTED, "updated_at": datetime.utcnow()}},
    )

    return submission_result
