import logging
from fastapi import APIRouter
from app.schemas.category import CategoryCreate, CategoryRead, CategoryUpdate
from app.db import SessionDep
from app.crud.category import category_crud
from app.api.validator import check_obj_exist

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/", response_model=CategoryRead)
async def create_new_category(
    new_category: CategoryCreate,
    session: SessionDep,
) -> CategoryRead:
    category = await category_crud.create(new_category, session)
    logger.debug("Создана новая категория с ID=%s", category.id)
    return category


@router.get("/{id}", response_model=CategoryRead)
async def get_category_by_id(
    id: int,
    session: SessionDep,
) -> CategoryRead:
    category = await check_obj_exist(
        id=id,
        session=session,
        crud=category_crud,
        not_found_message="Категория не найдена!",
    )
    if category:
        logger.info("Получена категория с ID=%s", id)
    else:
        logger.warning("Категория с ID=%s не найдена", id)
    return category


@router.get("/", response_model=list[CategoryRead])
async def get_all_categories(session: SessionDep) -> list[CategoryRead]:
    categories = await category_crud.get_multi(session=session)
    logger.info("Получено категорий: %d", len(categories))
    return categories


@router.put("/{id}", response_model=CategoryRead)
async def update_category(
    id: int,
    category_update: CategoryUpdate,
    session: SessionDep,
) -> CategoryRead:
    db_obj = await check_obj_exist(
        id=id,
        session=session,
        crud=category_crud,
        not_found_message="Категория не найдена!",
    )
    updated = await category_crud.update(
        db_obj=db_obj,
        obj_in=category_update,
        session=session,
    )
    logger.info("Категория с ID=%s обновлена", id)
    return updated


@router.delete("/{id}", response_model=CategoryRead)
async def delete_category(
    id: int,
    session: SessionDep,
) -> CategoryRead:
    db_obj = await check_obj_exist(
        id=id,
        session=session,
        crud=category_crud,
        not_found_message="Категория не найдена!",
    )
    deleted = await category_crud.remove(db_obj=db_obj, session=session)
    logger.info("Категория с ID=%s удалена", id)
    return deleted
