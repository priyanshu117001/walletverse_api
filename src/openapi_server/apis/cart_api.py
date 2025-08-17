# src/openapi_server/apis/cart_api.py
from fastapi import APIRouter, Depends, HTTPException
from ..core.deps import get_current_user
from ..repos import cart_repo

router = APIRouter(prefix="/cart", tags=["Cart"])

@router.get("/")
async def get_cart(user = Depends(get_current_user)):
    return await cart_repo.get_cart_for_user(user["id"])

@router.post("/")
async def add_item(item: dict, user = Depends(get_current_user)):
    # item expected to be { product_id, quantity, customization }
    return await cart_repo.add_item_to_cart(user["id"], item)
