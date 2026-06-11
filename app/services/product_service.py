from app.db.collections import products_collection
from app.schemas.product import ProductCreate
from app.utils.timestamps import get_timestamps

from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
)
from bson import ObjectId
from fastapi import HTTPException

from app.utils.objectid import (
    is_valid_object_id,
    serialize_object_id,
)

from datetime import datetime, UTC

from app.services.file_upload_service import (
    upload_pdf_file
)
import requests

def create_product(
    product: ProductCreate,
    current_user: dict
):
    product_data = {
        **product.model_dump(),
        "seller_id": current_user["_id"],
        "rating": 0,
        "pdf_url": None,
        **get_timestamps()
    }

    result = products_collection.insert_one(
        product_data
    )

    created_product = products_collection.find_one(
        {
            "_id": result.inserted_id
        }
    )
    created_product = serialize_object_id(
    created_product
    )
    created_product["seller_id"] = str(
    created_product["seller_id"]
    )
    return created_product
def get_all_products():
    products = list(
        products_collection.find()
    )

    serialized_products = []

    for product in products:
        product = serialize_object_id(
            product
        )

        product["seller_id"] = str(
            product["seller_id"]
        )

        serialized_products.append(
            product
        )

    return serialized_products
def get_product_by_id(
    product_id: str
):
    if not is_valid_object_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    product = products_collection.find_one(
        {
            "_id": ObjectId(product_id)
        }
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product = serialize_object_id(
        product
    )

    product["seller_id"] = str(
        product["seller_id"]
    )

    return product

def update_product(
    product_id: str,
    product_data: ProductUpdate,
    current_user: dict
):
    if not is_valid_object_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    product = products_collection.find_one(
        {
            "_id": ObjectId(product_id)
        }
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    is_owner = (
        str(product["seller_id"])
        == str(current_user["_id"])
    )

    is_admin = (
        current_user["role"]
        == "admin"
    )

    if not (is_owner or is_admin):
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    update_data = product_data.model_dump(
        exclude_unset=True
    )

    update_data["updatedAt"] = datetime.now(
        UTC
    )

    products_collection.update_one(
        {
            "_id": ObjectId(product_id)
        },
        {
            "$set": update_data
        }
    )

    updated_product = products_collection.find_one(
        {
            "_id": ObjectId(product_id)
        }
    )

    updated_product = serialize_object_id(
        updated_product
    )

    updated_product["seller_id"] = str(
        updated_product["seller_id"]
    )

    return updated_product

def delete_product(
    product_id: str,
    current_user: dict
):
    if not is_valid_object_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    product = products_collection.find_one(
        {
            "_id": ObjectId(product_id)
        }
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    is_owner = (
        str(product["seller_id"])
        == str(current_user["_id"])
    )

    is_admin = (
        current_user["role"]
        == "admin"
    )

    if not (is_owner or is_admin):
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    products_collection.delete_one(
        {
            "_id": ObjectId(product_id)
        }
    )

    return {
        "message": "Product deleted successfully"
    }
def upload_product_pdf(
    product_id: str,
    file_bytes: bytes,
    filename: str,
    current_user: dict
):
    if not is_valid_object_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    product = products_collection.find_one(
        {
            "_id": ObjectId(product_id)
        }
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    is_owner = (
        str(product["seller_id"])
        == str(current_user["_id"])
    )

    is_admin = (
        current_user["role"]
        == "admin"
    )

    if not (is_owner or is_admin):
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    file_url = upload_pdf_file(
        file_bytes=file_bytes,
        filename=filename
    )

    products_collection.update_one(
        {
            "_id": ObjectId(product_id)
        },
        {
            "$set": {
                "pdf_url": file_url,
                "updatedAt": datetime.now(
                    UTC
                )
            }
        }
    )

    return {
        "pdf_url": file_url
    }

def get_product_pdf(
    product_id: str
):
    if not is_valid_object_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    product = products_collection.find_one(
        {
            "_id": ObjectId(product_id)
        }
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    pdf_url = product.get(
        "pdf_url"
    )

    if not pdf_url:
        raise HTTPException(
            status_code=404,
            detail="PDF not found"
        )

    return {
        "pdf_url": pdf_url
    }

def preload_products():
    response = requests.get(
        "https://dummyjson.com/products"
    )

    if response.status_code != 200:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch products"
        )

    products = response.json()["products"]

    inserted_count = 0

    for item in products:
        existing_product = products_collection.find_one(
            {
                "title": item["title"]
            }
        )

        if existing_product:
            continue

        product_data = {
            "title": item["title"],
            "description": item["description"],
            "category": item["category"],
            "price": float(item["price"]),
            "rating": float(item["rating"]),
            "brand": item.get(
                "brand",
                "Unknown"
            ),
            "images": item.get(
                "images",
                []
            ),
            "seller_id": None,
            "quantity": int(
                item.get(
                    "stock",
                    0
                )
            ),
            "pdf_url": None,
            **get_timestamps()
        }

        products_collection.insert_one(
            product_data
        )

        inserted_count += 1

    return {
        "message": "Products preloaded successfully",
        "inserted_count": inserted_count
    }