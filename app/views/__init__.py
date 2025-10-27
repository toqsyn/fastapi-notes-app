from fastapi import APIRouter
from .home import router as home_router
from .login import router as login_router
from .notes import router as notes_router
from .profile import router as profile_router
from .chat import router as chat_router 

router = APIRouter()
router.include_router(home_router)
router.include_router(login_router)
router.include_router(notes_router)
router.include_router(profile_router)
router.include_router(chat_router)

