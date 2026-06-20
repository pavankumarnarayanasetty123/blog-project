from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    content = Column(String, nullable=False)

    category_id = Column(
        Integer,
        ForeignKey("categories.id")
    )