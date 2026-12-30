from datetime import date

import pytest

from skill_hunter_py.enums import CompanyType, EmploymentType, WorkLocation
from skill_hunter_py.schemas.engagement import EngagementCompanyRequest, EngagementRequest


@pytest.fixture
def engagement_request() -> EngagementRequest:
    return EngagementRequest(
        title="Software Engineer",
        started_on=date(2027, 1, 1),
        ended_on=None,
        employment_end_reason=None,
        employment_type=EmploymentType.DIRECT_HIRE,
        work_location=WorkLocation.REMOTE,
        work_address_id=None,
        companies=[
            EngagementCompanyRequest(
                company_id=1,
                company_type=CompanyType.HIRER,
            )
        ],
    )