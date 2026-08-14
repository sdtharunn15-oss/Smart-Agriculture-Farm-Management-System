from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.crop import Crop
from app.models.field import Field
from app.models.user import User
from app.schemas.crop import (
    CropCreate,
    CropUpdate,
    CropResponse,
)
from app.utils.dependencies import (
    get_current_user,
    require_roles,
)


router = APIRouter(
    prefix="/api/v1/crops",
    tags=["Crops"],
)


@router.post(
    "/",
    response_model=CropResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_crop(
    crop_data: CropCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "admin",
            "farm_manager",
            "farmer",
        )
    ),
):
    # Check field
    field = (
        db.query(Field)
        .filter(Field.id == crop_data.field_id)
        .first()
    )

    if not field:
        raise HTTPException(
            status_code=404,
            detail="Field not found",
        )

    # Inactive fields cannot be used
    if field.status != "Active":
        raise HTTPException(
            status_code=400,
            detail="Inactive field cannot be used for new crop cultivation",
        )

    # Check overlapping active crops
    active_statuses = [
        "Planned",
        "Growing",
        "Ready for Harvest",
    ]

    existing_crops = (
        db.query(Crop)
        .filter(
            Crop.field_id == crop_data.field_id,
            Crop.status.in_(active_statuses),
        )
        .all()
    )

    for existing_crop in existing_crops:
        if (
            crop_data.planting_date
            <= existing_crop.expected_harvest_date
            and crop_data.expected_harvest_date
            >= existing_crop.planting_date
        ):
            raise HTTPException(
                status_code=400,
                detail="Field already has an overlapping active crop",
            )

    crop = Crop(
        field_id=crop_data.field_id,
        crop_name=crop_data.crop_name,
        crop_type=crop_data.crop_type,
        planting_date=crop_data.planting_date,
        expected_harvest_date=crop_data.expected_harvest_date,
        seed_quantity=crop_data.seed_quantity,
        status=crop_data.status,
    )

    db.add(crop)
    db.commit()
    db.refresh(crop)

    return crop


@router.get(
    "/",
    response_model=list[CropResponse],
)
def get_crops(
    crop_name: str | None = None,
    status_filter: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Crop)

    if crop_name:
        query = query.filter(
            Crop.crop_name.ilike(
                f"%{crop_name}%"
            )
        )

    if status_filter:
        query = query.filter(
            Crop.status == status_filter
        )

    return query.all()


@router.get(
    "/{crop_id}",
    response_model=CropResponse,
)
def get_crop(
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

    return crop


@router.put(
    "/{crop_id}",
    response_model=CropResponse,
)
def update_crop(
    crop_id: int,
    crop_data: CropUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "admin",
            "farm_manager",
            "farmer",
        )
    ),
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

    # Harvested crops cannot be modified
    if crop.status == "Harvested":
        raise HTTPException(
            status_code=400,
            detail="Harvested crops cannot be modified",
        )

    update_data = crop_data.model_dump(
        exclude_unset=True
    )

    planting_date = update_data.get(
        "planting_date",
        crop.planting_date,
    )

    harvest_date = update_data.get(
        "expected_harvest_date",
        crop.expected_harvest_date,
    )

    if planting_date > harvest_date:
        raise HTTPException(
            status_code=400,
            detail="Planting date cannot be after harvest date",
        )

    for field, value in update_data.items():
        setattr(crop, field, value)

    db.commit()
    db.refresh(crop)

    return crop