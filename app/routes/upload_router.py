from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends
)

from app.dependencies.auth import (
    get_current_user
)

from app.services.complaint_file_service import (
    upload_complaint_file
)

router = APIRouter(
    prefix="/upload",
    tags=["Uploads"]
)


@router.post(
    "/complaint-file"
)
def upload_complaint_attachment(
    file: UploadFile = File(...),
    current_user=Depends(
        get_current_user
    )
):
    file_url = upload_complaint_file(
        file_bytes=file.file.read(),
        filename=file.filename
    )

    return {
        "file_url": file_url,
        "file_type": "complaint"
    }