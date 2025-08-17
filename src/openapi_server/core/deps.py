# src/openapi_server/core/deps.py
from fastapi import Depends, HTTPException, Header, status
from typing import Optional, Dict, Any
from jose import JWTError
from ..core import security
from ..repos import user_repo

async def _extract_token(authorization: Optional[str]) -> str:
    """
    Accepts header value like "Bearer <token>" and returns the token string.
    """
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing Authorization header")
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Authorization header")
    return parts[1]


async def get_current_user(authorization: Optional[str] = Header(None)) -> Dict[str, Any]:
    """
    Dependency that returns the current user dict from DB (includes role).
    """
    token = await _extract_token(authorization)
    try:
        payload = security.decode_access_token(token)
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token missing subject")
        user = await user_repo.get_user_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
        return user
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token invalid")


async def require_admin(current_user: dict = Depends(get_current_user)) -> dict:
    """
    Dependency that requires the current user to be an admin.
    """
    role = current_user.get("role")
    if role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin privileges required")
    return current_user
