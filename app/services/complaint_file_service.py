from app.services.google_drive_service import (
    upload_file_to_drive
)


def upload_complaint_file(
    file_bytes: bytes,
    filename: str
):
    return upload_file_to_drive(
        file_bytes=file_bytes,
        filename=filename,
        content_type="application/octet-stream"
    )