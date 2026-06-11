from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload

from io import BytesIO
import os

SCOPES = [
    "https://www.googleapis.com/auth/drive.file"
]

CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"


def get_drive_service():
    creds = None

    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES
        )

    if not creds or not creds.valid:
        if (
            creds
            and creds.expired
            and creds.refresh_token
        ):
            creds.refresh(Request())

        else:
            flow = (
                InstalledAppFlow
                .from_client_secrets_file(
                    CREDENTIALS_FILE,
                    SCOPES
                )
            )

            creds = flow.run_local_server(host="localhost",
                port=8080,
                open_browser=True
                )

        with open(
            TOKEN_FILE,
            "w"
        ) as token:
            token.write(
                creds.to_json()
            )

    return build(
        "drive",
        "v3",
        credentials=creds
    )


def upload_file_to_drive(
    file_bytes: bytes,
    filename: str,
    content_type: str
):
    service = get_drive_service()

    file_metadata = {
        "name": filename
    }

    media = MediaIoBaseUpload(
        BytesIO(file_bytes),
        mimetype=content_type,
        resumable=False
    )

    uploaded_file = (
        service.files()
        .create(
            body=file_metadata,
            media_body=media,
            fields="id,name"
        )
        .execute()
    )

    file_id = uploaded_file["id"]

    service.permissions().create(
        fileId=file_id,
        body={
            "type": "anyone",
            "role": "reader"
        }
    ).execute()

    return (
        f"https://drive.google.com/file/d/{file_id}/view?usp=sharing"
    )