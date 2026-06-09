from bson import ObjectId
from fastapi import HTTPException

from app.db.collections import (
    carts_collection,
    orders_collection,
    products_collection,
)

from app.utils.objectid import (
    serialize_object_id,
    is_valid_object_id,
)
from app.utils.timestamps import (
    get_timestamps,
)

from app.schemas.order import (
    OrderStatusUpdate,
)

def create_order(
    current_user: dict
):
    cart_items = list(
        carts_collection.find(
            {
                "user_id": current_user["_id"]
            }
        )
    )

    if not cart_items:
        raise HTTPException(
            status_code=400,
            detail="Cart is empty"
        )

    order_items = []
    total_amount = 0

    for cart_item in cart_items:

        product = products_collection.find_one(
            {
                "_id": cart_item["product_id"]
            }
        )

        if not product:
            continue

        item_total = (
            product["price"]
            * cart_item["quantity"]
        )

        total_amount += item_total

        order_items.append(
            {
                "product_id": str(
                    product["_id"]
                ),
                "quantity": cart_item[
                    "quantity"
                ],
                "price": product["price"]
            }
        )

    order_data = {
        "user_id": current_user["_id"],
        "items": order_items,
        "total_amount": total_amount,
        "status": "pending",
        **get_timestamps()
    }

    result = orders_collection.insert_one(
        order_data
    )

    carts_collection.delete_many(
        {
            "user_id": current_user["_id"]
        }
    )

    created_order = orders_collection.find_one(
        {
            "_id": result.inserted_id
        }
    )

    created_order = serialize_object_id(
        created_order
    )

    created_order["user_id"] = str(
        created_order["user_id"]
    )

    return created_order

def get_my_orders(
    current_user: dict
):
    orders = list(
        orders_collection.find(
            {
                "user_id": current_user["_id"]
            }
        )
    )

    serialized_orders = []

    for order in orders:
        order = serialize_object_id(
            order
        )

        order["user_id"] = str(
            order["user_id"]
        )

        serialized_orders.append(
            order
        )

    return serialized_orders

def get_order_by_id(
    order_id: str,
    current_user: dict
):
    if not is_valid_object_id(order_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid order id"
        )

    order = orders_collection.find_one(
        {
            "_id": ObjectId(order_id)
        }
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if str(order["user_id"]) != str(
        current_user["_id"]
    ):
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    order = serialize_object_id(
        order
    )

    order["user_id"] = str(
        order["user_id"]
    )

    return order

from datetime import datetime, UTC


def update_order_status(
    order_id: str,
    status: str,
    current_user: dict
):
    if not is_valid_object_id(order_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid order id"
        )

    order = orders_collection.find_one(
        {
            "_id": ObjectId(order_id)
        }
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    orders_collection.update_one(
        {
            "_id": ObjectId(order_id)
        },
        {
            "$set": {
                "status": status,
                "updatedAt": datetime.now(
                    UTC
                )
            }
        }
    )

    updated_order = orders_collection.find_one(
        {
            "_id": ObjectId(order_id)
        }
    )

    updated_order = serialize_object_id(
        updated_order
    )

    updated_order["user_id"] = str(
        updated_order["user_id"]
    )

    return updated_order