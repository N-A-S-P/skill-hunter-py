from typing import Annotated
from collections.abc import Generator
from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from skill_hunter_py.database import engine
from skill_hunter_py.models.base_entity import BaseEntity
from skill_hunter_py.models.company import Address, Company


class DbSet[T: BaseEntity]:
    def __init__(self, session: Session, model: type[T]):
        self.session = session
        self.model = model

    def query(self):
        return select(self.model).where(
            self.model.deleted_at.is_(None)
        )

    def get_all(self):
        return self.session.scalars(self.query()).all()

    def get_by_id(self, id: int) -> T | None:
        statement = self.query().where(self.model.id == id)
        return self.session.scalars(statement).one_or_none()

    def add(self, entity: T) -> None:
        self.session.add(entity)


class SkillHunterSession(Session):
    @property
    def companies(self) -> DbSet[Company]:
        return DbSet(self, Company)

    @property
    def addresses(self) -> DbSet[Address]:
        return DbSet(self, Address)


SessionLocal = sessionmaker(
    bind=engine,
    class_=SkillHunterSession,
)

def get_db() -> Generator[SkillHunterSession, None, None]:
    with SessionLocal() as session:
        yield session

DbSession = Annotated[SkillHunterSession, Depends(get_db)]