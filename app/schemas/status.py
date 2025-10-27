from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class StatusBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=30, description="Название статуса")
    description: str | None = Field(None, min_length=3, max_length=200, description="Описание статуса")


class StatusCreate(StatusBase):
    pass


class StatusUpdate(StatusBase):
    name: str | None = None
    description: str | None = None


class StatusRead(StatusBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
