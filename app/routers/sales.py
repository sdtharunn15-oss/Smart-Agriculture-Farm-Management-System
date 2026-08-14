from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.sale import Sale
from app.models.harvest import Harvest
from app.models.user import User
from app.schemas.sale import SaleCreate, SaleResponse
from app.utils.dependencies import get_current_user


router = APIRouter(
    prefix="/api/v1/sales",
    tags=["Sales"],
)


@router.post(
    "/",
    response_model=SaleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_sale(
    sale_data: SaleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    harvest = (
        db.query(Harvest)
        .filter(Harvest.id == sale_data.harvest_id)
        .first()
    )

    if not harvest:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Harvest not found",
        )

    if sale_data.quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Quantity must be greater than 0",
        )

    if sale_data.price_per_unit <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Price per unit must be greater than 0",
        )

    already_sold = (
        db.query(Sale)
        .filter(Sale.harvest_id == sale_data.harvest_id)
        .all()
    )

    sold_quantity = sum(
        sale.quantity for sale in already_sold
    )

    if sold_quantity + sale_data.quantity > harvest.quantity:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot sell more produce than harvested quantity",
        )

    total_amount = (
        sale_data.quantity * sale_data.price_per_unit
    )

    sale = Sale(
        harvest_id=sale_data.harvest_id,
        buyer_name=sale_data.buyer_name,
        quantity=sale_data.quantity,
        price_per_unit=sale_data.price_per_unit,
        total_amount=total_amount,
        sale_date=sale_data.sale_date,
        payment_status=sale_data.payment_status,
    )

    db.add(sale)
    db.commit()
    db.refresh(sale)

    return sale


@router.get(
    "/",
    response_model=list[SaleResponse],
)
def get_sales(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Sale).all()


@router.get(
    "/{sale_id}",
    response_model=SaleResponse,
)
def get_sale(
    sale_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    sale = (
        db.query(Sale)
        .filter(Sale.id == sale_id)
        .first()
    )

    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found",
        )

    return sale