from __future__ import annotations

from sqlalchemy import CheckConstraint, Enum, Index, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import TechnologyType
from skill_hunter_py.models.base_entity import BaseEntity

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skill_hunter_py.models.engagement import Engagement, Project

class Skill(BaseEntity):
    __tablename__="skills"
    __table_args__ = (
        Index(
            "uq_skills_name",
            text("lower(name)"),
            unique=True,
            postgresql_where=text("deleted_at IS NULL"),
        ),
    )

    name: Mapped[str]

    engagements: Mapped[list[Engagement]] = relationship(
        secondary="engagement_skills",
        back_populates="skills"
    )

    projects: Mapped[list[Project]] = relationship(
        secondary="project_skills",
        back_populates="skills"
    )

class Technology(BaseEntity):
    __tablename__ = "technologies"
    __table_args__ = (
        CheckConstraint(
            "experience BETWEEN 0 AND 10",
            name="ck_technologies_experience_range",
        ),
        CheckConstraint(
            "proficiency BETWEEN 0 AND 10",
            name="ck_technologies_proficiency_range",
        ),
        CheckConstraint(
            "preference BETWEEN 0 AND 10",
            name="ck_technologies_preference_range",
        ),
        Index(
            "uq_technologies_name",
            text("lower(name)"),
            unique=True,
            postgresql_where=text("deleted_at IS NULL"),
        ),
    )

    name: Mapped[str]
    type: Mapped[TechnologyType] = mapped_column(Enum(TechnologyType))
    experience: Mapped[int | None]
    proficiency: Mapped[int | None]
    preference: Mapped[int | None]

    engagements: Mapped[list[Engagement]] = relationship(
        secondary="engagement_technologies",
        back_populates="technologies"
    )
    projects: Mapped[list[Project]] = relationship(
        secondary="project_technologies",
        back_populates="technologies"
    )
