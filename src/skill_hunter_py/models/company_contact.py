from datetime import date

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import RelationshipType
from skill_hunter_py.models.base_entity import BaseEntity

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skill_hunter_py.models.company import Company
    from skill_hunter_py.models.contact import Contact

class CompanyContact(BaseEntity):
    __tablename__ = "company_contacts"

    contact_id: Mapped[int] = mapped_column(
        ForeignKey("contacts.id"),
        index=True,
    )
    contact: Mapped["Contact"] = relationship(
        back_populates="company_contacts",
    )

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id"),
        index=True,
    )
    company: Mapped["Company"] = relationship(
        back_populates="company_contacts"
    )

    relationship_type: Mapped[RelationshipType] = mapped_column(Enum(RelationshipType))
    is_primary_contact: Mapped[bool] = mapped_column(default=False)

    started_on: Mapped[date | None]
    ended_on: Mapped[date | None]