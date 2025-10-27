from broadcaster import Broadcast
from app.core.config import settings

broadcast = Broadcast(settings.REDIS_LINK)