from datetime import datetime, UTC


def get_timestamps():
    now = datetime.now(UTC)

    return {
        "createdAt": now,
        "updatedAt": now
    }