# src/openapi_server/apis/customizations_api.py
from fastapi import APIRouter, Depends, HTTPException, status
from ..repos import customization_repo
from ..core.deps import require_admin
from pydantic import BaseModel

router = APIRouter(prefix="/customizations", tags=["Customizations"])

class CreateCustomizationRequest(BaseModel):
    category: str
    name: str

@router.get("/")
async def list_customizations():
    """List all customization options"""
    return await customization_repo.list_customizations()

@router.post("/", dependencies=[Depends(require_admin)])
async def create_customization(req: CreateCustomizationRequest):
    """Create a new customization option (Admin only)"""
    if req.category not in ["color", "design", "leather", "charm"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid category. Must be one of: color, design, leather, charm"
        )
    
    created = await customization_repo.create_customization(req.dict())
    return created

@router.delete("/{customization_id}", dependencies=[Depends(require_admin)])
async def delete_customization(customization_id: str):
    """Delete a customization option (Admin only)"""
    deleted = await customization_repo.delete_customization(customization_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customization not found"
        )
    return {"message": "Customization deleted successfully"}
