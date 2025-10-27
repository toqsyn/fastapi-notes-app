from fastapi import APIRouter, Request, Response, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from app.core.user import User, fastapi_users

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


# Опциональный текущий пользователь
async def get_current_user(
    user: User = Depends(fastapi_users.current_user(optional=True))
):
    return user


@router.get("/", response_class=HTMLResponse)
async def home(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(
        "home.html", {"request": request, "title": "Home", "user": user}
    )


# Логаут (чистим куку и редиректим на главную)
@router.get("/logout")
async def logout(response: Response):
    response.delete_cookie("notes_auth")  # имя куки = то, что у тебя в cookie_transport
    return RedirectResponse(url="/", status_code=302)
