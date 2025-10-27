from app.models.note import Note
from .base import CRUDBase

class CRUDNote(CRUDBase):
    pass


note_crud = CRUDNote(Note)