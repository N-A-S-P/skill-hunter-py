from __future__ import annotations

from datetime import date, datetime

from pydantic import Field

from skill_hunter_py.enums import CompanyType, EmploymentEndReason, EmploymentType, WorkLocation
from skill_hunter_py.schemas import BaseSchema
from skill_hunter_py.schemas.address import AddressResponse
from skill_hunter_py.schemas.company import CompanyListItemResponse
from skill_hunter_py.schemas.query import QueryParams


class EngagementQueryParams(QueryParams):
    company_id: int | None = None


class EngagementRequest(BaseSchema):
    title: str
    started_on: date
    ended_on: date | None = None
    employment_end_reason: EmploymentEndReason | None = None
    employment_type: EmploymentType
    work_location: WorkLocation
    work_address_id: int | None = None
    companies: list[EngagementCompanyRequest]


class EngagementCompanyRequest(BaseSchema):
    company_id: int
    company_type: CompanyType


class EngagementEndRequest(BaseSchema):
    ended_on: date
    reason: EmploymentEndReason


class EngagementListItemResponse(BaseSchema):
    id: int
    title: str
    started_on: date
    ended_on: date | None
    employment_end_reason: EmploymentEndReason | None
    employment_type: EmploymentType


class EngagementResponse(EngagementListItemResponse):
    work_location: WorkLocation
    work_address: AddressResponse | None
    companies: list[EngagementCompanyResponse] = Field(
        validation_alias="engagement_companies"
    )
    created_at: datetime
    modified_at: datetime | None


class EngagementCompanyResponse(BaseSchema):
    company: CompanyListItemResponse
    company_type: CompanyType