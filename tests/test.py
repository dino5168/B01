import asyncio
from sqlalchemy import text
from core.database import get_db

async def test_db():
    async for db in get_db():
        result = await db.execute(text("SELECT * FROM users"))
        rows = result.mappings().all()
        print(rows)
asyncio.run(test_db())
