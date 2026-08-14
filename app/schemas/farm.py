from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class FarmCreate(BaseModel):
    farm_name: str = Field(
        min_length=2,
        max_length=100
    )

    location: str = Field(
        min_length=2,
        max_length=200
    )

    total_area: float = Field(
        gt=0
    )

    owner_name: str = Field(
        min_length=2,
        max_length=100
    )

    status: str = "Active"


class FarmUpdate(BaseModel):
    farm_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    location: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=200
    )

    total_area: Optional[float] = Field(
        default=None,
        gt=0
    )

    owner_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    status: Optional[str] = None


class FarmResponse(BaseModel):
    id: int
    farm_name: str
    location: str
    total_area: float
    owner_name: str
    status: str

    model_config = ConfigDict(
        from_attributes=True
    )