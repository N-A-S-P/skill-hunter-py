from __future__ import annotations
from typing import Annotated
from collections.abc import Generator, Sequence
from fastapi import Depends
from sqlalchemy import create_engine, func, select, Select
from sqlalchemy.orm import Session, sessionmaker

from skill_hunter_py.config import settings

from skill_hunter_py.models.base_entity import BaseEntity
from skill_hunter_py.models.company import Address, Company
from skill_hunter_py.models.engagement import Engagement

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)

class DbSet[T: BaseEntity]:
    def __init__(self, session: SkillHunterSession, model: type[T]):
        self.session = session
        self.model = model

    def query(self):
        return select(self.model).where(
            self.model.deleted_at.is_(None)
        )

    def count(self, *filters) -> int:
        stmt = (self.query()
                .where(*filters)
                .with_only_columns(func.count(self.model.id)))

        return self.session.execute(stmt).scalar_one()

    def get_all(self,
                *filters,
                order_by: Sequence = (),
                offset: int = 0,
                limit: int | None = None) -> Sequence[T]:
        stmt = (
            self.query().where(*filters)
            .order_by(*order_by, self.model.id.asc())
            .offset(offset)
            .limit(limit)
        )
        return self.session.fetch_all(stmt)

    def get_by_id(self, id: int, *options) -> T | None:
        statement = self.query().where(self.model.id == id).options(*options)
        return self.session.fetch_one(statement)

    def add(self, entity: T) -> None:
        self.session.add(entity)


class SkillHunterSession(Session):
    @property
    def companies(self) -> DbSet[Company]:
        return DbSet(self, Company)

    @property
    def addresses(self) -> DbSet[Address]:
        return DbSet(self, Address)

    def fetch_all[T: BaseEntity](self, statement: Select[tuple[T]]) -> Sequence[T]:
        return self.scalars(statement).all()

    def fetch_one[T: BaseEntity](self, statement: Select[tuple[T]]) -> Sequence[T]:
        return self.scalars(statement).one_or_none()


SessionLocal = sessionmaker(
    bind=engine,
    class_=SkillHunterSession,
)

def get_db() -> Generator[SkillHunterSession, None, None]:
    with SessionLocal() as session:
        yield session

DbSession = Annotated[SkillHunterSession, Depends(get_db)]