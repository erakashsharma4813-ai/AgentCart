from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


class AIContentGenerationRequest(BaseModel):
    product_id: str
    content_type: str = "listing"  # listing, instagram_post
    regenerate: bool = False


class AIContentResponse(BaseModel):
    id: str
    product_id: str
    content_type: str
    title: Optional[str]
    description: Optional[str]
    bullet_points: List[str]
    seo_keywords: List[str]
    instagram_caption: Optional[str]
    instagram_hashtags: List[str]
    instagram_banner_text: Optional[str]
    instagram_promotional_copy: Optional[str]
    user_approved: bool
    created_at: str


class InstagramPostRequest(BaseModel):
    product_ids: List[str] = Field(default_factory=list)
    post_description: Optional[str] = None
    template_id: Optional[str] = None
    discount: Optional[str] = None
    target_audience: Optional[str] = None
    tone: str = "friendly"  # professional, luxury, local_shop, friendly, festive


class InstagramPostResponse(BaseModel):
    id: str
    product_ids: List[str]
    caption: str
    hashtags: List[str]
    banner_text: Optional[str]
    promotional_copy: Optional[str]
    post_description: Optional[str] = None
    template_id: Optional[str] = None
    discount: Optional[str]
    target_audience: Optional[str]
    tone: str
    status: str
    created_at: str


class ProductValidationResponse(BaseModel):
    product_id: str
    is_valid: bool
    missing_fields: List[str]
    suggestions: List[str]
    warnings: List[str]
