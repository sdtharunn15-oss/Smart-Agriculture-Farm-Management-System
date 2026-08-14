from sqlalchemy import Column, Integer, Float, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class CropTreatment(Base):
    __tablename__ = "crop_treatments"

    id = Column(Integer, primary_key=True, index=True)

    crop_id = Column(
        Integer,
        ForeignKey("crops.id"),
        nullable=False,
    )

    product_name = Column(
        String(100),
        nullable=False,
    )

    product_type = Column(
        String(50),
        nullable=False,
    )

    quantity = Column(
        Float,
        nullable=False,
    )

    applied_date = Column(
        Date,
        nullable=False,
    )

    cost = Column(
        Float,
        nullable=False,
    )

    remarks = Column(
        String(500),
        nullable=True,
    )

    crop = relationship("Crop")