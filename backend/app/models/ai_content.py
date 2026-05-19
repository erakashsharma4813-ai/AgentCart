from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from bson import ObjectId
from app.models.object_id import PyObjectId


class AIGeneratedContent(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
    )

    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    product_id: str
    user_id: str
    content_type: str  # e.g., "listing", "instagram_post"

    # Generated Content
    title: Optional[str] = None
    description: Optional[str] = None
    bullet_points: List[str] = []
    seo_keywords: List[str] = []

    # Instagram Content
    instagram_caption: Optional[str] = None
    instagram_hashtags: List[str] = []
    instagram_banner_text: Optional[str] = None
    instagram_promotional_copy: Optional[str] = None

    # Metadata
    ai_provider: str = "mock"
    model_used: Optional[str] = None
    prompt_used: Optional[str] = None
    generation_metadata: Dict[str, Any] = {}

    # Status
    user_approved: bool = False
    applied_to_product: bool = False

    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    approved_at: Optional[datetime] = None

class InstagramPost(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
    )

    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    product_ids: List[str]
    user_id: str

    # Content
    caption: str
    hashtags: List[str] = []
    banner_text: Optional[str] = None
    promotional_copy: Optional[str] = None
    post_description: Optional[str] = None
    template_id: Optional[str] = None

    # User Input Context
    discount: Optional[str] = None
    target_audience: Optional[str] = None
    tone: str = "friendly"  # professional, luxury, local_shop, friendly, festive

    # Status
    status: str = "draft"  # draft, approved, published

    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
