from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class FieldCreate(BaseModel):
    field_name: str = Field(
        min_length=2,
        max_length=100
    )

    area: float = Field(
        gt=0
    )

    soil_type: str = Field(
        min_length=2,
        max_length=100
    )

    irrigation_type: str = Field(
        min_length=2,
        max_length=100
    )

    status: str = "Active"


class FieldUpdate(BaseModel):
    field_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    area: Optional[float] = Field(
        default=None,
        gt=0
    )

    soil_type: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    irrigation_type: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    status: Optional[str] = None


class FieldResponse(BaseModel):
    id: int
    farm_id: int
    field_name: str
    area: float
    soil_type: str
    irrigation_type: str
    status: str

    model_config = ConfigDict(
        from_attributes=True
    )