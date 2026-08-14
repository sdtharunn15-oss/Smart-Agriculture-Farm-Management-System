Smart Agriculture & Farm Management System

1. Project Overview

The Smart Agriculture & Farm Management System is a backend application developed using FastAPI to manage agricultural operations through a centralized REST API.

The system helps farm administrators and managers manage farms, fields, crops, agricultural activities, irrigation, fertilizer usage, crop health, crop treatments, harvesting, and sales.

The application also provides authentication, role-based authorization, and dashboard/reporting functionality.

2. Objective

The main objective of this project is to develop a real-world agriculture management backend that provides:

* Secure user authentication
* Role-based access control
* Farm management
* Field management
* Crop management
* Field activity tracking
* Irrigation management
* Fertilizer usage tracking
* Crop health monitoring
* Crop treatment management
* Harvest management
* Agricultural sales management
* Dashboard and reporting
* RESTful API documentation through Swagger

3. Technology Stack

Backend:

* Python 3.10+
* FastAPI
* Uvicorn

Database:

* SQLite / PostgreSQL
* SQLAlchemy ORM

Authentication and Security:

* JWT Authentication
* Passlib
* Bcrypt
* Role-based authorization

Validation:

* Pydantic

API Documentation:

* Swagger UI
* OpenAPI

Testing:

* Pytest

4. User Roles

The system supports the following roles:

Admin

* Manage users
* Manage farms and fields
* Manage agricultural operations
* Access protected resources
* View dashboard and reports

Farm Manager

* Manage assigned farm operations
* Manage fields and crops
* Record agricultural activities
* Manage irrigation and fertilizer usage
* Monitor crop health
* Manage harvesting and sales

Farmer

* View and manage permitted agricultural information
* Record field activities
* Monitor crop health
* Manage permitted crop operations

Worker

* Perform permitted agricultural activities based on assigned permissions

5. Main Modules

Authentication and User Management

Provides:

* User registration
* User login
* JWT access tokens
* Current user information
* Password hashing
* Role-based authorization
* Active/inactive user validation

Farm Management

Provides:

* Create farms
* View farms
* View individual farm details
* Update farm information
* Manage farm-related information

Field Management

Provides:

* Create fields
* Associate fields with farms
* Store field area
* Store soil information
* View and manage fields

Crop Management

Provides:

* Create crops
* Associate crops with fields
* Store crop variety
* Record planting date
* Record expected harvest date
* View crop information

Field Activities

Provides tracking of agricultural activities such as:

* Planting
* Weeding
* Cultivation
* Other field operations

Each activity can contain the field, crop, date, activity type, and description.

Irrigation Management

Provides:

* Irrigation records
* Irrigation date
* Water quantity
* Irrigation method
* Irrigation duration
* Field-based irrigation tracking

Fertilizer Management

Provides:

* Fertilizer records
* Fertilizer name
* Quantity
* Application date
* Application method
* Crop and field association

Crop Health Management

Provides:

* Crop health monitoring
* Health status
* Disease identification
* Pest detection
* Observations
* Health history

Crop Treatment Management

Provides:

* Treatment records
* Treatment type
* Treatment name
* Quantity
* Application date
* Treatment description
* Crop and field association

Harvest Management

Provides:

* Harvest records
* Harvest date
* Harvest quantity
* Measurement unit
* Product quality
* Crop and field association

Sales Management

Provides:

* Agricultural sales records
* Crop information
* Quantity sold
* Price information
* Buyer information
* Sale date
* Revenue tracking

Dashboard and Reports

Provides a consolidated view of the agriculture system, including information such as:

* Total farms
* Total fields
* Total crops
* Field activities
* Irrigation records
* Fertilizer records
* Crop health records
* Crop treatments
* Harvest records
* Sales information

6. Project Structure

A typical project structure is:

smart_agriculture/
│
├── app/
│   ├── main.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── farm.py
│   │   ├── field.py
│   │   ├── crop.py
│   │   ├── field_activity.py
│   │   ├── irrigation.py
│   │   ├── fertilizer.py
│   │   ├── crop_health.py
│   │   ├── crop_treatment.py
│   │   ├── harvest.py
│   │   └── sale.py
│   │
│   ├── schemas/
│   │   ├── user.py
│   │   ├── farm.py
│   │   ├── field.py
│   │   ├── crop.py
│   │   └── ...
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── farms.py
│   │   ├── fields.py
│   │   ├── crops.py
│   │   ├── field_activities.py
│   │   ├── irrigation.py
│   │   ├── fertilizers.py
│   │   ├── crop_health.py
│   │   ├── crop_treatments.py
│   │   ├── harvests.py
│   │   ├── sales.py
│   │   └── dashboard.py
│   │
│   └── utils/
│       ├── security.py
│       └── dependencies.py
│
├── tests/
│   ├── test_auth.py
│   ├── test_farms.py
│   ├── test_fields.py
│   ├── test_crops.py
│   └── ...
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── database file

7. Installation

Clone or download the project and navigate to the project directory.

Create a virtual environment:

python -m venv venv

Activate the virtual environment on Windows PowerShell:

.\venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

8. Environment Configuration

Create a .env file in the project root.

Example:

DATABASE_URL=sqlite:///./smart_agriculture.db
SECRET_KEY=smart-agriculture-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

For production, a strong secret key should be used instead of the development secret key.

9. Database Setup

The application uses SQLAlchemy ORM for database operations.

If SQLite is configured, the database file will be created in the project directory when the application initializes the database.

Make sure all models are imported before creating database tables so SQLAlchemy registers all models correctly.

10. Run the Application

Start the FastAPI server using:

uvicorn app.main:app --reload

The application will normally be available at:

http://127.0.0.1:8000

11. API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

Swagger UI can be used to test all available API endpoints.

12. Authentication Workflow

Step 1: Register a user

POST /api/v1/auth/register

Example:

{
"username": "admin",
"email": "[admin@gmail.com](mailto:admin@gmail.com)",
"password": "Admin@123",
"role": "admin"
}

Step 2: Login

POST /api/v1/auth/login

Example:

{
"username": "admin",
"password": "Admin@123"
}

The API returns a JWT access token.

Step 3: Authorize

Use the returned access token in Swagger's Authorize option.

Provide the token using Bearer authentication.

Step 4: Verify the current user

GET /api/v1/auth/me

This verifies that authentication is working correctly.

13. End-to-End Demonstration Workflow

The recommended demonstration sequence is:

1. Register user
2. Login
3. Authorize using JWT
4. Verify current user
5. Create farm
6. Create field under the farm
7. Create crop under the field
8. Create field activity
9. Create irrigation record
10. Create fertilizer record
11. Create crop health record
12. Create crop treatment record
13. Create harvest record
14. Create sales record
15. View dashboard and reports

The IDs returned from each creation request should be reused in subsequent requests.

Example relationship:

Farm
→ Field
→ Crop
→ Field Activity
→ Irrigation
→ Fertilizer
→ Crop Health
→ Crop Treatment
→ Harvest
→ Sale

14. Example Demonstration Data

Farm:

{
"name": "Green Valley Farm",
"location": "Thiruvallur, Tamil Nadu",
"area": 25.5
}

Field:

{
"name": "North Field",
"farm_id": 1,
"area": 10.5,
"soil_type": "Loamy"
}

Crop:

{
"name": "Tomato",
"variety": "Hybrid",
"field_id": 1,
"planting_date": "2026-08-14",
"expected_harvest_date": "2026-11-14"
}

Field Activity:

{
"field_id": 1,
"crop_id": 1,
"activity_type": "Planting",
"activity_date": "2026-08-14",
"description": "Hybrid tomato seedlings planted"
}

Irrigation:

{
"field_id": 1,
"irrigation_date": "2026-08-15",
"water_quantity": 5000,
"irrigation_method": "Drip",
"duration_minutes": 60
}

Fertilizer:

{
"field_id": 1,
"crop_id": 1,
"fertilizer_name": "NPK 10-26-26",
"quantity": 20,
"application_date": "2026-08-18",
"application_method": "Soil Application"
}

Crop Health:

{
"crop_id": 1,
"field_id": 1,
"health_status": "Needs Attention",
"disease": "Leaf Spot",
"pest_detected": true,
"observation": "Small spots observed on leaves",
"recorded_date": "2026-08-25"
}

Crop Treatment:

{
"crop_id": 1,
"field_id": 1,
"treatment_type": "Pesticide",
"treatment_name": "Neem Oil",
"quantity": 2,
"application_date": "2026-08-26",
"description": "Applied to control leaf spot and pests"
}

Harvest:

{
"crop_id": 1,
"field_id": 1,
"harvest_date": "2026-11-14",
"quantity": 850,
"unit": "kg",
"quality": "Grade A"
}

Sales:

{
"crop_id": 1,
"quantity": 500,
"price_per_unit": 40,
"buyer_name": "ABC Vegetables",
"sale_date": "2026-11-15"
}

The exact request fields should always be verified against the project's Swagger schema before submitting requests.

15. API Status Codes

The API uses standard HTTP status codes.

200 OK

* Successful GET or update request

201 Created

* Successful resource creation

400 Bad Request

* Invalid business input
* Duplicate username/email
* Invalid role
* Other application-level validation failures

401 Unauthorized

* Missing or invalid authentication token
* Invalid or expired JWT

403 Forbidden

* Authenticated user does not have the required role
* Inactive account

404 Not Found

* Requested resource does not exist

422 Unprocessable Entity

* Request body does not match the Pydantic schema

500 Internal Server Error

* Unexpected server-side error

16. Security Features

The project includes:

* Password hashing using Bcrypt
* JWT-based authentication
* Protected API endpoints
* Role-based authorization
* Active user verification
* Token expiration
* Input validation using Pydantic

Passwords are never stored as plain text.

17. Testing

Run the test suite using:

pytest -v

For a detailed test run:

pytest -v -s

The tests should cover important modules such as:

* Authentication
* Farms
* Fields
* Crops
* Field activities
* Irrigation
* Fertilizer
* Crop health
* Crop treatment
* Harvest
* Sales
* Dashboard

18. Error Handling

The application uses FastAPI HTTPException and standard HTTP status codes to provide meaningful API errors.

Examples include:

Invalid credentials:

{
"detail": "Invalid username or password"
}

Invalid role:

{
"detail": "Invalid role"
}

Duplicate user:

{
"detail": "Username or email already exists"
}

Invalid token:

{
"detail": "Invalid or expired token"
}

19. API Testing Tools

The APIs can be tested using:

* Swagger UI
* Postman
* Thunder Client
* Pytest

Swagger UI is recommended for the final demonstration because it provides an interactive view of the API endpoints and authentication.

20. Final Demonstration

The final demonstration should show the complete lifecycle of an agricultural operation:

Authentication
→ Farm Creation
→ Field Creation
→ Crop Creation
→ Field Activities
→ Irrigation
→ Fertilizer Usage
→ Crop Health Monitoring
→ Crop Treatment
→ Harvest
→ Sales
→ Dashboard and Reports

This demonstrates how the system connects different agricultural operations into one centralized farm management platform.

21. Future Enhancements

Possible future improvements include:

* Weather API integration
* IoT sensor integration
* Real-time soil moisture monitoring
* Automated irrigation
* Crop disease detection using machine learning
* Fertilizer recommendations
* SMS and email notifications
* Advanced analytics
* Mobile application
* Cloud deployment
* PostgreSQL production database
* Redis-based background processing
* Role-specific dashboards

22. Conclusion

The Smart Agriculture & Farm Management System provides a structured backend solution for managing agricultural operations through RESTful APIs.

By combining FastAPI, SQLAlchemy, Pydantic, JWT authentication and role-based authorization, the application provides a secure and scalable foundation for managing farms, fields, crops, agricultural activities, resources, crop health, harvesting and sales.

The project demonstrates the complete lifecycle of farm management from cultivation planning to final agricultural sales.
