from datetime import datetime, UTC
from bson import ObjectId

from fastapi import HTTPException

from app.db.collections import users_collection
from app.utils.objectid import (
    is_valid_object_id,
    serialize_object_id,
)


def update_user_role(
    user_id: str,
    role: str
):
    if not is_valid_object_id(user_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid user id"
        )

    mongo_user_id = ObjectId(user_id)

    user = users_collection.find_one(
        {
            "_id": mongo_user_id
        }
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    users_collection.update_one(
        {
            "_id": mongo_user_id
        },
        {
            "$set": {
                "role": role,
                "updatedAt": datetime.now(UTC)
            }
        }
    )

    updated_user = users_collection.find_one(
        {
            "_id": mongo_user_id
        }
    )

    updated_user = serialize_object_id(
        updated_user
    )

    updated_user.pop(
        "password_hash",
        None
    )

    return updated_user