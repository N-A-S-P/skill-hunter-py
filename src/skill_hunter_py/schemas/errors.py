from skill_hunter_py.schemas import BaseSchema


class FieldError(BaseSchema):
    field: str
    message: str