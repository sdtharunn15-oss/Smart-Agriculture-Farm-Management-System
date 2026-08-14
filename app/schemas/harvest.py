from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class HarvestCreate(BaseModel):
    crop_id: int = Field(gt=0)

    harvest_date: date

    quantity: float = Field(
        gt=0
    )

    unit: str = Field(
        min_length=1,
        max_length=50,
    )

    quality_grade: str = Field(
        min_length=1,
        max_length=50,
    )

    storage_location: str = Field(
        min_length=1,
        max_length=200,
    )


class HarvestResponse(BaseModel):
    id: int
    crop_id: int
    harvest_date: date
    quantity: float
    unit: str
    quality_grade: str
    storage_location: str

    model_config = ConfigDict(
        from_attributes=True
    )