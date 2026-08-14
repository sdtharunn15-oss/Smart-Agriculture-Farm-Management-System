from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.crop import Crop
from app.models.crop_treatment import CropTreatment
from app.models.user import User
from app.schemas.crop_treatment import (
    CropTreatmentCreate,
    CropTreatmentResponse,
)
from app.utils.dependencies import (
    get_current_user,
    require_roles,
)


router = APIRouter(
    prefix="/api/v1",
    tags=["Crop Treatments"],
)


@router.post(
    "/crop-treatments",
    response_model=CropTreatmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_crop_treatment(
    treatment_data: CropTreatmentCreate,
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
        .filter(Crop.id == treatment_data.crop_id)
        .first()
    )

    if not crop:
        raise HTTPException(
            status_code=404,
            detail="Crop not found",
        )

    treatment = CropTreatment(
        crop_id=treatment_data.crop_id,
        product_name=treatment_data.product_name,
        product_type=treatment_data.product_type,
        quantity=treatment_data.quantity,
        applied_date=treatment_data.applied_date,
        cost=treatment_data.cost,
        remarks=treatment_data.remarks,
    )

    db.add(treatment)
    db.commit()
    db.refresh(treatment)

    return treatment


@router.get(
    "/crop-treatments",
    response_model=list[CropTreatmentResponse],
)
def get_crop_treatments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(CropTreatment)
        .order_by(CropTreatment.applied_date.desc())
        .all()
    )


@router.get(
    "/crops/{crop_id}/treatments",
    response_model=list[CropTreatmentResponse],
)
def get_crop_treatments_by_crop(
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
        db.query(CropTreatment)
        .filter(CropTreatment.crop_id == crop_id)
        .order_by(CropTreatment.applied_date.desc())
        .all()
    )