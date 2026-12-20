from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from skill_hunter_py.config import settings

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skill_hunter_py.models.base_entity import BaseEntity

class Base(DeclarativeBase):
    pass

class SkillHunterSession(Session):
    def active_query[T:Base](self, model: type[T]):
        return select(model).where(model.deleted_at.is_(None))

    def get_by_id[T:BaseEntity](
            self, model:type[T], id: int
    ) -> T | None:
        statement = select(model).where(
            model.id == id,
            model.deleted_at.is_(None)
        )

        return self.scalars(statement).one_or_none()

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    class_=SkillHunterSession,
)

def get_db() -> Generator[SkillHunterSession, None, None]:
    with SessionLocal() as session:
        yield session

DbSession = Annotated[SkillHunterSession, Depends(get_db)]