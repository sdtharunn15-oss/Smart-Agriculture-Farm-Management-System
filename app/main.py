from fastapi import FastAPI

from app.database import Base, engine

# Import models so SQLAlchemy registers all tables
from app.models.user import User
from app.models.farm import Farm
from app.models.field import Field
from app.models.crop import Crop
from app.models.irrigation import Irrigation
from app.models.crop_treatment import CropTreatment
from app.models.crop_health import CropHealth
from app.models.harvest import Harvest
from app.models.sale import Sale
# Import required routes
from app.routers.auth import router as auth_router
from app.routers.farms import router as farm_router
from app.routers.fields import router as field_router
from app.routers.crops import router as crop_router
from app.routers.irrigation import router as irrigation_router
from app.models.crop_treatment import CropTreatment
from app.routers.crop_health import router as crop_health_router
from app.routers.harvest import router as harvest_router
from app.routers.sales import router as sales_router
from app.routers.dashboard import router as dashboard_router
from app.utils.exceptions import global_exception_handler
from app.routers.crop_treatments import router as crop_treatment_router
# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Smart Agriculture & Farm Management System",
    description=(
        "API for managing farms, crops, irrigation, "
        "fertilizer usage, crop health, harvesting, and sales."
    ),
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Smart Agriculture & Farm Management System API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
    }


# Register routers
app.include_router(auth_router)
app.include_router(farm_router)
app.include_router(field_router)
app.include_router(crop_router)
app.include_router(irrigation_router)
app.include_router(crop_health_router)
app.include_router(harvest_router)
app.include_router(sales_router)
app.include_router(dashboard_router)
app.include_router(crop_treatment_router)

app.add_exception_handler(
    Exception,
    global_exception_handler,
)