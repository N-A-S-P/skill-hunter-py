from __future__ import annotations

from collections.abc import Generator, Sequence
from typing import Annotated

from fastapi import Depends
from sqlalchemy import Select, create_engine, func, select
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
    """
    Provides entity-specific database operations.

    Queries automatically exclude soft-deleted entities.
    Changes are tracted by the associated session and are
    not commited automatically.
    """
    def __init__(self, session: SkillHunterSession, model: type[T]):
        self.session = session
        self.model = model

    def query(self):
        """Build a SELECT statement excluding soft-deleted entities."""
        return select(self.model).where(
            self.model.deleted_at.is_(None)
        )

    def count(self, *filters) -> int:
        """"""
        stmt = (self.query()
                .where(*filters)
                .with_only_columns(func.count(self.model.id)))

        return self.session.execute(stmt).scalar_one()

    def get_all(self,
                *filters,
                order_by: Sequence = (),
                offset: int = 0,
                limit: int | None = None) -> Sequence[T]:
        """"""
        stmt = (
            self.query().where(*filters)
            .order_by(*order_by, self.model.id.asc())
            .offset(offset)
            .limit(limit)
        )
        return self.session.fetch_all(stmt)

    def get_by_id(self, id: int, *options) -> T | None:
        """
        Retrieves a non-deleted entity by its primary key.

        Accepts optional SQLAlchemy loader options for retrieving
        associated entities.

        Returns `None` if the entity does not exist or is soft deleted.
        """
        statement = self.query().where(self.model.id == id).options(*options)
        return self.session.fetch_one(statement)

    def add(self, entity: T) -> None:
        """Add an entity to the session without committing changes."""
        self.session.add(entity)


class SkillHunterSession(Session):
    """
    Application-specific SQLAlchemy session providing
    entity-specific DbSets and reusable Query execution methods.

    Transaction management remains the responsibility of
    the caller.
    """
    @property
    def companies(self) -> DbSet[Company]:
        return DbSet(self, Company)

    @property
    def addresses(self) -> DbSet[Address]:
        return DbSet(self, Address)

    @property
    def engagements(self) -> DbSet[Engagement]:
        return DbSet(self, Engagement)
    
    def fetch_all[T](self, statement: Select[tuple[T]]) -> Sequence[T]:
        """Execute a SELECT statement and return all scalar results"""
        return self.scalars(statement).all()


    def fetch_one[T](self, statement: Select[tuple[T]]) -> Sequence[T]:
        """
        Execute a SELECT statement expecting at most one scalar result.
        
        Returns:
            The matching result or None if no matches.

        Raises:
            MultipleResultsFound: If more than one result is returned.
        """
        return self.scalars(statement).one_or_none()


SessionLocal = sessionmaker(
    bind=engine,
    class_=SkillHunterSession,
)

def get_db() -> Generator[SkillHunterSession, None, None]:
    with SessionLocal() as session:
        yield session

DbSession = Annotated[SkillHunterSession, Depends(get_db)]