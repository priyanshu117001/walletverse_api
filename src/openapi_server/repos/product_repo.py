# src/openapi_server/repos/product_repo.py
from ..db.mongodb import products_collection
from bson import ObjectId
import datetime

def _to_json(doc):
    if not doc:
        return None
    doc["id"] = str(doc["_id"])
    doc.pop("_id", None)
    return doc

async def list_products():
    cursor = products_collection.find({"active": {"$ne": False}})
    items = []
    async for d in cursor:
        items.append(_to_json(d))
    return items

async def create_product(data: dict):
    doc = {
        "name": data.get("name"),
        "description": data.get("description", ""),
        "price": data.get("price", 0.0),
        "category": data.get("category", ""),
        "stock": data.get("stock", 0),
        "image_url": data.get("image_url", ""),
        "available_customizations": data.get("available_customizations", {}),
        "active": True,
        "created_at": datetime.datetime.utcnow()
    }
    res = await products_collection.insert_one(doc)
    doc["_id"] = res.inserted_id
    return _to_json(doc)

async def get_product(product_id: str):
    try:
        oid = ObjectId(product_id)
    except Exception:
        return None
    doc = await products_collection.find_one({"_id": oid})
    return _to_json(doc)

async def update_product(product_id: str, updates: dict):
    """Update a product with the given updates"""
    try:
        oid = ObjectId(product_id)
    except Exception:
        return None
    
    # Add updated_at timestamp
    updates["updated_at"] = datetime.datetime.utcnow()
    
    result = await products_collection.update_one(
        {"_id": oid},
        {"$set": updates}
    )
    
    if result.modified_count > 0:
        return await get_product(product_id)
    return None

async def delete_product(product_id: str):
    """Soft delete a product by setting active to False"""
    try:
        oid = ObjectId(product_id)
    except Exception:
        return False
    
    result = await products_collection.update_one(
        {"_id": oid},
        {"$set": {"active": False, "updated_at": datetime.datetime.utcnow()}}
    )
    
    return result.modified_count > 0
