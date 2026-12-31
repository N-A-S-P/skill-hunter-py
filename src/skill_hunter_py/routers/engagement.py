from __future__ import annotations

from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy.orm import joinedload, selectinload

from skill_hunter_py.models.engagement import Engagement, EngagementCompany
from skill_hunter_py.repository import DbSession
from skill_hunter_py.schemas.engagement import (
    EngagementEndRequest,
    EngagementListItemResponse,
    EngagementQueryParams,
    EngagementRequest,
    EngagementResponse,
)
from skill_hunter_py.schemas.query import PagedResponse
from skill_hunter_py.validators.engagement import EngagementEndValidatorDep, EngagementValidatorDep

router = APIRouter(
    prefix="/engagement",
    tags=["Engagements"]
)

@router.get("/", response_model=PagedResponse[EngagementListItemResponse])
def get_engagements(
    db: DbSession,
    params: Annotated[EngagementQueryParams, Query()]
):
    filters = []

    if params.company_id:
        pass

    rows = (
        db.engagements.get_all(
            *filters,
            offset=params.offset,
            limit=params.page_size,
        )
    )

    total_rows = db.engagements.count(*filters)

    return PagedResponse[EngagementListItemResponse](
        rows = rows,
        page_number=params.page_number,
        page_size=params.page_size,
        total_rows=total_rows
    )

@router.get("/{id}", response_model=EngagementResponse)
def get_engagement(id: int, db: DbSession):
    engagement = db.engagements.get_by_id(
        id,
        selectinload(Engagement.engagement_companies)
            .joinedload(EngagementCompany.company),
        joinedload(Engagement.work_address)
        )

    if engagement is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Engagement with ID {id} not found"
        )

    return engagement


@router.post(
        "/",
        response_model=EngagementResponse,
        status_code=status.HTTP_201_CREATED)
def create_engagement(request: EngagementRequest, db: DbSession, validator: EngagementValidatorDep):
    errs = validator.validate(request)
    if errs:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=errs.to_dict()
        )

    engagement = Engagement(**request.to_dict(exclude={"companies"}))
    engagement.engagement_companies = [
        EngagementCompany(**company.to_dict()) for company in request.companies
    ]

    db.engagements.add(engagement)
    db.commit()
    db.refresh(engagement)

    return engagement


@router.put("/{id}", response_model=EngagementResponse)
def update_engagement(id: int, request: EngagementRequest, db: DbSession, validator: EngagementValidatorDep):
    engagement = get_engagement(id, db)

    errs = validator.validate(request)
    if errs:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=errs.to_dict()
        )

    engagement.apply_changes(request, exclude={"companies"})
    engagement.engagement_companies = [
        EngagementCompany(**company.to_dict())
        for company in request.companies
    ]

    db.commit()
    db.refresh(engagement)

    return engagement


@router.put("/{id}/end", response_model=EngagementResponse)
def end_employment(id: int, request: EngagementEndRequest, db: DbSession, validator: EngagementEndValidatorDep):
    engagement: Engagement = get_engagement(id, db)

    errs = validator.validate(request, started_on=engagement.started_on)
    if errs:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=errs.to_dict()
        )

    engagement.ended_on = request.ended_on
    engagement.employment_end_reason = request.reason

    db.commit()
    db.refresh(engagement)

    return engagement


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_engagement(id: int, db: DbSession):
    engagement: Engagement = get_engagement(id, db)

    deleted_at = datetime.now(UTC)

    engagement.deleted_at = deleted_at

    db.commit()

