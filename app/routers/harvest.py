from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.harvest import Harvest
from app.models.crop import Crop
from app.models.user import User
from app.schemas.harvest import HarvestCreate, HarvestResponse
from app.utils.dependencies import get_current_user


router = APIRouter(
    prefix="/api/v1/harvests",
    tags=["Harvests"],
)


@router.post(
    "/",
    response_model=HarvestResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_harvest(
    harvest_data: HarvestCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    crop = (
        db.query(Crop)
        .filter(Crop.id == harvest_data.crop_id)
        .first()
    )

    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found",
        )

    if crop.status != "Ready for Harvest":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Harvest can be created only when crop is Ready for Harvest",
        )

    if harvest_data.quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Harvest quantity must be greater than 0",
        )

    harvest = Harvest(
        crop_id=harvest_data.crop_id,
        harvest_date=harvest_data.harvest_date,
        quantity=harvest_data.quantity,
        unit=harvest_data.unit,
        quality_grade=harvest_data.quality_grade,
        storage_location=harvest_data.storage_location,
    )

    db.add(harvest)

    crop.status = "Harvested"

    db.commit()
    db.refresh(harvest)

    return harvest


@router.get(
    "/",
    response_model=list[HarvestResponse],
)
def get_harvests(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Harvest).all()


@router.get(
    "/{harvest_id}",
    response_model=HarvestResponse,
)
def get_harvest(
    harvest_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    harvest = (
        db.query(Harvest)
        .filter(Harvest.id == harvest_id)
        .first()
    )

    if not harvest:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Harvest not found",
        )

    return harvest


@router.get(
    "/crop/{crop_id}",
    response_model=list[HarvestResponse],
)
def get_crop_harvest(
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
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found",
        )

    return (
        db.query(Harvest)
        .filter(Harvest.crop_id == crop_id)
        .all()
    )