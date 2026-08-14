from datetime import date

from pydantic import BaseModel, Field


class CropHealthCreate(BaseModel):
    crop_id: int

    inspection_date: date

    health_status: str = Field(
        ...,
        pattern="^(Healthy|Warning|Critical)$",
    )

    disease_name: str | None = None

    severity: str | None = None

    remarks: str | None = None


class CropHealthResponse(BaseModel):
    id: int
    crop_id: int
    inspection_date: date
    health_status: str
    disease_name: str | None
    severity: str | None
    remarks: str | None

    class Config:
        from_attributes = True