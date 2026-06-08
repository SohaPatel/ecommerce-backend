from pymongo import MongoClient
from app.core.config import MONGODB_URI, DATABASE_NAME
import certifi

mongo_client = MongoClient(
    MONGODB_URI,
    tlsCAFile=certifi.where()
)

mongo_client.admin.command("ping")

db = mongo_client[DATABASE_NAME]