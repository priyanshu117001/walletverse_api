# src/openapi_server/repos/customization_repo.py
from ..db.mongodb import customizations_collection
import datetime

def _to_json(doc):
    if not doc:
        return None
    doc["id"] = str(doc["_id"])
    doc.pop("_id", None)
    return doc

async def list_customizations():
    cursor = customizations_collection.find()
    out = []
    async for d in cursor:
        out.append(_to_json(d))
    return out

async def create_customization(customization_data: dict):
    """Create a new customization option"""
    customization_data["created_at"] = datetime.datetime.utcnow()
    result = await customizations_collection.insert_one(customization_data)
    customization_data["_id"] = result.inserted_id
    return _to_json(customization_data)

async def delete_customization(customization_id: str):
    """Delete a customization option by ID"""
    from bson import ObjectId
    try:
        result = await customizations_collection.delete_one({"_id": ObjectId(customization_id)})
        return result.deleted_count > 0
    except:
        return False

async def seed_defaults():
    # Useful helper to seed baseline options if empty
    count = await customizations_collection.count_documents({})
    if count == 0:
        docs = [
            {"category": "color", "name": "Black"},
            {"category": "color", "name": "Brown"},
            {"category": "design", "name": "Classic"},
            {"category": "design", "name": "Minimal"},
            {"category": "leather", "name": "Full-grain"},
            {"category": "leather", "name": "Vegan"},
            {"category": "charm", "name": "Star"},
            {"category": "charm", "name": "Heart"},
        ]
        await customizations_collection.insert_many(docs)
