# src/openapi_server/repos/order_repo.py
from ..db.mongodb import orders_collection
import datetime

def _to_json(doc):
    if not doc:
        return None
    doc["id"] = str(doc["_id"])
    doc.pop("_id", None)
    return doc

async def list_orders():
    """List all orders"""
    cursor = orders_collection.find().sort("created_at", -1)
    out = []
    async for d in cursor:
        out.append(_to_json(d))
    return out

async def get_order(order_id: str):
    """Get a single order by ID"""
    from bson import ObjectId
    try:
        doc = await orders_collection.find_one({"_id": ObjectId(order_id)})
        return _to_json(doc)
    except:
        return None

async def update_order_status(order_id: str, status: str):
    """Update order status"""
    from bson import ObjectId
    try:
        result = await orders_collection.update_one(
            {"_id": ObjectId(order_id)},
            {"$set": {"status": status, "updated_at": datetime.datetime.utcnow()}}
        )
        if result.modified_count > 0:
            return await get_order(order_id)
        return None
    except:
        return None

async def get_orders_for_user(user_id: str):
    """Get all orders for a specific user"""
    cursor = orders_collection.find({"user_id": user_id}).sort("created_at", -1)
    out = []
    async for d in cursor:
        out.append(_to_json(d))
    return out

async def create_order(order_data: dict):
    """Create a new order"""
    order_data["created_at"] = datetime.datetime.utcnow()
    order_data["updated_at"] = datetime.datetime.utcnow()
    result = await orders_collection.insert_one(order_data)
    order_data["_id"] = result.inserted_id
    return _to_json(order_data)

async def seed_defaults():
    """Seed default orders for development"""
    count = await orders_collection.count_documents({})
    if count == 0:
        default_orders = [
            {
                "user_id": "1",
                "user_email": "user@example.com",
                "status": "pending",
                "total_amount": 49.99,
                "created_at": datetime.datetime.utcnow(),
                "updated_at": datetime.datetime.utcnow(),
                "items": [
                    {
                        "product_id": "1",
                        "product_name": "Classic Leather Wallet",
                        "quantity": 1,
                        "customization": {
                            "name_on_wallet": "John Doe",
                            "color": "Black",
                            "design": "Classic",
                            "leather_type": "Full-grain",
                            "charm": "Star",
                            "gift": True
                        }
                    }
                ]
            }
        ]
        await orders_collection.insert_many(default_orders) 