from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class CategoryBase(BaseModel):
    
    name: str = Field(
        ..., min_length=2, max_length=30, description="Название категории"
    )
    description: str | None = Field(
        None, min_length=3, max_length=200, description="Описание категории"
    )


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    name: str | None = None
    description: str | None = None


class CategoryRead(CategoryBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
