from app.models.category import Category
from .base import CRUDBase

class CRUDCategory(CRUDBase):
    pass

category_crud = CRUDCategory(Category)
