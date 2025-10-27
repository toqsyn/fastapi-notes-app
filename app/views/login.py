from errno import errorcode
from fastapi import APIRouter, Request, Form, Response, exceptions
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
import httpx

from app.api import status

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

API_LOGIN_URL = "http://localhost:8002/auth/login"  # FastAPI-Users cookie login endpoint
API_LOGOUT_URL = "http://localhost:8002/auth/logout"  # FastAPI-Users cookie logout endpoint


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@router.post("/login")
async def login(request: Request, email: str = Form(...), password: str = Form(...)):
    async with httpx.AsyncClient(follow_redirects=True) as client:
        response = await client.post(
            API_LOGIN_URL,
            data={"username": email, "password": password},  # ✅ fastapi-users ждёт username   
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

    if response.status_code == 204:
        redirect = RedirectResponse(url="/", status_code=303)

        # Переносим куки из ответа fastapi-users в RedirectResponse
        for cookie in response.cookies.jar:
            redirect.set_cookie(
                key=cookie.name,
                value=cookie.value,
                httponly=cookie.has_nonstandard_attr("httponly") or True,
                samesite="lax",
                max_age=cookie["Max-Age"] if "Max-Age" in cookie._rest else None,
            )

        return redirect

    return templates.TemplateResponse(
        "login.html",
        {"request": request, "error": "Invalid email or password"},
        status_code=401,
    )

@router.post("/logout")
async def custom_logout(request: Request):
    # Forward cookies to fastapi-users /auth/logout
    async with httpx.AsyncClient() as client:
        await client.post(API_LOGOUT_URL, cookies=request.cookies)

    # Redirect to home
    redirect = RedirectResponse(url="/", status_code=303)

    # Delete cookies from client side
    for cookie in request.cookies.keys():
        redirect.delete_cookie(cookie)

    return redirect

# @router.get("/logout")
# async def logout(request: Request):
#     # Берём куки из запроса
#     cookies = request.cookies

#     async with httpx.AsyncClient(follow_redirects=True, cookies=cookies) as client:
#         await client.post(API_LOGOUT_URL)

#     redirect = RedirectResponse(url="/", status_code=303)

#     # Чистим свои куки (access_token, refresh_token и т.п.)
#     # for cookie_name in list(request.cookies.keys()):
#     #     redirect.delete_cookie(cookie_name)

    # return redirect

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    cookie_value = request.session.get("notes_auth")
    return templates.TemplateResponse("home.html", {"request": request, "token": cookie_value})
