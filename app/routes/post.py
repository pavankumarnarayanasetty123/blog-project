from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.post import PostCreate, PostUpdate
from app.database import get_db
from app.models.post import Post
from app.models.category import Category
from app.schemas.post import PostCreate
from app.auth.dependencies import get_current_user

router = APIRouter()
@router.post("/")
def create_post(
    post: PostCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    category = db.query(Category).filter(
        Category.id == post.category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    new_post = Post(
        title=post.title,
        content=post.content,
        category_id=post.category_id
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post
@router.get("/")
def get_posts(
    db: Session = Depends(get_db)
):
    return db.query(Post).all()
@router.get("/{post_id}")
def get_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return post
@router.put("/{post_id}")
def update_post(
    post_id: int,
    post_data: PostUpdate,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    category = db.query(Category).filter(
        Category.id == post_data.category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    post.title = post_data.title
    post.content = post_data.content
    post.category_id = post_data.category_id

    db.commit()
    db.refresh(post)

    return post
@router.delete("/{post_id}")
def delete_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    db.delete(post)
    db.commit()

    return {
        "message": "Post deleted successfully"
    }