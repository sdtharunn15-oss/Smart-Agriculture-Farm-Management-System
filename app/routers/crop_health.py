from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.crop import Crop
from app.models.crop_health import CropHealth
from app.models.user import User
from app.schemas.crop_health import (
    CropHealthCreate,
    CropHealthResponse,
)
from app.utils.dependencies import (
    get_current_user,
    require_roles,
)


router = APIRouter(
    prefix="/api/v1",
    tags=["Crop Health"],
)


@router.post(
    "/crop-health",
    response_model=CropHealthResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_crop_health(
    health_data: CropHealthCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "admin",
            "farm_manager",
            "farmer",
            "field_worker",
        )
    ),
):
    crop = (
        db.query(Crop)
        .filter(Crop.id == health_data.crop_id)
        .first()
    )

    if not crop:
        raise HTTPException(
            status_code=404,
            detail="Crop not found",
        )

    health = CropHealth(
        crop_id=health_data.crop_id,
        inspection_date=health_data.inspection_date,
        health_status=health_data.health_status,
        disease_name=health_data.disease_name,
        severity=health_data.severity,
        remarks=health_data.remarks,
    )

    db.add(health)
    db.commit()
    db.refresh(health)

    return health


@router.get(
    "/crop-health",
    response_model=list[CropHealthResponse],
)
def get_crop_health(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(CropHealth)
        .order_by(CropHealth.inspection_date.desc())
        .all()
    )


@router.get(
    "/crops/{crop_id}/health-history",
    response_model=list[CropHealthResponse],
)
def get_crop_health_history(
    crop_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    crop = (
        db.query(Crop)
        .filter(Crop.id == crop_id)
        .first()
    )

    if not crop:
        raise HTTPException(
            status_code=404,
            detail="Crop not found",
        )

    return (
        db.query(CropHealth)
        .filter(CropHealth.crop_id == crop_id)
        .order_by(CropHealth.inspection_date.desc())
        .all()
    )