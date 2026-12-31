from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.ext.mutable import MutableList
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import AddressType, CompanyType
from skill_hunter_py.models.base_entity import BaseEntity

if TYPE_CHECKING:
    from skill_hunter_py.models.company_contact import CompanyContact
    from skill_hunter_py.models.engagement import EngagementCompany
    from skill_hunter_py.models.opportunity import Opportunity, OpportunityCompany

class Address(BaseEntity):
    __tablename__ = "addresses"
    line1: Mapped[str] = mapped_column(nullable=False)
    line2: Mapped[str | None] = mapped_column(nullable=True)
    city: Mapped[str] = mapped_column(nullable=False)
    state: Mapped[str] = mapped_column(nullable=False)
    zip_code: Mapped[str] = mapped_column(nullable=False)

    address_types: Mapped[list[AddressType]] = mapped_column(
        MutableList.as_mutable(ARRAY(Enum(AddressType))),
        default=list,
    )

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id"),
        index=True,
    )

    company: Mapped[Company] = relationship(
        back_populates="addresses",
    )


class Company(BaseEntity):
    __tablename__ = "companies"

    name: Mapped[str]
    website: Mapped[str | None]
    industry: Mapped[str]

    addresses: Mapped[list[Address]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
    )

    company_types: Mapped[list[CompanyType]] = mapped_column(
        MutableList.as_mutable(ARRAY(Enum(CompanyType))),
        default=list,
    )

    company_contacts: Mapped[list[CompanyContact]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
    )

    company_engagements: Mapped[list[EngagementCompany]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan"
    )

    company_opportunities: Mapped[list[OpportunityCompany]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan"
    )
