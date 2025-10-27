import logging
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from typing import Annotated
from app.core.config import settings
from fastapi import Depends

logger = logging.getLogger(__name__)

# движок
engine = create_async_engine(settings.DATABASE_URL, echo=False)

# фабрика сессий
async_session = async_sessionmaker(engine, expire_on_commit=False)


async def get_session():
    logger.debug("Создание новой сессии базы данных")
    try:
        async with async_session() as session:
            yield session
    except Exception as e:
        logger.error(f"Ошибка работы сессии БД: {e}")
        raise
    finally:
        logger.debug("Закрытие сессии базы данных")


SessionDep = Annotated[AsyncSession, Depends(get_session)]




# import asyncio
# import aiohttp
# from datetime import datetime

# async def task(index):
#     async with aiohttp.ClientSession() as session:
#         response = await session.get('https://python.org')
#         html = await response.text()
#     print(html[:15])
#     print(f'Операция {index} завершена.')

# async def async_execute():
#     tasks = [asyncio.ensure_future(task(i)) for i in range(1, 11)]
#     print(type(tasks))
#     await asyncio.wait(tasks)

# if __name__ == '__main__':
#     print('Старт многопоточного запуска:')
#     start = datetime.now()
#     asyncio.run(async_execute())
#     print('Завершено за:', datetime.now() - start)
