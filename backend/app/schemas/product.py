from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from app.models.product import ProductStatus


class ProductCreate(BaseModel):
    product_name: str = Field(..., min_length=1)
    brand: Optional[str] = None
    category: Optional[str] = None
    sub_category: Optional[str] = None
    sku: Optional[str] = None
    price: float = Field(..., gt=0)
    discount_price: Optional[float] = Field(None, gt=0)
    stock_quantity: int = Field(0, ge=0)
    product_images: List[str] = []
    short_description: Optional[str] = None
    long_description: Optional[str] = None
    bullet_points: List[str] = []
    seo_keywords: List[str] = []
    dimensions: Optional[str] = None
    weight: Optional[str] = None
    material: Optional[str] = None
    color: Optional[str] = None
    warranty: Optional[str] = None
    shipping_information: Optional[str] = None
    return_policy: Optional[str] = None
    marketplace_specific_fields: Dict[str, Any] = {}
    target_marketplace: str = "amazon"


class ProductUpdate(BaseModel):
    product_name: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    sub_category: Optional[str] = None
    sku: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    discount_price: Optional[float] = Field(None, gt=0)
    stock_quantity: Optional[int] = Field(None, ge=0)
    product_images: Optional[List[str]] = None
    short_description: Optional[str] = None
    long_description: Optional[str] = None
    bullet_points: Optional[List[str]] = None
    seo_keywords: Optional[List[str]] = None
    dimensions: Optional[str] = None
    weight: Optional[str] = None
    material: Optional[str] = None
    color: Optional[str] = None
    warranty: Optional[str] = None
    shipping_information: Optional[str] = None
    return_policy: Optional[str] = None
    marketplace_specific_fields: Optional[Dict[str, Any]] = None
    status: Optional[ProductStatus] = None
    approved_by_user: Optional[bool] = None
    final_notes: Optional[str] = None


class ProductResponse(BaseModel):
    id: str
    user_id: str
    product_name: str
    brand: Optional[str]
    category: Optional[str]
    sub_category: Optional[str]
    sku: Optional[str]
    price: float
    discount_price: Optional[float]
    stock_quantity: int
    product_images: List[str]
    short_description: Optional[str]
    long_description: Optional[str]
    bullet_points: List[str]
    seo_keywords: List[str]
    dimensions: Optional[str]
    weight: Optional[str]
    material: Optional[str]
    color: Optional[str]
    warranty: Optional[str]
    shipping_information: Optional[str]
    return_policy: Optional[str]
    marketplace_specific_fields: Dict[str, Any]
    status: str
    target_marketplace: str
    created_at: str
    updated_at: str
    approved_by_user: bool
    error_message: Optional[str]
    final_notes: Optional[str]


class ProductImportError(BaseModel):
    row: int
    error: str


class ProductImportResponse(BaseModel):
    imported_count: int
    failed_count: int
    products: List[ProductResponse]
    errors: List[ProductImportError]
