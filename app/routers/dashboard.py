from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db

from app.models.farm import Farm
from app.models.field import Field
from app.models.crop import Crop
from app.models.crop_health import CropHealth
from app.models.harvest import Harvest
from app.models.sale import Sale
from app.models.crop_treatment import CropTreatment

from app.utils.dependencies import get_current_user
router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get("")
def get_dashboard(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    total_farms = db.query(Farm).count()

    total_fields = db.query(Field).count()

    active_crops = (
        db.query(Crop)
        .filter(Crop.status == "Growing")
        .count()
    )

    crops_ready_for_harvest = (
        db.query(Crop)
        .filter(Crop.status == "Ready for Harvest")
        .count()
    )

    critical_crop_alerts = (
        db.query(CropHealth)
        .filter(CropHealth.health_status == "Critical")
        .count()
    )

    total_harvest_quantity = (
        db.query(
            func.coalesce(
                func.sum(Harvest.quantity),
                0,
            )
        )
        .scalar()
    )

    total_sales = db.query(Sale).count()

    total_revenue = (
        db.query(
            func.coalesce(
                func.sum(Sale.total_amount),
                0,
            )
        )
        .scalar()
    )

    total_treatment_cost = (
        db.query(
            func.coalesce(
                func.sum(CropTreatment.cost),
                0,
            )
        )
        .scalar()
    )

    return {
        "total_farms": total_farms,
        "total_fields": total_fields,
        "active_crops": active_crops,
        "crops_ready_for_harvest": crops_ready_for_harvest,
        "critical_crop_alerts": critical_crop_alerts,
        "total_harvest_quantity": total_harvest_quantity,
        "total_sales": total_sales,
        "total_revenue": total_revenue,
        "total_treatment_cost": total_treatment_cost,
    }


@router.get("/farm-wise-revenue")
def farm_wise_revenue(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    results = (
        db.query(
            Farm.id.label("farm_id"),
            Farm.farm_name.label("farm_name"),
            func.coalesce(
                func.sum(Sale.total_amount),
                0,
            ).label("revenue"),
        )
        .join(Field, Field.farm_id == Farm.id)
        .join(Crop, Crop.field_id == Field.id)
        .join(Harvest, Harvest.crop_id == Crop.id)
        .join(Sale, Sale.harvest_id == Harvest.id)
        .group_by(
            Farm.id,
            Farm.farm_name,
        )
        .all()
    )

    return [
        {
            "farm_id": row.farm_id,
            "farm_name": row.farm_name,
            "revenue": row.revenue,
        }
        for row in results
    ]


@router.get("/crop-wise-production")
def crop_wise_production(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    results = (
        db.query(
            Crop.id.label("crop_id"),
            Crop.crop_name.label("crop_name"),
            func.coalesce(
                func.sum(Harvest.quantity),
                0,
            ).label("production"),
        )
        .join(Harvest, Harvest.crop_id == Crop.id)
        .group_by(
            Crop.id,
            Crop.crop_name,
        )
        .all()
    )

    return [
        {
            "crop_id": row.crop_id,
            "crop_name": row.crop_name,
            "production": row.production,
        }
        for row in results
    ]