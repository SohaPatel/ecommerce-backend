from bson import ObjectId


def serialize_object_id(document: dict) -> dict:
    if not document:
        return document

    document = document.copy()
    document["id"] = str(document.pop("_id"))

    return document


def serialize_list(documents):
    return [serialize_object_id(doc) for doc in documents]


def is_valid_object_id(id: str) -> bool:
    return ObjectId.is_valid(id)