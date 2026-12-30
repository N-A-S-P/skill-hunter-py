from datetime import date
from unittest.mock import MagicMock

import pytest
from assertpy import assert_that
from fastapi import HTTPException

from skill_hunter_py.enums import CompanyType, EmploymentEndReason, WorkLocation
from skill_hunter_py.validators.engagement import validate
from tests.helper import assert_exception


class TestEngagementValidator:
    @pytest.fixture(autouse=True)
    def setup(self, db):
        db.companies.get_by_id.return_value = MagicMock()

    def test_should_accept_valid_engagement(self, db, engagement_request):
        validate(engagement_request, db)

        db.companies.get_by_id.assert_called_once_with(1)

    class TestWorkLocation:
        def test_remote_with_work_address(self, db, engagement_request):
            engagement_request.work_location = WorkLocation.REMOTE
            engagement_request.work_address_id = 1

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "workAddressId",
                "Remote engagements cannot have a work address.",
            )
            db.addresses.get_by_id.assert_not_called()

        def test_work_address_not_exist(self, db, engagement_request):
            engagement_request.work_location = WorkLocation.ONSITE
            engagement_request.work_address_id = 1
            db.addresses.get_by_id.return_value = None

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "workAddressId",
                "The specified work address does not exist.",
            )

        def test_work_address_not_participating_company(self, db, engagement_request):
            engagement_request.work_location = WorkLocation.ONSITE
            engagement_request.work_address_id = 1
            db.addresses.get_by_id.return_value = MagicMock(company_id=2)

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "workAddressId",
                "The work address must belong to a participating company.",
            )

        @pytest.mark.parametrize("work_location", [WorkLocation.ONSITE, WorkLocation.HYBRID])
        def test_valid_work_address(self, db, engagement_request, work_location):
            engagement_request.work_location = work_location
            engagement_request.work_address_id = 1
            db.addresses.get_by_id.return_value = MagicMock(company_id=1)

            validate(engagement_request, db)

            db.addresses.get_by_id.assert_called_once_with(1)

    class TestCompanies:
        def test_no_companies(self, db, engagement_request):
            engagement_request.companies = []

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "companies",
                "An engagement must have at least one company.",
            )
            assert_that(ex.value.detail["companies"]).is_length(1)
            db.companies.get_by_id.assert_not_called()

        def test_no_hirer(self, db, engagement_request):
            engagement_request.companies[0].company_type = CompanyType.STAFFING_FIRM

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "companies",
                "An engagement must have at least one hirer.",
            )

        def test_duplicate_company(self, db, engagement_request):
            engagement_request.companies.append(engagement_request.companies[0])

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "companies",
                "An engagement cannot contain duplicate companies.",
            )
            db.companies.get_by_id.assert_called_once_with(1)

        def test_company_not_exist(self, db, engagement_request):
            db.companies.get_by_id.return_value = None

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "companies",
                "Company with ID 1 does not exist.",
            )

        def test_multiple_company_errors(self, db, engagement_request):
            engagement_request.companies[0].company_type = CompanyType.STAFFING_FIRM
            engagement_request.companies.append(engagement_request.companies[0])
            db.companies.get_by_id.return_value = None

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "companies",
                "An engagement must have at least one hirer.",
                "An engagement cannot contain duplicate companies.",
                "Company with ID 1 does not exist.",
            )

        def test_valid_multiple_companies(self, db, engagement_request):
            company = engagement_request.companies[0].model_copy(
                update={"company_id": 2, "company_type": CompanyType.STAFFING_FIRM}
            )
            engagement_request.companies.append(company)

            validate(engagement_request, db)

            db.companies.get_by_id.assert_any_call(1)
            db.companies.get_by_id.assert_any_call(2)
            assert_that(db.companies.get_by_id.call_count).is_equal_to(2)

    class TestEndedOn:
        def test_should_throw_when_ended_on_before_started_on(self, db, engagement_request):
            engagement_request.ended_on = date(2026, 12, 31)
            engagement_request.employment_end_reason = EmploymentEndReason.OTHER

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "endedOn",
                "End date cannot precede start date.",
            )

        def test_should_throw_when_ended_on_set_end_reason_unset(self, db, engagement_request):
            engagement_request.ended_on = date(2027, 12, 31)

            with pytest.raises(HTTPException) as ex:
                validate(engagement_request, db)

            assert_exception(
                ex.value,
                "employmentEndReason",
                "Employment end reason is required.",
            )

        def test_should_accept_valid_ended_on(self, db, engagement_request):
            engagement_request.ended_on = date(2027, 12, 31)
            engagement_request.employment_end_reason = EmploymentEndReason.OTHER

            validate(engagement_request, db)

        def test_should_accept_ended_on_equal_to_started_on(self, db, engagement_request):
            engagement_request.ended_on = engagement_request.started_on
            engagement_request.employment_end_reason = EmploymentEndReason.OTHER

            validate(engagement_request, db)
