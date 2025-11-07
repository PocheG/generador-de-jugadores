from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base


"Claramente cambiar Poche123 por contraseña y Players por el nombre la base de datos"
DATABASE_URL = "postgresql+asyncpg://postgres:Poche123@localhost:5432/Players"


engine = create_async_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()