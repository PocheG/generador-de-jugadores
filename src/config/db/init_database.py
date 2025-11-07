import asyncio
from src.config.db.database import engine, Base
from src.players.models.orm.player_orm import PlayerORM

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Tablas creadas correctamente")

if __name__ == "__main__":
    asyncio.run(init_db())