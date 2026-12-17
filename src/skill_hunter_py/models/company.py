from sqlalchemy import Enum
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.ext.mutable import MutableList
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import CompanyType
from skill_hunter_py.models.base_entity import BaseEntity

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skill_hunter_py.models.address import Address


class Company(BaseEntity):
    __tablename__ = "companies"

    name: Mapped[str]
    website: Mapped[str]
    industry: Mapped[str]

    addresses: Mapped[list["Address"]] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
    )

    company_types: Mapped[list[CompanyType]] = mapped_column(
        MutableList.as_mutable(ARRAY(Enum(CompanyType))),
        default=list,
    )
