from sqlalchemy import Column, Integer, String, Float, JSON
from src.config.db.database import Base

class PlayerORM(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, nullable=False)
    elo = Column(Integer, nullable=False)
    age_range = Column(JSON, nullable=False)
    gender_preference = Column(String, nullable=False)
    location = Column(JSON, nullable=False)
    time_slots = Column(JSON, nullable=False)
    required_slots = Column(Integer, nullable=False)
