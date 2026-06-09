from bson import ObjectId
from fastapi import HTTPException

from app.db.collections import (
    carts_collection,
    products_collection,
)
from app.utils.objectid import (
    is_valid_object_id,
    serialize_object_id,
)
from app.schemas.cart import (
    CartAdd,
    CartUpdate,
)

def add_to_cart(
    cart_item: CartAdd,
    current_user: dict
):
    if not is_valid_object_id(
        cart_item.product_id
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    product = products_collection.find_one(
        {
            "_id": ObjectId(
                cart_item.product_id
            )
        }
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    existing_cart_item = carts_collection.find_one(
        {
            "user_id": current_user["_id"],
            "product_id": ObjectId(
                cart_item.product_id
            )
        }
    )

    if existing_cart_item:
        new_quantity = (
            existing_cart_item["quantity"]
            + cart_item.quantity
        )

        carts_collection.update_one(
            {
                "_id": existing_cart_item["_id"]
            },
            {
                "$set": {
                    "quantity": new_quantity
                }
            }
        )

        updated_item = carts_collection.find_one(
            {
                "_id": existing_cart_item["_id"]
            }
        )

        updated_item = serialize_object_id(
            updated_item
        )

        updated_item["user_id"] = str(
            updated_item["user_id"]
        )

        updated_item["product_id"] = str(
            updated_item["product_id"]
        )

        return updated_item

    cart_data = {
        "user_id": current_user["_id"],
        "product_id": ObjectId(
            cart_item.product_id
        ),
        "quantity": cart_item.quantity
    }

    result = carts_collection.insert_one(
        cart_data
    )

    created_item = carts_collection.find_one(
        {
            "_id": result.inserted_id
        }
    )

    created_item = serialize_object_id(
        created_item
    )

    created_item["user_id"] = str(
        created_item["user_id"]
    )

    created_item["product_id"] = str(
        created_item["product_id"]
    )

    return created_item

def get_cart(
    current_user: dict
):
    cart_items = list(
        carts_collection.find(
            {
                "user_id": current_user["_id"]
            }
        )
    )

    serialized_items = []

    for item in cart_items:
        item = serialize_object_id(item)

        item["user_id"] = str(
            item["user_id"]
        )

        item["product_id"] = str(
            item["product_id"]
        )

        serialized_items.append(item)

    return serialized_items

def update_cart_item(
    product_id: str,
    cart_data: CartUpdate,
    current_user: dict
):
    if not is_valid_object_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    cart_item = carts_collection.find_one(
        {
            "user_id": current_user["_id"],
            "product_id": ObjectId(product_id)
        }
    )

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    carts_collection.update_one(
        {
            "_id": cart_item["_id"]
        },
        {
            "$set": {
                "quantity": cart_data.quantity
            }
        }
    )

    updated_item = carts_collection.find_one(
        {
            "_id": cart_item["_id"]
        }
    )

    updated_item = serialize_object_id(
        updated_item
    )

    updated_item["user_id"] = str(
        updated_item["user_id"]
    )

    updated_item["product_id"] = str(
        updated_item["product_id"]
    )

    return updated_item

def remove_cart_item(
    product_id: str,
    current_user: dict
):
    if not is_valid_object_id(product_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid product id"
        )

    cart_item = carts_collection.find_one(
        {
            "user_id": current_user["_id"],
            "product_id": ObjectId(product_id)
        }
    )

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    carts_collection.delete_one(
        {
            "_id": cart_item["_id"]
        }
    )

    return {
        "message": "Item removed from cart"
    }