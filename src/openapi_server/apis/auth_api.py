# src/openapi_server/apis/auth_api.py
from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr
from ..repos import user_repo
from ..core import security

router = APIRouter(prefix="/auth", tags=["Auth"])

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    username: str | None = None

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(req: RegisterRequest):
    existing = await user_repo.get_user_by_email(req.email)
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")
    user = await user_repo.create_user(req.email, req.password, username=req.username, role="user")
    return {"id": user["id"], "email": user["email"], "username": user.get("username")}


@router.post("/login")
async def login(req: LoginRequest):
    user = await user_repo.get_user_by_email(req.email)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    # user document stored password under "password_hash"
    from ..core.security import verify_password
    if not verify_password(req.password, user["password_hash"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    # include role in token
    token = security.create_access_token(subject=user["id"], role=user.get("role", "user"))
    return {"access_token": token, "token_type": "bearer"}
