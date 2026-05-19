from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from typing import List
from io import BytesIO
from openpyxl import load_workbook
from pydantic import ValidationError
from app.schemas.product import ProductCreate, ProductImportResponse, ProductUpdate, ProductResponse
from app.database import get_database
from app.utils.auth import get_current_active_user
from app.models.product import ProductStatus
from app.services.agents import InstagramMarketingAgent
from bson import ObjectId
from datetime import datetime

router = APIRouter(prefix="/products", tags=["Products"])

EXCEL_HEADER_ALIASES = {
    "product name": "product_name",
    "product_name": "product_name",
    "name": "product_name",
    "brand": "brand",
    "category": "category",
    "sub category": "sub_category",
    "sub_category": "sub_category",
    "sku": "sku",
    "price": "price",
    "mrp": "price",
    "discount price": "discount_price",
    "discount_price": "discount_price",
    "sale price": "discount_price",
    "stock": "stock_quantity",
    "stock quantity": "stock_quantity",
    "stock_quantity": "stock_quantity",
    "images": "product_images",
    "product images": "product_images",
    "product_images": "product_images",
    "short description": "short_description",
    "short_description": "short_description",
    "long description": "long_description",
    "long_description": "long_description",
    "bullet points": "bullet_points",
    "bullet_points": "bullet_points",
    "seo keywords": "seo_keywords",
    "seo_keywords": "seo_keywords",
    "dimensions": "dimensions",
    "weight": "weight",
    "material": "material",
    "color": "color",
    "warranty": "warranty",
    "shipping information": "shipping_information",
    "shipping_information": "shipping_information",
    "return policy": "return_policy",
    "return_policy": "return_policy",
    "target marketplace": "target_marketplace",
    "target_marketplace": "target_marketplace",
}

LIST_FIELDS = {"product_images", "bullet_points", "seo_keywords"}


@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(product_data: ProductCreate, current_user: dict = Depends(get_current_active_user)):
    """Create a new product"""
    db = get_database()

    product_doc = {
        "user_id": str(current_user["_id"]),
        **product_data.model_dump(),
        "status": ProductStatus.DRAFT,
        "approved_by_user": False,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    }

    result = await db.products.insert_one(product_doc)
    product_doc["_id"] = result.inserted_id
    await _trigger_instagram_post_for_new_product(str(result.inserted_id), str(current_user["_id"]))

    return _product_to_response(product_doc)


@router.post("/import-excel", response_model=ProductImportResponse, status_code=status.HTTP_201_CREATED)
async def import_products_from_excel(
    file: UploadFile = File(...), current_user: dict = Depends(get_current_active_user)
):
    """Import products from an Excel sheet."""
    if not file.filename.lower().endswith((".xlsx", ".xlsm")):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Upload a .xlsx or .xlsm Excel file")

    db = get_database()
    workbook_data = await file.read()

    try:
        workbook = load_workbook(BytesIO(workbook_data), data_only=True)
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid Excel file: {exc}")

    sheet = workbook.active
    rows = list(sheet.iter_rows(values_only=True))
    if not rows:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Excel sheet is empty")

    headers = [_normalize_header(value) for value in rows[0]]
    if "product_name" not in headers or "price" not in headers:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Excel must include Product Name and Price columns",
        )

    imported_products = []
    errors = []

    for row_number, values in enumerate(rows[1:], start=2):
        if not values or all(value in (None, "") for value in values):
            continue

        raw_product = {}
        for index, value in enumerate(values):
            if index >= len(headers):
                continue
            field_name = headers[index]
            if not field_name or value in (None, ""):
                continue
            raw_product[field_name] = _normalize_excel_value(field_name, value)

        try:
            product_data = ProductCreate(**raw_product)
        except ValidationError as exc:
            errors.append({"row": row_number, "error": _format_validation_error(exc)})
            continue

        product_doc = {
            "user_id": str(current_user["_id"]),
            **product_data.model_dump(),
            "status": ProductStatus.DRAFT,
            "approved_by_user": False,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }

        result = await db.products.insert_one(product_doc)
        product_doc["_id"] = result.inserted_id
        await _trigger_instagram_post_for_new_product(str(result.inserted_id), str(current_user["_id"]))
        imported_products.append(_product_to_response(product_doc))

    return ProductImportResponse(
        imported_count=len(imported_products),
        failed_count=len(errors),
        products=imported_products,
        errors=errors,
    )


@router.get("", response_model=List[ProductResponse])
async def get_products(current_user: dict = Depends(get_current_active_user)):
    """Get all products for current user"""
    db = get_database()

    products = await db.products.find({"user_id": str(current_user["_id"])}).to_list(length=1000)

    return [_product_to_response(product) for product in products]


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: str, current_user: dict = Depends(get_current_active_user)):
    """Get a specific product"""
    db = get_database()

    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid product ID")

    product = await db.products.find_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    return _product_to_response(product)


@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: str, product_data: ProductUpdate, current_user: dict = Depends(get_current_active_user)
):
    """Update a product"""
    db = get_database()

    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid product ID")

    # Check if product exists
    product = await db.products.find_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})

    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    # Update product
    update_data = {k: v for k, v in product_data.model_dump(exclude_unset=True).items() if v is not None}
    update_data["updated_at"] = datetime.utcnow()

    await db.products.update_one({"_id": ObjectId(product_id)}, {"$set": update_data})

    # Get updated product
    updated_product = await db.products.find_one({"_id": ObjectId(product_id)})

    return _product_to_response(updated_product)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: str, current_user: dict = Depends(get_current_active_user)):
    """Delete a product"""
    db = get_database()

    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid product ID")

    result = await db.products.delete_one({"_id": ObjectId(product_id), "user_id": str(current_user["_id"])})

    if result.deleted_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")


def _product_to_response(product: dict) -> ProductResponse:
    """Convert product document to response"""
    return ProductResponse(
        id=str(product["_id"]),
        user_id=product["user_id"],
        product_name=product["product_name"],
        brand=product.get("brand"),
        category=product.get("category"),
        sub_category=product.get("sub_category"),
        sku=product.get("sku"),
        price=product["price"],
        discount_price=product.get("discount_price"),
        stock_quantity=product["stock_quantity"],
        product_images=product.get("product_images", []),
        short_description=product.get("short_description"),
        long_description=product.get("long_description"),
        bullet_points=product.get("bullet_points", []),
        seo_keywords=product.get("seo_keywords", []),
        dimensions=product.get("dimensions"),
        weight=product.get("weight"),
        material=product.get("material"),
        color=product.get("color"),
        warranty=product.get("warranty"),
        shipping_information=product.get("shipping_information"),
        return_policy=product.get("return_policy"),
        marketplace_specific_fields=product.get("marketplace_specific_fields", {}),
        status=product["status"],
        target_marketplace=product.get("target_marketplace", "amazon"),
        created_at=product["created_at"].isoformat(),
        updated_at=product["updated_at"].isoformat(),
        approved_by_user=product.get("approved_by_user", False),
        error_message=product.get("error_message"),
        final_notes=product.get("final_notes"),
    )


async def _trigger_instagram_post_for_new_product(product_id: str, user_id: str) -> None:
    """Create a draft Instagram post when a new product is listed."""
    db = get_database()
    agent = InstagramMarketingAgent()
    try:
        result = await agent.execute(
            {
                "product_ids": [product_id],
                "user_id": user_id,
                "context": {
                    "post_description": "Create an Instagram post introducing this newly listed product.",
                    "template_id": "product_launch",
                    "tone": "friendly",
                },
            }
        )
        if result.get("success"):
            return

        note = f"Instagram post generation failed: {result.get('error')}"
    except Exception as exc:
        note = f"Instagram post generation failed: {exc}"

    await db.products.update_one(
        {"_id": ObjectId(product_id)},
        {
            "$set": {
                "final_notes": note,
                "updated_at": datetime.utcnow(),
            }
        },
    )


def _normalize_header(value) -> str:
    if value is None:
        return ""
    normalized = str(value).strip().lower().replace("-", " ").replace("_", " ")
    normalized = " ".join(normalized.split())
    return EXCEL_HEADER_ALIASES.get(normalized, normalized.replace(" ", "_"))


def _normalize_excel_value(field_name: str, value):
    if field_name in LIST_FIELDS:
        if isinstance(value, str):
            return [item.strip() for item in value.replace("\n", ",").split(",") if item.strip()]
        return [str(value).strip()]

    if field_name in {"price", "discount_price"}:
        return float(value)

    if field_name == "stock_quantity":
        return int(value)

    return value.strip() if isinstance(value, str) else value


def _format_validation_error(exc: ValidationError) -> str:
    return "; ".join(f"{'.'.join(str(part) for part in error['loc'])}: {error['msg']}" for error in exc.errors())
