import logging
from fastapi import APIRouter
from app.schemas.status import StatusCreate, StatusRead, StatusUpdate
from app.db import SessionDep
from app.crud.status import status_crud
from app.api.validator import check_obj_exist

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/", response_model=StatusRead)
async def create_new_status(
    new_status: StatusCreate,
    session: SessionDep,
) -> StatusRead:
    status = await status_crud.create(new_status, session)
    logger.info("Создан новый статус с ID=%s", status.id)
    return status


@router.get("/{id}", response_model=StatusRead)
async def get_status_by_id(
    id: int,
    session: SessionDep,
) -> StatusRead:
    status = await check_obj_exist(
        id=id,
        session=session,
        crud=status_crud,
        not_found_message="Статус не найден!",
    )
    logger.info("Получен статус с ID=%s", id)
    return status


@router.get("/", response_model=list[StatusRead])
async def get_all_statuses(session: SessionDep) -> list[StatusRead]:
    statuses = await status_crud.get_multi(session=session)
    logger.info("Получены все статусы (%d шт.)", len(statuses))
    return statuses


@router.put("/{id}", response_model=StatusRead)
async def update_status(
    id: int,
    status_update: StatusUpdate,
    session: SessionDep,
) -> StatusRead:
    db_obj = await check_obj_exist(
        id=id,
        session=session,
        crud=status_crud,
        not_found_message="Статус не найден!",
    )
    updated = await status_crud.update(
        db_obj=db_obj,
        obj_in=status_update,
        session=session,
    )
    logger.info("Обновлён статус с ID=%s", id)
    return updated


@router.delete("/{id}", response_model=StatusRead)
async def delete_status(
    id: int,
    session: SessionDep,
) -> StatusRead:
    db_obj = await check_obj_exist(
        id=id,
        session=session,
        crud=status_crud,
        not_found_message="Статус не найден!",
    )
    deleted = await status_crud.remove(db_obj=db_obj, session=session)
    logger.info("Удалён статус с ID=%s", id)
    return deleted
