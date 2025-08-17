from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi

from .apis import auth_api, users_api, products_api, cart_api, customizations_api, orders_api
from .repos import customization_repo, order_repo

app = FastAPI(title="WalletVerse API")

# CORS - adjust origins to your frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth_api.router)
app.include_router(users_api.router)
app.include_router(products_api.router)
app.include_router(cart_api.router)
app.include_router(customizations_api.router)
app.include_router(orders_api.router)

@app.on_event("startup")
async def startup_event():
    # seed defaults
    try:
        await customization_repo.seed_defaults()
        await order_repo.seed_defaults()
    except Exception:
        pass

@app.get("/")
async def root():
    return {"status": "ok"}


# ---------------------------
# ✅ Custom OpenAPI schema with JWT Bearer support
# ---------------------------
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="WalletVerse API",
        version="1.0.0",
        description="API for customizable wallet store",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }
    # Apply security globally (so all endpoints need JWT unless explicitly opened)
    openapi_schema["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi
