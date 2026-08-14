from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class SaleCreate(BaseModel):
    harvest_id: int = Field(gt=0)

    buyer_name: str = Field(
        min_length=1,
        max_length=150,
    )

    quantity: float = Field(
        gt=0
    )

    price_per_unit: float = Field(
        gt=0
    )

    sale_date: date

    payment_status: str = Field(
        min_length=1,
        max_length=50,
    )


class SaleResponse(BaseModel):
    id: int
    harvest_id: int
    buyer_name: str
    quantity: float
    price_per_unit: float
    total_amount: float
    sale_date: date
    payment_status: str

    model_config = ConfigDict(
        from_attributes=True
    )