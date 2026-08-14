from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.farm import Farm
from app.models.user import User
from app.schemas.farm import (
    FarmCreate,
    FarmUpdate,
    FarmResponse,
)
from app.utils.dependencies import (
    get_current_user,
    require_roles,
)


router = APIRouter(
    prefix="/api/v1/farms",
    tags=["Farms"],
)


@router.post(
    "/",
    response_model=FarmResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_farm(
    farm_data: FarmCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "admin",
            "farm_manager",
        )
    ),
):
    existing_farm = (
        db.query(Farm)
        .filter(
            Farm.farm_name == farm_data.farm_name
        )
        .first()
    )

    if existing_farm:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Farm with this name already exists",
        )

    farm = Farm(
        farm_name=farm_data.farm_name,
        location=farm_data.location,
        total_area=farm_data.total_area,
        owner_name=farm_data.owner_name,
        status=farm_data.status,
    )

    db.add(farm)
    db.commit()
    db.refresh(farm)

    return farm


@router.get(
    "/",
    response_model=list[FarmResponse],
)
def get_farms(
    location: str | None = None,
    status: str | None = None,
    page: int = 1,
    limit: int = 10,
    sort_by: str = "id",
    sort_order: str = "asc",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if page < 1:
        raise HTTPException(
            status_code=400,
            detail="Page must be greater than 0",
        )

    if limit < 1:
        raise HTTPException(
            status_code=400,
            detail="Limit must be greater than 0",
        )

    query = db.query(Farm)

    if location:
        query = query.filter(
            Farm.location.ilike(
                f"%{location}%"
            )
        )

    if status:
        query = query.filter(
            Farm.status == status
        )

    allowed_sort_fields = {
        "id": Farm.id,
        "farm_name": Farm.farm_name,
        "location": Farm.location,
        "total_area": Farm.total_area,
        "owner_name": Farm.owner_name,
        "status": Farm.status,
    }

    sort_column = allowed_sort_fields.get(
        sort_by
    )

    if not sort_column:
        raise HTTPException(
            status_code=400,
            detail="Invalid sort_by value",
        )

    if sort_order.lower() == "desc":
        query = query.order_by(
            sort_column.desc()
        )
    else:
        query = query.order_by(
            sort_column.asc()
        )

    offset = (page - 1) * limit

    return (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )


@router.get(
    "/{farm_id}",
    response_model=FarmResponse,
)
def get_farm(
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

    return farm


@router.put(
    "/{farm_id}",
    response_model=FarmResponse,
)
def update_farm(
    farm_id: int,
    farm_data: FarmUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "admin",
            "farm_manager",
        )
    ),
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

    update_data = farm_data.model_dump(
        exclude_unset=True
    )

    if "farm_name" in update_data:
        existing_farm = (
            db.query(Farm)
            .filter(
                Farm.farm_name
                == update_data["farm_name"],
                Farm.id != farm_id,
            )
            .first()
        )

        if existing_farm:
            raise HTTPException(
                status_code=400,
                detail="Farm with this name already exists",
            )

    for field, value in update_data.items():
        setattr(
            farm,
            field,
            value,
        )

    db.commit()
    db.refresh(farm)

    return farm


@router.delete(
    "/{farm_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_farm(
    farm_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles(
            "admin",
        )
    ),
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

    db.delete(farm)
    db.commit()

    return None