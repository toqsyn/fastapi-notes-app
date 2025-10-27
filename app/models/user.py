from typing import List, TYPE_CHECKING
from sqlalchemy.orm import relationship, Mapped
from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable
from .base import Base

if TYPE_CHECKING:
    from .note import Note


class User(SQLAlchemyBaseUserTable[int], Base):

    __tablename__ = "users"

    notes: Mapped[List["Note"]] = relationship(
        "Note",
        back_populates="author",
        cascade="all, delete-orphan"
    )
