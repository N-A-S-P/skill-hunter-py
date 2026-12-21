from fastapi import APIRouter, HTTPException, status

from skill_hunter_py.database import DbSession
from skill_hunter_py.models.company import Address, Company
from skill_hunter_py.schemas.address import AddressResponse


router = APIRouter(prefix="/company/{company_id}/address", tags=["Addresses", "Companies"])


@router.get("/", response_model=list[AddressResponse])
def get_addresses(company_id: int, db: DbSession):
    company = db.get_by_id(Company, company_id)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Company with ID {company_id} not found"
        )

    statement = db.active_query(Address).where(Address.company_id == company_id)

    return db.scalars(statement).all()
