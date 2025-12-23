from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from src.config import settings
from sqlalchemy import text
import asyncio

engine = create_async_engine(settings.DB_URL)

async def func():
    async with engine.begin() as conn:
        res = await conn.execute(text("SELECT version()"))
        print(res.fetchall())
        

asyncio.run(func())