from skill_hunter_py.enums import AddressType
from skill_hunter_py.schemas import BaseSchema


class AddressResponse(BaseSchema):
    id: int
    line1: str
    line2: str | None
    city: str
    state: str
    zip_code: str
    address_types: list[AddressType]


class AddressRequest(BaseSchema):
    line1: str
    line2: str | None = None
    city: str
    state: str
    zip_code: str
    address_types: list[AddressType]
