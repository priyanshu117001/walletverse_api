# src/openapi_server/apis/users_api.py
from fastapi import APIRouter, Depends, HTTPException, status
from ..core.deps import get_current_user, require_admin
from ..repos import user_repo, order_repo
from pydantic import BaseModel

router = APIRouter(prefix="/users", tags=["Users"])

class UpdateRoleRequest(BaseModel):
    role: str

@router.get("/me")
async def me(user = Depends(get_current_user)):
    return {"id": user["id"], "email": user["email"], "username": user.get("username"), "role": user.get("role")}

@router.get("/", dependencies=[Depends(require_admin)])
async def list_users():
    """List all users with their order statistics (Admin only)"""
    users = await user_repo.list_users()
    
    # Enhance users with order statistics
    enhanced_users = []
    for user in users:
        user_orders = await order_repo.get_orders_for_user(user["id"])
        total_spent = sum(order["total_amount"] for order in user_orders if order["status"] == "delivered")
        order_count = len(user_orders)
        
        enhanced_users.append({
            **user,
            "total_spent": total_spent,
            "order_count": order_count
        })
    
    return enhanced_users

@router.put("/{user_id}/role", dependencies=[Depends(require_admin)])
async def update_role(user_id: str, req: UpdateRoleRequest):
    if req.role not in ("user", "admin"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid role")
    updated = await user_repo.update_user_role(user_id, req.role)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return updated

@router.delete("/{user_id}", dependencies=[Depends(require_admin)])
async def delete_user(user_id: str):
    """Delete a user (Admin only)"""
    # Check if user exists and is not an admin
    user = await user_repo.get_user(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    if user.get("role") == "admin":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Cannot delete admin users"
        )
    
    deleted = await user_repo.delete_user(user_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to delete user")
    
    return {"message": "User deleted successfully"}
