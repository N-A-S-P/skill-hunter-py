from sqlalchemy import Enum, Index, Text
from sqlalchemy.orm import Mapped, mapped_column

from skill_hunter_py.enums import EntityType
from skill_hunter_py.models.base_entity import BaseEntity


class Note(BaseEntity):
    __tablename__ = "notes"
    __table_args__ = (
        Index("ix_notes_entity", "entity_type", "entity_id"),
    )

    entity_type: Mapped[EntityType] = mapped_column(
        Enum(EntityType),
    )
    entity_id: Mapped[int]
    subject: Mapped[str | None]
    content: Mapped[str] = mapped_column(Text)