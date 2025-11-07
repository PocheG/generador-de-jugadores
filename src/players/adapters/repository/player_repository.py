from sqlalchemy.future import select
from src.config.db.database import SessionLocal
from src.players.models.orm.player_orm import PlayerORM

class PlayerRepository:
    async def save_players(self, players: list[dict]):
        async with SessionLocal() as session:
            session.add_all([PlayerORM(**player) for player in players])
            await session.commit()

    async def get_all_players(self):
        async with SessionLocal() as session:
            result = await session.execute(select(PlayerORM))
            return result.scalars().all()
        return self.players
    