from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
from pydantic import BaseModel

from ..core.deps import get_current_user, require_admin
from ..repos import order_repo

router = APIRouter(prefix="/orders", tags=["Orders"])

class UpdateOrderStatusRequest(BaseModel):
    status: str

@router.get("/", dependencies=[Depends(require_admin)])
async def list_orders():
    """
    List all orders (Admin only).
    """
    orders = await order_repo.list_orders()
    return orders

@router.get("/{order_id}", dependencies=[Depends(require_admin)])
async def get_order(order_id: str):
    """
    Get a single order by ID (Admin only).
    """
    order = await order_repo.get_order(order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Order not found"
        )
    return order

@router.put("/{order_id}/status", dependencies=[Depends(require_admin)])
async def update_order_status(order_id: str, req: UpdateOrderStatusRequest):
    """
    Update order status (Admin only).
    """
    if req.status not in ("pending", "paid", "delivered", "cancelled"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Invalid status. Must be one of: pending, paid, delivered, cancelled"
        )
    
    updated = await order_repo.update_order_status(order_id, req.status)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Order not found"
        )
    return updated

@router.get("/user/{user_id}", dependencies=[Depends(get_current_user)])
async def get_user_orders(user_id: str, current_user = Depends(get_current_user)):
    """
    Get orders for a specific user (User can only see their own orders, Admin can see any user's orders).
    """
    if current_user["role"] != "admin" and current_user["id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="You can only view your own orders"
        )
    
    orders = await order_repo.get_orders_for_user(user_id)
    return orders 