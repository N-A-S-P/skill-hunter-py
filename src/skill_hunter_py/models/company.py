from __future__ import annotations

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.ext.mutable import MutableList
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import AddressType, CompanyType
from skill_hunter_py.models.base_entity import BaseEntity

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skill_hunter_py.models.company_contact import CompanyContact
    from skill_hunter_py.models.engagement import Engagement
    from skill_hunter_py.models.opportunity import Opportunity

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
    website: Mapped[str]
    industry: Mapped[str]

    addresses: Mapped[list[Address]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
    )

    company_types: Mapped[list[CompanyType]] = mapped_column(
        MutableList.as_mutable(ARRAY(Enum(CompanyType))),
        default=list,
    )

    opportunities: Mapped[list[Opportunity]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
    )

    company_contacts: Mapped[list[CompanyContact]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
    )

    engagements: Mapped[list[Engagement]] = relationship(
        back_populates="company",
        foreign_keys="Engagement.company_id"
    )

    engagements_placed: Mapped[list[Engagement]] = relationship(
        back_populates="employer_company",
        foreign_keys="Engagement.employer_company_id",
    )
