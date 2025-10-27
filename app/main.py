import logging
from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.core.config import settings
from app.routes.router import main_router
from app.admin.admin import init_admin
from app.core.limiter import limiter, rate_limit_middleware
from app.core.logging_config import setup_logging
from app.core.middleware import log_request
from app.views import router as view_router
from app.services.broadcaster_service import broadcast
from app.services.redis_service import redis_client

# Initialize logging before app
setup_logging()
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(title=settings.APP_TITLE)

app.mount("/static", StaticFiles(directory="app/static"), name="static")



# Middleware
app.add_middleware(SessionMiddleware, secret_key="supersecret")
app.middleware("http")(rate_limit_middleware)
app.middleware("http")(log_request)

# Admin panel init on startup
@app.on_event("startup")
async def startup_event() -> None:
    logger.info("Application startup initiated")
    await init_admin(app)
    logger.info("Admin initialized successfully")
    await broadcast.connect()

# Shutdown logging
@app.on_event("shutdown")
async def shutdown_event() -> None:
    logger.info("Application shutdown")
    await broadcast.disconnect()
    await redis_client.close()
        
# Rate limiter
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Routers
app.include_router(main_router)
app.include_router(view_router)




# # /app/main.py

# from fastapi import FastAPI, Request
# from starlette.middleware.sessions import SessionMiddleware
# from slowapi import _rate_limit_exceeded_handler
# from slowapi.errors import RateLimitExceeded
# from .core.config import settings
# from app.router import main_router
# from app.admin.admin import init_admin
# from app.core.limiter import limiter, rate_limit_middleware
# from app.core.loggin_config import setup_logging
# import logging

# # Initialize FastAPI app
# app = FastAPI(title=settings.APP_TITLE)
# setup_logging()

# logger = logging.getLogger(__name__)

# @app.middleware('http')
# async def log_request(request: Request, call_next):
#     logger.info(f'Входящий запрос {request.method} | {request.url}')
#     response = await call_next(request)
#     logging.info(f'Статус ответа: {response.status_code}')
#     return response

# app.add_middleware(SessionMiddleware, secret_key="supersecret")

# # The admin initialization will now run as a startup event
# @app.on_event("startup")
# async def startup_event():
#     await init_admin(app)

# app.state.limiter = limiter
# app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# app.middleware("http")(rate_limit_middleware)

# app.include_router(main_router)