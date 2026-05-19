from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List
from datetime import datetime
from bson import ObjectId
from enum import Enum
from app.models.object_id import PyObjectId


class ProductStatus(str, Enum):
    DRAFT = "draft"
    AI_CONTENT_GENERATED = "ai_content_generated"
    USER_APPROVED = "user_approved"
    READY_FOR_AMAZON = "ready_for_amazon"
    LISTING_SUBMITTED = "listing_submitted"
    LISTED_SUCCESSFULLY = "listed_successfully"
    FAILED = "failed"
    INSTAGRAM_POST_GENERATED = "instagram_post_generated"
    REPORT_SENT = "report_sent"


class Product(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        use_enum_values=True,
    )

    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    user_id: str

    # Basic Information
    product_name: str
    brand: Optional[str] = None
    category: Optional[str] = None
    sub_category: Optional[str] = None
    sku: Optional[str] = None

    # Pricing
    price: float
    discount_price: Optional[float] = None
    stock_quantity: int = 0

    # Images
    product_images: List[str] = []

    # Descriptions
    short_description: Optional[str] = None
    long_description: Optional[str] = None
    bullet_points: List[str] = []
    seo_keywords: List[str] = []

    # Product Details
    dimensions: Optional[str] = None
    weight: Optional[str] = None
    material: Optional[str] = None
    color: Optional[str] = None
    warranty: Optional[str] = None

    # Shipping and Returns
    shipping_information: Optional[str] = None
    return_policy: Optional[str] = None

    # Marketplace Specific
    marketplace_specific_fields: dict = {}

    # Status and Tracking
    status: ProductStatus = ProductStatus.DRAFT
    target_marketplace: str = "amazon"

    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    approved_by_user: bool = False
    error_message: Optional[str] = None
    final_notes: Optional[str] = None
