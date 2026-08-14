from datetime import date

from pydantic import BaseModel, Field


class CropTreatmentCreate(BaseModel):
    crop_id: int

    product_name: str = Field(
        ...,
        min_length=2,
        max_length=100,
    )

    product_type: str = Field(
        ...,
        min_length=2,
        max_length=50,
    )

    quantity: float = Field(
        ...,
        gt=0,
    )

    applied_date: date

    cost: float = Field(
        ...,
        gt=0,
    )

    remarks: str | None = None


class CropTreatmentResponse(BaseModel):
    id: int
    crop_id: int
    product_name: str
    product_type: str
    quantity: float
    applied_date: date
    cost: float
    remarks: str | None

    class Config:
        from_attributes = True