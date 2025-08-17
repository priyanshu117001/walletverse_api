# src/openapi_server/repos/user_repo.py
from typing import Optional
from bson import ObjectId
from ..db.mongodb import users_collection
from ..core.security import get_password_hash
import datetime

def _to_json(doc):
    if not doc:
        return None
    doc["id"] = str(doc["_id"])
    doc.pop("_id", None)
    return doc

async def create_user(email: str, password: str, username: str = None, role: str = "user"):
    """
    Create user with given role (default 'user').
    NOTE: In normal flow, registration should not allow setting role to 'admin'.
    """
    hashed = get_password_hash(password)
    user = {
        "email": email,
        "password_hash": hashed,
        "username": username or "",
        "role": role,
        "created_at": datetime.datetime.utcnow()
    }
    res = await users_collection.insert_one(user)
    user["_id"] = res.inserted_id
    return _to_json(user)

async def get_user_by_email(email: str) -> Optional[dict]:
    doc = await users_collection.find_one({"email": email})
    return _to_json(doc)

async def get_user_by_id(user_id: str) -> Optional[dict]:
    try:
        oid = ObjectId(user_id)
    except Exception:
        return None
    doc = await users_collection.find_one({"_id": oid})
    return _to_json(doc)

async def get_user(user_id: str) -> Optional[dict]:
    """Alias for get_user_by_id for consistency"""
    return await get_user_by_id(user_id)

async def list_users(limit: int = 50):
    cursor = users_collection.find().limit(limit)
    users = []
    async for doc in cursor:
        users.append(_to_json(doc))
    return users

async def update_user_role(user_id: str, role: str) -> Optional[dict]:
    try:
        oid = ObjectId(user_id)
    except Exception:
        return None
    await users_collection.update_one({"_id": oid}, {"$set": {"role": role}})
    doc = await users_collection.find_one({"_id": oid})
    return _to_json(doc)

async def delete_user(user_id: str) -> bool:
    """Delete a user by ID"""
    try:
        oid = ObjectId(user_id)
    except Exception:
        return False
    
    result = await users_collection.delete_one({"_id": oid})
    return result.deleted_count > 0
