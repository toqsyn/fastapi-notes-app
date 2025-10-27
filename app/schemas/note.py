from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class NoteBase(BaseModel):
    title: str = Field(..., max_length=50, description="Название заметки")
    content: str = Field(..., max_length=1000, description="Содержание заметки")
    category_id: int | None = Field(None, description="ID категории")
    status_id: int | None = Field(None, description="ID статуса")


class NoteCreate(NoteBase):
    pass


class NoteUpdate(NoteBase):
    title: str | None = Field(None, max_length=50, description="Название заметки")
    content: str | None = Field(None, max_length=1000, description="Содержание заметки")
    category_id: int | None = Field(None, description="ID категории")
    status_id: int | None = Field(None, description="ID статуса")


class NoteRead(NoteBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
