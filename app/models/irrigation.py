from sqlalchemy import Column, Integer, Float, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Irrigation(Base):
    __tablename__ = "irrigation"

    id = Column(Integer, primary_key=True, index=True)

    field_id = Column(
        Integer,
        ForeignKey("fields.id"),
        nullable=False,
    )

    irrigation_date = Column(
        Date,
        nullable=False,
    )

    water_quantity = Column(
        Float,
        nullable=False,
    )

    duration_minutes = Column(
        Integer,
        nullable=False,
    )

    irrigation_status = Column(
        String(50),
        nullable=False,
    )

    remarks = Column(
        String(500),
        nullable=True,
    )

    field = relationship("Field")