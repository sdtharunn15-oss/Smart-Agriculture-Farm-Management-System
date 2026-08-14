from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database import Base


class FieldActivity(Base):
    __tablename__ = "field_activities"

    id = Column(Integer, primary_key=True, index=True)

    activity_type = Column(String(100), nullable=False)

    description = Column(Text, nullable=True)

    activity_date = Column(Date, nullable=False)

    labor_count = Column(Integer, nullable=False, default=0)

    cost = Column(Float, nullable=False, default=0.0)

    crop_id = Column(
        Integer,
        ForeignKey("crops.id"),
        nullable=False,
    )

    performed_by = Column(String(100), nullable=True)

    status = Column(
        String(30),
        nullable=False,
        default="completed",
    )

    crop = relationship("Crop")