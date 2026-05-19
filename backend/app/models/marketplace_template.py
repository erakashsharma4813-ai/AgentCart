from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from bson import ObjectId
from app.models.object_id import PyObjectId


class MarketplaceTemplate(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
    )

    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    marketplace_name: str  # amazon, flipkart, indiamart, shopify, meesho
    template_version: str = "1.0"

    # Field Mappings
    required_fields: List[str] = []
    optional_fields: List[str] = []
    field_mappings: Dict[str, str] = {}  # Map generic fields to marketplace-specific

    # Validation Rules
    validation_rules: Dict[str, Any] = {}

    # Category Mappings
    category_mappings: Dict[str, str] = {}

    # Marketplace Specific Configuration
    api_endpoint: Optional[str] = None
    api_version: Optional[str] = None
    authentication_method: Optional[str] = None

    # Metadata
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
