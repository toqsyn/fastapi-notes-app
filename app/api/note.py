import logging
from fastapi import APIRouter, HTTPException
from app.schemas.note import NoteCreate, NoteRead, NoteUpdate
from app.db import SessionDep
from app.crud.note import note_crud
from app.crud.category import category_crud
from app.api.validator import check_obj_exist
from app.core.user import UserDep

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/", response_model=NoteRead)
async def create_new_note(
    new_note: NoteCreate,
    session: SessionDep,
    user: UserDep,
) -> NoteRead:
    if new_note.category_id is not None:
        await check_obj_exist(
            id=new_note.category_id,
            session=session,
            crud=category_crud,
            not_found_message="Указанная категория не найдена!"
        )

    note_data = new_note.model_dump()
    note_data["user_id"] = user.id
    note = await note_crud.create(obj_in=note_data, session=session)

    logger.info("Пользователь %s создал новую заметку с ID=%s", user.id, note.id)
    return note


@router.get("/{id}", response_model=NoteRead)
async def get_note_by_id(
    id: int,
    session: SessionDep,
    user: UserDep,
) -> NoteRead:
    note = await check_obj_exist(
        id=id,
        session=session,
        crud=note_crud,
        not_found_message="Заметка не найдена!",
    )
    if not user.is_superuser and note.user_id != user.id:
        logger.warning("Пользователь %s пытался получить чужую заметку ID=%s", user.id, id)
        raise HTTPException(
            status_code=403,
            detail="Нет доступа к этой заметке",
        )

    logger.info("Пользователь %s получил заметку ID=%s", user.id, id)
    return note


@router.get("/", response_model=list[NoteRead])
async def get_all_notes(
    session: SessionDep,
    user: UserDep,
) -> list[NoteRead]:
    if user.is_superuser:
        notes = await note_crud.get_multi(session=session)
        logger.info("Администратор %s получил все заметки (%d шт.)", user.id, len(notes))
        return notes

    notes = await note_crud.get_multi_by_user(session=session, user_id=user.id)
    logger.info("Пользователь %s получил свои заметки (%d шт.)", user.id, len(notes))
    return notes


@router.put("/{id}", response_model=NoteRead)
async def update_note(
    id: int,
    note_update: NoteUpdate,
    session: SessionDep,
    user: UserDep,
) -> NoteRead:
    db_obj = await check_obj_exist(
        id=id,
        session=session,
        crud=note_crud,
        not_found_message="Заметка не найдена!",
    )
    if not user.is_superuser and db_obj.user_id != user.id:
        logger.warning("Пользователь %s пытался обновить чужую заметку ID=%s", user.id, id)
        raise HTTPException(
            status_code=403,
            detail="Нет доступа к этой заметке",
        )

    if note_update.category_id is not None:
        await check_obj_exist(
            id=note_update.category_id,
            session=session,
            crud=category_crud,
            not_found_message="Указанная категория не найдена!"
        )

    updated = await note_crud.update(db_obj=db_obj, obj_in=note_update, session=session)
    logger.info("Пользователь %s обновил заметку ID=%s", user.id, id)
    return updated


@router.delete("/{id}", response_model=NoteRead)
async def delete_note(
    id: int,
    session: SessionDep,
    user: UserDep,
) -> NoteRead:
    db_obj = await check_obj_exist(
        id=id,
        session=session,
        crud=note_crud,
        not_found_message="Заметка не найдена!",
    )
    if not user.is_superuser and db_obj.user_id != user.id:
        logger.warning("Пользователь %s пытался удалить чужую заметку ID=%s", user.id, id)
        raise HTTPException(
            status_code=403,
            detail="Нет доступа к этой заметке",
        )

    deleted = await note_crud.remove(db_obj=db_obj, session=session)
    logger.info("Пользователь %s удалил заметку ID=%s", user.id, id)
    return deleted
