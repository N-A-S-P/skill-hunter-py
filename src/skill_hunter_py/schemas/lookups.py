from skill_hunter_py.schemas import BaseSchema


class LookupResponse(BaseSchema):
    value: str
    label: str