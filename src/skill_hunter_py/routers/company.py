from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException, status
from sqlalchemy.orm import selectinload, with_loader_criteria

from skill_hunter_py.repository import DbSession
from skill_hunter_py.models.company import Address, Company
from skill_hunter_py.schemas.company import CompanyListItemResponse, CompanyRequest, CompanyResponse

router = APIRouter(
    prefix="/company",
    tags=["Companies"]
)

@router.get("/", response_model=list[CompanyListItemResponse])
def get_companies(db: DbSession):
    return db.companies.get_all()


@router.get("/{id}", response_model=CompanyResponse)
def get_company(id: int, db: DbSession):
    company = db.companies.get_by_id(
        id,
        selectinload(Company.addresses),
        with_loader_criteria(
            Address,
            Address.deleted_at.is_(None)
        )
    )

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with ID {id} not found",
        )

    return company

@router.post(
        "/",
        response_model=CompanyResponse,
        status_code=status.HTTP_201_CREATED)
def create_company(request: CompanyRequest, db: DbSession):
    company = Company(**request.model_dump(by_alias=False))

    db.companies.add(company)
    db.commit()
    db.refresh(company)

    return company


@router.put("/{id}", response_model=CompanyResponse)
def update_company(id: int, request: CompanyRequest, db: DbSession):
    company = get_company(id, db)

    company.apply_updates(request)

    db.commit()
    db.refresh(company)

    return company


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_company(id: int, db: DbSession):
    company: Company = get_company(id, db)

    deleted_at = datetime.now(UTC)

    company.deleted_at = deleted_at
    
    for address in company.addresses:
        address.deleted_at = deleted_at
    
    db.commit()
