from .base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from typing import Optional, List, TYPE_CHECKING

if TYPE_CHECKING:
    from .note import Note


class Category(Base):

    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    description: Mapped[Optional[str]] = mapped_column(String(150))

    notes: Mapped[List["Note"]] = relationship(
        "Note", back_populates="category"
    )

    def __repr__(self) -> str:
        return f"<Category id={self.id}, name={self.name!r}>"

    def __str__(self) -> str:
        return self.name
