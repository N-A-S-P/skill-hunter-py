from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import (
    CompanyType,
    EmploymentEndReason,
    EmploymentType,
    ProjectType,
    WorkLocation,
)
from skill_hunter_py.models.base_entity import Base, BaseEntity

if TYPE_CHECKING:
    from skill_hunter_py.models.company import Address, Company
    from skill_hunter_py.models.competency import Skill, Technology
    from skill_hunter_py.models.opportunity import Opportunity

class Accomplishment(BaseEntity):
    __tablename__="accomplishments"
    __table_args__ = (
        CheckConstraint(
            "(engagement_id IS NOT NULL) <> (project_id IS NOT NULL)",
            name="ck_accomplishments_parent",
        ),
    )

    title: Mapped[str]
    situation: Mapped[str|None] = mapped_column(Text)
    task: Mapped[str|None] = mapped_column(Text)
    action: Mapped[str] = mapped_column(Text)
    result: Mapped[str] = mapped_column(Text)

    engagement_id: Mapped[int|None] = mapped_column(
        ForeignKey("engagements.id"),
        index=True,
    )
    engagement: Mapped[Engagement|None] = relationship(
        back_populates="accomplishments",
    )

    project_id: Mapped[int|None] = mapped_column(
        ForeignKey("projects.id"),
        index=True,
    )
    project: Mapped[Project|None] = relationship(
        back_populates="accomplishments",
    )

class Engagement(BaseEntity):
    __tablename__ = "engagements"
    __table_args__ = (
        CheckConstraint(
            "started_on <= ended_on",
            name="ck_engagements_date_range",
        ),
    )

    title: Mapped[str]

    started_on: Mapped[date]
    ended_on: Mapped[date | None]

    employment_type: Mapped[EmploymentType] = mapped_column(
        Enum(EmploymentType)
    )

    work_location: Mapped[WorkLocation] = mapped_column(
        Enum(WorkLocation)
    )

    employment_end_reason: Mapped[EmploymentEndReason | None] = mapped_column(
        Enum(EmploymentEndReason)
    )

    work_address_id: Mapped[int | None] = mapped_column(
        ForeignKey("addresses.id"),
        index=True,
    )

    work_address: Mapped[Address | None] = relationship()

    opportunity_id: Mapped[int | None] = mapped_column(
        ForeignKey("opportunities.id"),
        unique=True,
    )
    opportunity: Mapped[Opportunity | None] = relationship(
        back_populates="engagement",
    )

    engagement_companies: Mapped[list[EngagementCompany]] = relationship(
        back_populates="engagement",
        cascade="all, delete-orphan",
    )

    projects: Mapped[list[Project]] = relationship(
        back_populates="engagement"
    )

    accomplishments: Mapped[list[Accomplishment]] = relationship(
        back_populates="engagement"
    )

    skills: Mapped[list[Skill]] = relationship(
        secondary="engagement_skills",
        back_populates="engagements"
    )

    technologies: Mapped[list[Technology]] = relationship(
        secondary="engagement_technologies",
        back_populates="engagements",
    )

class Project(BaseEntity):
    __tablename__ = "projects"

    engagement_id: Mapped[int|None] = mapped_column(
        ForeignKey("engagements.id"),
        index=True,
    )
    engagement: Mapped[Engagement|None] = relationship(
        back_populates="projects"
    )

    name: Mapped[str]
    description: Mapped[str] = mapped_column(Text)
    business_purpose: Mapped[str]
    role: Mapped[str]
    type: Mapped[ProjectType] = mapped_column(Enum(ProjectType))

    started_on: Mapped[date|None]
    ended_on: Mapped[date|None]

    accomplishments: Mapped[list[Accomplishment]] = relationship(
        back_populates="project"
    )
    skills: Mapped[list[Skill]] = relationship(
        secondary="project_skills",
        back_populates="projects",
    )
    technologies: Mapped[list[Technology]] = relationship(
        secondary="project_technologies",
        back_populates="projects",
    )


class EngagementCompany(Base):
    __tablename__ = "engagement_companies"

    engagement_id: Mapped[int] = mapped_column(
        ForeignKey("engagements.id", ondelete="CASCADE"),
        primary_key=True,
    )

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id", ondelete="CASCADE"),
        primary_key=True,
        index=True
    )

    company_type: Mapped[CompanyType] = mapped_column(
        Enum(CompanyType),
    )

    engagement: Mapped[Engagement] = relationship(
        back_populates="engagement_companies"
    )

    company: Mapped[Company] = relationship(
        back_populates="company_engagements"
    )