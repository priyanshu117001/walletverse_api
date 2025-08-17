# src/openapi_server/repos/cart_repo.py
from ..db.mongodb import carts_collection
from bson import ObjectId
import datetime

def _to_json(doc):
    if not doc:
        return {"items": []}
    doc["id"] = str(doc["_id"])
    doc.pop("_id", None)
    return doc

async def get_cart_for_user(user_id: str):
    doc = await carts_collection.find_one({"user_id": user_id})
    return _to_json(doc)

async def add_item_to_cart(user_id: str, item: dict):
    # item = { product_id, quantity, customization }
    cart = await carts_collection.find_one({"user_id": user_id})
    if not cart:
        cart_doc = {"user_id": user_id, "items": [item], "updated_at": datetime.datetime.utcnow()}
        res = await carts_collection.insert_one(cart_doc)
        cart_doc["_id"] = res.inserted_id
        return _to_json(cart_doc)
    # append item
    await carts_collection.update_one({"user_id": user_id}, {"$push": {"items": item}, "$set": {"updated_at": datetime.datetime.utcnow()}})
    cart = await carts_collection.find_one({"user_id": user_id})
    return _to_json(cart)

async def remove_item(user_id: str, index: int):
    cart = await carts_collection.find_one({"user_id": user_id})
    if not cart:
        return {"items": []}
    items = cart.get("items", [])
    if index < 0 or index >= len(items):
        return _to_json(cart)
    # remove by index
    items.pop(index)
    await carts_collection.update_one({"user_id": user_id}, {"$set": {"items": items, "updated_at": datetime.datetime.utcnow()}})
    cart = await carts_collection.find_one({"user_id": user_id})
    return _to_json(cart)
