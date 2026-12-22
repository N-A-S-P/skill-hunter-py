from fastapi import APIRouter, HTTPException, status

from skill_hunter_py.repository import DbSession
from skill_hunter_py.models.company import Address
from skill_hunter_py.schemas.address import AddressResponse


router = APIRouter(
    prefix="/company/{company_id}/address",
    tags=["Addresses"]
)


@router.get("/", response_model=list[AddressResponse])
def get_addresses(company_id: int, db: DbSession):
    company = db.companies.get_by_id(company_id)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with ID {company_id} not found"
        )

    statement = db.addresses.query().where(Address.company_id == company_id)

    return db.fetch_all(statement)

@router.get("/{address_id}", response_model=AddressResponse)
def get_address_by_id(company_id: int, address_id: int, db: DbSession):
    company = db.companies.get_by_id(company_id)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            details=f"Company with ID {company_id} not found",
        )

    statement = (
        db.addresses.query()
        .where(
            Address.company_id == company_id,
            Address.id == address_id,
        )
    )

    address = db.fetch_one(statement)

    if address is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            details=f"Address with ID {address_id} not found for Company with ID {company_id}"
        )

    return address