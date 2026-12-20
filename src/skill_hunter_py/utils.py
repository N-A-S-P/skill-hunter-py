from skill_hunter_py.models.base_entity import BaseEntity
from skill_hunter_py.schemas import BaseSchema


def apply_updates[T: BaseEntity](
        entity: T,
        request: BaseSchema
) -> T:
    for field, value in request.model_dump(by_alias=False).items():
        setattr(entity, field, value)

    return entity