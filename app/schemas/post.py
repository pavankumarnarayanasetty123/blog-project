from pydantic import BaseModel

class PostCreate(BaseModel):
    title: str
    content: str
    category_id: int


class PostUpdate(BaseModel):
    title: str
    content: str
    category_id: int