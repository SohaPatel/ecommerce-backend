from app.db.collections import users_collection
from app.core.security import hash_password
from app.utils.timestamps import get_timestamps
from app.utils.objectid import serialize_object_id

from app.schemas.user import UserCreate
from fastapi import HTTPException
from app.core.security import (
    verify_password,
    create_access_token
)


def register_user(user: UserCreate):
    existing_user = users_collection.find_one(
        {"email": user.email}
    )

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    user_data = {
        "name": user.name,
        "email": user.email,
        "password_hash": hash_password(user.password),
        "role": "buyer",
        **get_timestamps()
    }

    result = users_collection.insert_one(user_data)

    created_user = users_collection.find_one(
        {"_id": result.inserted_id}
    )

    created_user = serialize_object_id(created_user)

    created_user.pop("password_hash", None)

    return created_user

def login_user(email: str, password: str):
    user = users_collection.find_one(
        {"email": email}
    )

    if not user:
        raise HTTPException(status_code=400, detail="Invalid email or password")

    if not verify_password(
        password,
        user["password_hash"]
    ):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    token = create_access_token(
        {
            "sub": str(user["_id"]),
            "role": user["role"]
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }