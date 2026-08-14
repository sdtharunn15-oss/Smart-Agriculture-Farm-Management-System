from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Field(Base):
    __tablename__ = "fields"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    farm_id = Column(
        Integer,
        ForeignKey("farms.id"),
        nullable=False,
    )

    field_name = Column(
        String(100),
        nullable=False,
    )

    area = Column(
        Float,
        nullable=False,
    )

    soil_type = Column(
        String(100),
        nullable=False,
    )

    irrigation_type = Column(
        String(100),
        nullable=False,
    )

    status = Column(
        String(50),
        nullable=False,
        default="Active",
    )

    # Relationship with Farm
    farm = relationship(
        "Farm",
        back_populates="fields",
    )

    # Relationship with Crop
    crops = relationship(
        "Crop",
        back_populates="field",
        cascade="all, delete-orphan",
    )