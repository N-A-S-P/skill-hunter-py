from datetime import datetime

from skill_hunter_py.enums import CompanyType
from skill_hunter_py.schemas import BaseSchema
from skill_hunter_py.schemas.address import AddressResponse
from skill_hunter_py.schemas.query import QueryParams


class CompanyQueryParams(QueryParams):
    name: str | None = None
    industry: str | None = None

class CompanyRequest(BaseSchema):
    name: str
    website: str | None = None
    industry: str
    company_types: list[CompanyType]


class CompanyListItemResponse(BaseSchema):
    id: int
    name: str
    website: str | None
    industry: str
    company_types: list[CompanyType]


class CompanyResponse(CompanyListItemResponse):
    created_at: datetime
    modified_at: datetime | None
    addresses: list[AddressResponse]
