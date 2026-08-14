from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.farm import Farm
from app.models.field import Field
from app.models.user import User
from app.schemas.field import (
    FieldCreate,
    FieldUpdate,
    FieldResponse,
)
from app.utils.dependencies import (
    get_current_user,
    require_roles,
)


router = APIRouter(
    prefix="/api/v1/farms",
    tags=["Fields"],
)


@router.post(
    "/{farm_id}/fields",
    response_model=FieldResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_field(
    farm_id: int,
    field_data: FieldCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "admin",
            "farm_manager",
            "farmer",
        )
    ),
):
    # Find farm
    farm = (
        db.query(Farm)
        .filter(Farm.id == farm_id)
        .first()
    )

    if not farm:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Farm not found",
        )

    # Inactive farms should not receive new fields
    if farm.status != "Active":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Fields can only be added to an active farm",
        )

    # Check duplicate field name inside same farm
    existing_field = (
        db.query(Field)
        .filter(
            Field.farm_id == farm_id,
            Field.field_name
            == field_data.field_name,
        )
        .first()
    )

    if existing_field:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Field with this name already exists in this farm",
        )

    # IMPORTANT:
    # Farm uses total_area, not area
    existing_area = (
        db.query(Field)
        .filter(
            Field.farm_id == farm_id
        )
        .all()
    )

    used_area = sum(
        field.area
        for field in existing_area
    )

    available_area = (
        farm.total_area - used_area
    )

    if field_data.area > available_area:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Field area cannot exceed "
                f"available farm area. "
                f"Available area: {available_area}"
            ),
        )

    field = Field(
        farm_id=farm_id,
        field_name=field_data.field_name,
        area=field_data.area,
        soil_type=field_data.soil_type,
        irrigation_type=field_data.irrigation_type,
        status=field_data.status,
    )

    db.add(field)
    db.commit()
    db.refresh(field)

    return field


@router.get(
    "/{farm_id}/fields",
    response_model=list[FieldResponse],
)
def get_farm_fields(
    farm_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    farm = (
        db.query(Farm)
        .filter(Farm.id == farm_id)
        .first()
    )

    if not farm:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Farm not found",
        )

    return (
        db.query(Field)
        .filter(
            Field.farm_id == farm_id
        )
        .all()
    )