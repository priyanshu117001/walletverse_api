# src/openapi_server/db/mongodb.py
from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "walletverse")

_client = AsyncIOMotorClient(MONGO_URI)
db = _client[DB_NAME]

# Convenience: collection shortcuts
users_collection = db["users"]
products_collection = db["products"]
customizations_collection = db["customizations"]
carts_collection = db["carts"]
orders_collection = db["orders"]