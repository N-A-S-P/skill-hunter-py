from typing import Annotated

from fastapi import APIRouter, HTTPException, Path

from skill_hunter_py.enums import (
    AddressType,
    ApplicationStatus,
    CompanyType,
    ContactMethodContext,
    ContactMethodType,
    EmploymentEndReason,
    EmploymentType,
    ProjectType,
    RelationshipType,
    TechnologyType,
    WorkLocation,
    to_lookup,
)
from skill_hunter_py.schemas.lookups import LookupResponse

router = APIRouter(
    prefix="/lookups",
    tags=["Lookups"],
)

_TYPE_MAP = {
    "address-type": AddressType,
    "application-status": ApplicationStatus,
    "company-type": CompanyType,
    "contact-method-context": ContactMethodContext,
    "contact-method-type": ContactMethodType,
    "employment-end-reason": EmploymentEndReason,
    "employment-type": EmploymentType,
    "project-type": ProjectType,
    "relationship-type": RelationshipType,
    "technology-type": TechnologyType,
    "work-location": WorkLocation,
}


@router.get("/{lookupType}", response_model=list[LookupResponse])
def get_lookup(lookup_type: Annotated[str, Path(alias="lookupType")]):
    enum_type = _TYPE_MAP.get(lookup_type)

    if enum_type is None:
        raise HTTPException(
            status_code=404,
            detail=f'Unknown lookup type: {lookup_type}'
        )
    
    return to_lookup(enum_type)
