from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Harvest(Base):
    __tablename__ = "harvests"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    crop_id = Column(
        Integer,
        ForeignKey("crops.id"),
        nullable=False,
    )

    harvest_date = Column(
        Date,
        nullable=False,
    )

    quantity = Column(
        Float,
        nullable=False,
    )

    unit = Column(
        String(50),
        nullable=False,
    )

    quality_grade = Column(
        String(50),
        nullable=False,
    )

    storage_location = Column(
        String(200),
        nullable=False,
    )

    crop = relationship("Crop")