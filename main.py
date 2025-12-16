"""FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi.security import HTTPBearer
from typing import Dict, Any

from backend.database.database import Base, engine

from backend.router.auth.auth_routes import auth_router
from backend.router.employee.employee_routes import employee_router
from backend.router.department.departments_routes import department_router
from backend.router.employee_info.employee_info_routes import employee_info_router
from backend.router.project.project_routes import project_router


Base.metadata.create_all(bind=engine)

app: FastAPI = FastAPI(
    title="Employee Management System",
    version="1.0.0",
    description="FastAPI backend with JWT Bearer Authentication",
    redirect_slashes=False
)

security: HTTPBearer = HTTPBearer()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost",
        "http://localhost:3000",
        "http://localhost:8501",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(employee_router)
app.include_router(department_router)
app.include_router(employee_info_router)
app.include_router(project_router)


@app.get("/")
def root() -> Dict[str, str]:
    """Health check."""
    return {"message": "Backend running successfully!"}


def custom_openapi() -> Dict[str, Any]:
    """Customize OpenAPI schema with JWT support."""
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema: Dict[str, Any] = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "bearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }

    openapi_schema["security"] = [{"bearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi
