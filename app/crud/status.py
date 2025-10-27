from app.models.status import Status
from .base import CRUDBase

class CRUDStatus(CRUDBase):
    pass

status_crud = CRUDStatus(Status)