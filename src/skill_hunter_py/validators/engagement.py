from typing import Annotated, Any

from datetime import date

from fastapi import Depends

from skill_hunter_py.enums import CompanyType, WorkLocation
from skill_hunter_py.repository import DbSession
from skill_hunter_py.schemas.engagement import EngagementEndRequest, EngagementRequest
from skill_hunter_py.schemas.errors import FieldErrors
from skill_hunter_py.validators import Validator


class EngagementValidator(Validator[EngagementRequest]):
    def __init__(
            self,
            db: DbSession
    ) -> None:
        self.__db = db

    def validate(self, request: EngagementRequest) -> FieldErrors:
        errs = FieldErrors()

        if request.ended_on is not None:
            if request.ended_on < request.started_on:
                errs.add(
                    "endedOn",
                    "End date cannot precede start date."
                )

            if request.employment_end_reason is None:
                errs.add(
                    "employmentEndReason",
                    "Employment end reason is required."
                )

        if not request.companies:
            errs.add(
                "companies",
                "An engagement must have at least one company."
            )
        elif not any(
            c.company_type == CompanyType.HIRER
            for c in request.companies
        ):
            errs.add(
                "companies",
                "An engagement must have at least one hirer."
            )

        company_ids = {c.company_id for c in request.companies}

        if len(company_ids) != len(request.companies):
            errs.add(
                "companies",
                "An engagement cannot contain duplicate companies."
            )

        for c in company_ids:
            if self.__db.companies.get_by_id(c) is None:
                errs.add(
                    "companies",
                    f"Company with ID {c} does not exist."
                )

        if request.work_address_id is not None:
            if request.work_location == WorkLocation.REMOTE:
                errs.add(
                    "workAddressId",
                    "Remote engagements cannot have a work address."
                )
            else:
                address = self.__db.addresses.get_by_id(request.work_address_id)
                if address is None:
                    errs.add(
                        "workAddressId",
                        "The specified work address does not exist."
                    )
                elif address.company_id not in company_ids:
                    errs.add(
                        "workAddressId",
                        "The work address must belong to a participating company."
                    )

        return errs

EngagementValidatorDep = Annotated[
    EngagementValidator,
    Depends(EngagementValidator),
]

class EngagementEndRequestValidator(Validator[EngagementEndRequest]):
    def validate(self, request: EngagementEndRequest, **kwargs: Any) -> FieldErrors:
        errs = FieldErrors()
        started_on: date = kwargs["started_on"]

        if request.ended_on < started_on:
            errs.add("endedOn", "End date cannot precede start date.")

        return errs

EngagementEndValidatorDep = Annotated[
    EngagementEndRequestValidator,
    Depends(EngagementEndRequestValidator)
]