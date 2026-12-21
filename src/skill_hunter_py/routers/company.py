from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException, status
from sqlalchemy.orm import selectinload, with_loader_criteria

from skill_hunter_py.database import DbSession
from skill_hunter_py.models.company import Address, Company
from skill_hunter_py.schemas.company import CompanyListItemResponse, CompanyRequest, CompanyResponse
from skill_hunter_py.utils import apply_updates

router = APIRouter(
    prefix="/company",
    tags=["Companies"]
)

@router.get("/", response_model=list[CompanyListItemResponse])
def get_companies(db: DbSession):
    return db.scalars(db.active_query(Company)).all()


@router.get("/{id}", response_model=CompanyResponse)
def get_company(id: int, db: DbSession):
    statement = (
        db.active_query(Company)
        .where(Company.id == id)
        .options(
            selectinload(Company.addresses),
            with_loader_criteria(
                Address,
                Address.deleted_at.is_(None),
            ),
        )
    )

    company = db.scalars(statement).one_or_none()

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

    db.add(company)
    db.commit()
    db.refresh(company)

    return company


@router.put("/{id}", response_model=CompanyResponse)
def update_company(id: int, request: CompanyRequest, db: DbSession):
    company = db.get_by_id(Company, id)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with id {id} not found",
        )

    apply_updates(company, request)

    db.commit()
    db.refresh(company)

    return company


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_company(id: int, db: DbSession):
    company = db.get_by_id(Company, id)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Company with ID {id} not found",
        )

    company.deleted_at = datetime.now(UTC)
    db.commit()
