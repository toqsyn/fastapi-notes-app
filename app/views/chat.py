from fastapi import APIRouter, Request, WebSocket
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.core.config import settings
from app.services.redis_service import redis_client
from app.services.broadcaster_service import broadcast
import anyio

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get('/chat', response_class=HTMLResponse)
async def chat(request: Request):
    return templates.TemplateResponse('chat.html', {'request': request})

@router.websocket('/ws', name="chatroom_ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    history = await redis_client.lrange(settings.CHAT_HISTORY_KEY, 0, settings.MAX_HISTORY - 1)
    for msg in reversed(history):
        await websocket.send_text(msg)

    async def receiver():
        async for message in websocket.iter_text():
            await redis_client.lpush(settings.CHAT_HISTORY_KEY, message)
            await redis_client.ltrim(settings.CHAT_HISTORY_KEY, 0, settings.MAX_HISTORY - 1)
            await broadcast.publish(channel='chatroom', message=message)

    async def sender():
        async with broadcast.subscribe(channel='chatroom') as subscriber:
            async for event in subscriber:
                await websocket.send_text(event.message)


    async with anyio.create_task_group() as tg:
        tg.start_soon(sender)
        tg.start_soon(receiver)