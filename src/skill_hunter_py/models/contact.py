from __future__ import annotations

from sqlalchemy import Enum, ForeignKey, Index, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from skill_hunter_py.enums import ContactMethodContext, ContactMethodType
from skill_hunter_py.models.base_entity import BaseEntity

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skill_hunter_py.models.company_contact import CompanyContact

class ContactMethod(BaseEntity):
    __tablename__ = "contact_methods"

    __table_args__ = (
        Index(
            "uq_contact_preferred_method_type",
            "contact_id",
            "type",
            unique=True,
            postgresql_where=text("is_preferred = true AND deleted_at IS NULL"),
        ),
    )

    type: Mapped[ContactMethodType] = mapped_column(Enum(ContactMethodType))
    context: Mapped[ContactMethodContext] = mapped_column(Enum(ContactMethodContext))
    value: Mapped[str]
    is_preferred: Mapped[bool] = mapped_column(default=False)

    contact_id: Mapped[int] = mapped_column(
        ForeignKey("contacts.id"),
        index=True,
    )

    contact: Mapped[Contact] = relationship(
        back_populates="contact_methods",
    )


class Contact(BaseEntity):
    __tablename__ = "contacts"

    first_name: Mapped[str]
    last_name: Mapped[str]
    title: Mapped[str | None]

    contact_methods: Mapped[list[ContactMethod]] = relationship(
        back_populates="contact",
        cascade="all, delete-orphan",
    )

    company_contacts: Mapped[list[CompanyContact]] = relationship(
        back_populates="contact",
        cascade="all, delete-orphan",
    )
