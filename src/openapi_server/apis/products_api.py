from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
from pydantic import BaseModel

from ..repos import product_repo
from ..core.deps import get_current_user, require_admin

router = APIRouter(prefix="/products", tags=["Products"])

class UpdateProductRequest(BaseModel):
    name: str = None
    description: str = None
    price: float = None
    category: str = None
    stock: int = None
    image_url: str = None

@router.get("/", dependencies=[Depends(get_current_user)])
async def list_products():
    """
    List all products (requires authentication).
    """
    return await product_repo.list_products()


@router.get("/{product_id}", dependencies=[Depends(get_current_user)])
async def get_product(product_id: str):
    """
    Get a single product by ID (requires authentication).
    """
    p = await product_repo.get_product(product_id)
    if not p:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
        )
    return p


@router.post("/", dependencies=[Depends(require_admin)])
async def create_product(payload: Dict[str, Any]):
    """
    Create a new product (Admin only).
    """
    created = await product_repo.create_product(payload)
    return created

@router.put("/{product_id}", dependencies=[Depends(require_admin)])
async def update_product(product_id: str, req: UpdateProductRequest):
    """
    Update a product (Admin only).
    """
    # Filter out None values
    updates = {k: v for k, v in req.dict().items() if v is not None}
    
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="No valid fields to update"
        )
    
    updated = await product_repo.update_product(product_id, updates)
    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
        )
    return updated

@router.delete("/{product_id}", dependencies=[Depends(require_admin)])
async def delete_product(product_id: str):
    """
    Delete a product (Admin only).
    """
    deleted = await product_repo.delete_product(product_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
        )
    return {"message": "Product deleted successfully"}
