from fastapi import APIRouter, Depends
from app.api import category_router, user_router, status_router, note_router
from app.views import router as views_routers
from app.core.user import fastapi_users, auth_backend, current_superuser
from app.models import User
from app.schemas.user import UserRead, UserCreate, UserUpdate  # твои Pydantic схемы


import logging
logger = logging.getLogger(__name__)

main_router = APIRouter()

# === Custom views ===
main_router.include_router(views_routers)

# === FastAPI-Users auth system ===
main_router.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth",
    tags=["auth"],
)

main_router.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["auth"],
)

main_router.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["users"],
)

# === Your domain-specific routers ===
logger.debug("Подключение роутера: categories")
main_router.include_router(
    category_router,
    prefix="/categories",
    tags=['Categories'],
    dependencies=[Depends(current_superuser)],
)

logger.debug("Подключение роутера: users")
main_router.include_router(user_router)

logger.debug("Подключение роутера: statuses")
main_router.include_router(
    status_router,
    prefix="/statuses",
    tags=['Statuses'],
    dependencies=[Depends(current_superuser)],
)

# Если нужен note_router без UI
main_router.include_router(
    note_router,
    prefix='/notes',
    tags=['Notes'],
)

@main_router.on_event("startup")
async def log_users_module_start():
    logger.info("Маршруты для пользователей и аутентификации подключены")
