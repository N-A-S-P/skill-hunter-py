from fastapi import HTTPException, status

from skill_hunter_py.enums import CompanyType, WorkLocation
from skill_hunter_py.repository import DbSession
from skill_hunter_py.schemas.engagement import EngagementRequest
from skill_hunter_py.schemas.errors import FieldErrors


def validate(request: EngagementRequest, db: DbSession) -> None:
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
        if db.companies.get_by_id(c) is None:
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
            address = db.addresses.get_by_id(request.work_address_id)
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

    if errs:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=errs.to_dict()
        )