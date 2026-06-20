from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.post import router as post_router
from app.database import Base, engine

from app.models.user import User
from app.models.category import Category
from app.models.post import Post

from app.routes.category import router as category_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(
    category_router,
    prefix="/categories",
    tags=["Categories"]
)

app.include_router(
    post_router,
    prefix="/posts",
    tags=["Posts"]
)
app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)
@app.get("/")
def home():
    return {
        "message": "Blog API Running Successfully"
    }