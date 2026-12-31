from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Numeric, Text
from sqlalchemy.orm import Mapped, composite, mapped_column, relationship

from skill_hunter_py.enums import ApplicationStatus, CompanyType, CompensationType, EmploymentType, WorkLocation
from skill_hunter_py.models.base_entity import Base, BaseEntity

if TYPE_CHECKING:
    from skill_hunter_py.models.company import Company
    from skill_hunter_py.models.engagement import Engagement


@dataclass
class Compensation:
    minimum: Decimal | None = None
    maximum: Decimal | None = None
    type: CompensationType | None = None

class Opportunity(BaseEntity):
    __tablename__ = "opportunities"
    __table_args__ = (
        CheckConstraint(
            "min_compensation >= 0",
            name="ck_opportunities_min_compensation"
        ),
        CheckConstraint(
            "max_compensation >= 0",
            name="ck_opportunities_max_compensation"
        ),
        CheckConstraint(
            "min_compensation <= max_compensation",
            name="ck_opportunities_compensation_range"
        ),
        CheckConstraint(
            """
(min_compensation IS NULL AND max_compensation IS NULL)
OR compensation_type IS NOT NULL
""",
            name="ck_opportunities_compensation_type",
        ),
    )

    title: Mapped[str]
    description: Mapped[str]

    compensation: Mapped[Compensation] = composite(
        mapped_column("min_compensation", Numeric(12, 2), nullable=True),
        mapped_column("max_compensation", Numeric(12, 2), nullable=True),
        mapped_column(
            "compensation_type",
            Enum(CompensationType),
            nullable=True,
        )
    )

    work_location: Mapped[WorkLocation] = mapped_column(Enum(WorkLocation))
    opportunity_type: Mapped[EmploymentType] = mapped_column(Enum(EmploymentType))

    application: Mapped[Application | None] = relationship(
        back_populates="opportunity",
        cascade="all, delete-orphan",
    )

    opportunity_companies: Mapped[list[OpportunityCompany]] = relationship(
        back_populates="opportunity",
        cascade="all, delete-orphan",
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

class OpportunityCompany(Base):
    __tablename__ = "opportunity_company"

    opportunity_id: Mapped[int] = mapped_column(
        ForeignKey("opportunities.id", ondelete="CASCADE"),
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

    opportunity: Mapped[Opportunity] = relationship(
        back_populates="opportunity_companies"
    )

    company: Mapped[Company] = relationship(
        back_populates="company_opportunities"
    )