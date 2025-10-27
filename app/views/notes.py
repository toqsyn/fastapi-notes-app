from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.db import SessionDep
from app.crud.note import note_crud
from app.core.user import UserDep  # dependency with CookieTransport
from app.models import Note

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/notes", tags=["templates"])
async def get_user_notes_page(
    request: Request,
    db: SessionDep,
    user: UserDep,  # resolved automatically from cookie
):
    """
    Serves the notes page for an authenticated user.
    """
    if not user:
        # not logged in -> redirect to login page
        return RedirectResponse(url="/auth/login")

    notes = await note_crud.get_multi_by_user(session=db, user_id=user.id)

    return templates.TemplateResponse(
        "notes_list.html",
        {
            "request": request,
            "user": user,
            "notes": notes,
        },
    )
