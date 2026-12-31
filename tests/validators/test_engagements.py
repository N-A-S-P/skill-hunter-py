from datetime import date
from unittest.mock import MagicMock

import pytest
from assertpy import assert_that
from fastapi import HTTPException

from skill_hunter_py.enums import CompanyType, EmploymentEndReason, EmploymentType, WorkLocation
from skill_hunter_py.schemas.engagement import EngagementRequest, EngagementCompanyRequest
from skill_hunter_py.validators.engagement import EngagementValidator


class TestEngagementValidator:
    @pytest.fixture
    def sut(self, db):
        return EngagementValidator(db)

    @pytest.fixture
    def req(self):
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
    
    @pytest.fixture(autouse=True)
    def setup(self, db):
        db.companies.get_by_id.return_value = MagicMock()

    def test_should_accept_valid_engagement(
            self, sut, db, req):

        result = sut.validate(req)

        assert_that(bool(result)).is_false()
        db.companies.get_by_id.assert_called_once_with(1)

    class TestWorkLocation:
        def test_remote_with_work_address(
                self, sut, db, req):
            req.work_location = WorkLocation.REMOTE
            req.work_address_id = 1

            result = sut.validate(req)

            assert_that(result["workAddressId"]).contains(
                "Remote engagements cannot have a work address."
            )
            db.addresses.get_by_id.assert_not_called()

        def test_work_address_not_exist(self, sut, db, req):
            req.work_location = WorkLocation.ONSITE
            req.work_address_id = 1
            db.addresses.get_by_id.return_value = None

            result = sut.validate(req)

            assert_that(result["workAddressId"]).contains(
                "The specified work address does not exist."
            )

        def test_work_address_not_participating_company(self, sut, db, req):
            req.work_location = WorkLocation.ONSITE
            req.work_address_id = 1
            db.addresses.get_by_id.return_value = MagicMock(company_id=2)

            result = sut.validate(req)

            assert_that(result["workAddressId"]).contains(
                "The work address must belong to a participating company.",
            )

        @pytest.mark.parametrize("work_location", [WorkLocation.ONSITE, WorkLocation.HYBRID])
        def test_valid_work_address(self, sut, db, req, work_location):
            req.work_location = work_location
            req.work_address_id = 1
            db.addresses.get_by_id.return_value = MagicMock(company_id=1)

            result = sut.validate(req)

            assert_that("workAddressId" in result).is_false()
            db.addresses.get_by_id.assert_called_once_with(1)

    class TestCompanies:
        def test_no_companies(self, sut, db, req):
            req.companies = []

            result = sut.validate(req)

            assert_that(result["companies"]).contains(
                "An engagement must have at least one company.",
            )
            assert_that(result["companies"]).is_length(1)
            db.companies.get_by_id.assert_not_called()

        def test_no_hirer(self, sut, req):
            req.companies[0].company_type = CompanyType.STAFFING_FIRM

            result = sut.validate(req)

            assert_that(result["companies"]).contains(
                "An engagement must have at least one hirer.",
            )

        def test_duplicate_company(self, sut, db, req):
            req.companies.append(req.companies[0])

            result = sut.validate(req)

            assert_that(result["companies"]).contains(
                "An engagement cannot contain duplicate companies.",
            )
            db.companies.get_by_id.assert_called_once_with(1)

        def test_company_not_exist(self, sut, db, req):
            db.companies.get_by_id.return_value = None

            result = sut.validate(req)

            assert_that(result["companies"]).contains(
                "Company with ID 1 does not exist.",
            )

        def test_multiple_company_errors(self, sut, db, req):
            req.companies[0].company_type = CompanyType.STAFFING_FIRM
            req.companies.append(req.companies[0])
            db.companies.get_by_id.return_value = None

            result = sut.validate(req)

            assert_that(result["companies"]).contains(
                "An engagement must have at least one hirer.",
                "An engagement cannot contain duplicate companies.",
                "Company with ID 1 does not exist.",
            )

        def test_valid_multiple_companies(self, sut, db, req):
            company = req.companies[0].model_copy(
                update={"company_id": 2, "company_type": CompanyType.STAFFING_FIRM}
            )
            req.companies.append(company)

            result = sut.validate(req)

            assert_that("companies" in result).is_false()
            db.companies.get_by_id.assert_any_call(1)
            db.companies.get_by_id.assert_any_call(2)
            assert_that(db.companies.get_by_id.call_count).is_equal_to(2)

    class TestEndedOn:
        def test_should_throw_when_ended_on_before_started_on(self, sut, req):
            req.ended_on = date(2026, 12, 31)
            req.employment_end_reason = EmploymentEndReason.OTHER

            result = sut.validate(req)

            assert_that(result["endedOn"]).contains(
                "End date cannot precede start date.",
            )

        def test_should_throw_when_ended_on_set_end_reason_unset(self, sut, req):
            req.ended_on = date(2027, 12, 31)

            result = sut.validate(req)

            assert_that(result["employmentEndReason"]).contains(
                "Employment end reason is required."
            )

        def test_should_accept_valid_ended_on(self, sut, req):
            req.ended_on = date(2027, 12, 31)
            req.employment_end_reason = EmploymentEndReason.OTHER

            result = sut.validate(req)

            assert_that("endedOn" in result).is_false()

        def test_should_accept_ended_on_equal_to_started_on(self, sut, req):
            req.ended_on = req.started_on
            req.employment_end_reason = EmploymentEndReason.OTHER

            result = sut.validate(req)

            assert_that("endedOn" in result).is_false()
