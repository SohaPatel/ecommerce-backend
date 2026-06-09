from bson import ObjectId
from fastapi import HTTPException

from app.db.collections import (
    complaints_collection,
    orders_collection,
)
from app.utils.timestamps import get_timestamps
from app.utils.objectid import (
    serialize_object_id,
    is_valid_object_id,
)

from app.schemas.complaint import ComplaintCreate


def create_complaint(
    complaint: ComplaintCreate,
    current_user: dict
):
    if not is_valid_object_id(
        complaint.order_id
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid order id"
        )

    order = orders_collection.find_one(
        {
            "_id": ObjectId(
                complaint.order_id
            )
        }
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    complaint_data = {
        **complaint.model_dump(),
        "user_id": current_user["_id"],
        "status": "open",
        **get_timestamps()
    }

    result = complaints_collection.insert_one(
        complaint_data
    )

    created = complaints_collection.find_one(
        {
            "_id": result.inserted_id
        }
    )

    created = serialize_object_id(
        created
    )

    created["user_id"] = str(
        created["user_id"]
    )

    return created

def get_my_complaints(
    current_user: dict
):
    complaints = list(
        complaints_collection.find(
            {
                "user_id": current_user["_id"]
            }
        )
    )

    serialized_complaints = []

    for complaint in complaints:
        complaint = serialize_object_id(
            complaint
        )

        complaint["user_id"] = str(
            complaint["user_id"]
        )

        serialized_complaints.append(
            complaint
        )

    return serialized_complaints

def get_complaint_by_id(
    complaint_id: str,
    current_user: dict
):
    if not is_valid_object_id(
        complaint_id
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid complaint id"
        )

    complaint = complaints_collection.find_one(
        {
            "_id": ObjectId(
                complaint_id
            )
        }
    )

    if not complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    if str(
        complaint["user_id"]
    ) != str(
        current_user["_id"]
    ):
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    complaint = serialize_object_id(
        complaint
    )

    complaint["user_id"] = str(
        complaint["user_id"]
    )

    return complaint