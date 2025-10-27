from http import HTTPStatus

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Any


async def check_obj_exist(
    id: int,
    session: AsyncSession,
    crud: Any,
    not_found_message: str = "Объект не найден!",
):
    obj = await crud.get(id, session)
    if obj is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail=not_found_message,
        )
    return obj
