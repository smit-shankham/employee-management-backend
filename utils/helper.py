"""Response helpers."""

from typing import Any, Optional

from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse

from .validator import validator


def success(
    key: str,
    data: Optional[Any] = None,
) -> JSONResponse:
    """Build success response."""
    template = validator.success(key)

    if not template:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": f"Missing success response key: {key}",
                "data": jsonable_encoder(data),
            },
        )

    response = template.copy()

    if data is not None:
        response["data"] = jsonable_encoder(data)

    return JSONResponse(
        status_code=response.get("code", 200),
        content=response,
    )


def error(
    key: str,
    detail: Optional[Any] = None,
) -> JSONResponse:
    """Build error response."""
    template = validator.error(key)

    if not template:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": f"Missing error response key: {key}",
            },
        )

    response = template.copy()

    if detail is not None:
        response["detail"] = detail

    return JSONResponse(
        status_code=response.get("code", 400),
        content=response,
    )
