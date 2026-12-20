from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import ApplicationStatus, OpportunityType, WorkLocation
from skill_hunter_py.models.base_entity import BaseEntity

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skill_hunter_py.models.engagement import Engagement
    from skill_hunter_py.models.company import Company

class Opportunity(BaseEntity):
    __tablename__ = "opportunities"
    __table_args__ = (
        CheckConstraint(
            "min_salary >= 0",
            name="ck_opportunities_min_salary"
        ),
        CheckConstraint(
            "max_salary >= 0",
            name="ck_opportunities_max_salary"
        ),
        CheckConstraint(
            "min_salary <= max_salary",
            name="ck_opportunities_salary_range"
        )
    )

    title: Mapped[str]
    description: Mapped[str]
    min_salary: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    max_salary: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))

    work_location: Mapped[WorkLocation] = mapped_column(Enum(WorkLocation))
    opportunity_type: Mapped[OpportunityType] = mapped_column(Enum(OpportunityType))

    application: Mapped[Application | None] = relationship(
        back_populates="opportunity",
        cascade="all, delete-orphan",
    )

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id"),
        index=True,
    )
    company: Mapped[Company] = relationship(
        back_populates="opportunities",
    )

    engagement: Mapped[Engagement | None] = relationship(
        back_populates="opportunity",
    )

class Application(BaseEntity):
    __tablename__ = "applications"

    applied_on: Mapped[date]
    status: Mapped[ApplicationStatus] = mapped_column(Enum(ApplicationStatus))

    opportunity_id: Mapped[int] = mapped_column(
        ForeignKey("opportunities.id"),
        unique=True,
    )

    opportunity: Mapped["Opportunity"] = relationship(
        back_populates="application",
    )

    history: Mapped[list["ApplicationHistory"]] = relationship(
        back_populates="application",
        cascade="all, delete-orphan",
        order_by="ApplicationHistory.created_at.desc()",
    )

class ApplicationHistory(BaseEntity):
    __tablename__ = "application_history"

    status: Mapped[ApplicationStatus] = mapped_column(Enum(ApplicationStatus))
    notes: Mapped[str | None] = mapped_column(Text)

    application_id: Mapped[int] = mapped_column(
        ForeignKey("applications.id"),
        index=True,
    )

    application: Mapped["Application"] = relationship(
        back_populates="history",
    )