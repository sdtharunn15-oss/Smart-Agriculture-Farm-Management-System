from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.irrigation import Irrigation
from app.models.field import Field
from app.models.crop import Crop
from app.models.user import User
from app.schemas.irrigation import (
    IrrigationCreate,
    IrrigationResponse,
)
from app.utils.dependencies import (
    get_current_user,
    require_roles,
)


router = APIRouter(
    prefix="/api/v1",
    tags=["Irrigation"],
)


@router.post(
    "/irrigation",
    response_model=IrrigationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_irrigation(
    irrigation_data: IrrigationCreate,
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
    # Check field
    field = (
        db.query(Field)
        .filter(Field.id == irrigation_data.field_id)
        .first()
    )

    if not field:
        raise HTTPException(
            status_code=404,
            detail="Field not found",
        )

    # Check active crop
    active_crop = (
        db.query(Crop)
        .filter(
            Crop.field_id == irrigation_data.field_id,
            Crop.status.in_(
                [
                    "Planned",
                    "Growing",
                    "Ready for Harvest",
                ]
            ),
        )
        .first()
    )

    if not active_crop:
        raise HTTPException(
            status_code=400,
            detail="Irrigation can be recorded only for active crops",
        )

    irrigation = Irrigation(
        field_id=irrigation_data.field_id,
        irrigation_date=irrigation_data.irrigation_date,
        water_quantity=irrigation_data.water_quantity,
        duration_minutes=irrigation_data.duration_minutes,
        irrigation_status=irrigation_data.irrigation_status,
        remarks=irrigation_data.remarks,
    )

    db.add(irrigation)
    db.commit()
    db.refresh(irrigation)

    return irrigation


@router.get(
    "/irrigation",
    response_model=list[IrrigationResponse],
)
def get_irrigation_records(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Irrigation).all()


@router.get(
    "/fields/{field_id}/irrigation",
    response_model=list[IrrigationResponse],
)
def get_field_irrigation(
    field_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    field = (
        db.query(Field)
        .filter(Field.id == field_id)
        .first()
    )

    if not field:
        raise HTTPException(
            status_code=404,
            detail="Field not found",
        )

    return (
        db.query(Irrigation)
        .filter(Irrigation.field_id == field_id)
        .order_by(Irrigation.irrigation_date.desc())
        .all()
    )