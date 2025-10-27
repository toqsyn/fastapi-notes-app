from .base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text, ForeignKey, Integer
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .status import Status
    from .category import Category
    from .user import User


class Note(Base):

    title: Mapped[str] = mapped_column(String(50), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)

    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    status_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("statuses.id", ondelete="RESTRICT"), nullable=False
    )
    category_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("categories.id", ondelete="SET NULL"), nullable=True
    )

    status: Mapped["Status"] = relationship("Status", back_populates="notes")
    category: Mapped[Optional["Category"]] = relationship("Category", back_populates="notes")
    author: Mapped["User"] = relationship("User", back_populates="notes")

    def __repr__(self) -> str:
        return f"<Note id={self.id}, title={self.title!r}, user_id={self.user_id}>"

    def __str__(self) -> str:
        return f"Note {self.title}"
