from app.db.mongodb import db

users_collection = db["users"]
products_collection = db["products"]
carts_collection = db["carts"]
orders_collection = db["orders"]
complaints_collection = db["complaints"]
uploads_collection = db["uploads"]