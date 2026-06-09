from fastapi import (
    APIRouter,
    Depends,
)

from app.dependencies.auth import (
    get_current_user,
)

from app.schemas.complaint import (
    ComplaintCreate,
    ComplaintResponse,
)

from app.services.complaint_service import (
    create_complaint,
    get_my_complaints,
    get_complaint_by_id
)

router = APIRouter(
    prefix="/complaints",
    tags=["Complaints"]
)


@router.post(
    "",
    response_model=ComplaintResponse
)
def create_new_complaint(
    complaint: ComplaintCreate,
    current_user=Depends(
        get_current_user
    )
):
    return create_complaint(
        complaint=complaint,
        current_user=current_user
    )


@router.get(
    "",
    response_model=list[ComplaintResponse]
)
def get_complaints(
    current_user=Depends(
        get_current_user
    )
):
    return get_my_complaints(
        current_user=current_user
    )


@router.get(
    "/{complaint_id}",
    response_model=ComplaintResponse
)
def get_complaint(
    complaint_id: str,
    current_user=Depends(
        get_current_user
    )
):
    return get_complaint_by_id(
        complaint_id=complaint_id,
        current_user=current_user
    )