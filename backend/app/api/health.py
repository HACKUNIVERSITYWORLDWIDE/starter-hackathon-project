from typing import Annotated

from fastapi import APIRouter, Depends, Request

from app.core.config import Settings, get_settings
from app.schemas.health import HealthResponse

router = APIRouter(tags=["system"])


@router.get("/health", summary="Service health")
def read_health(
    request: Request, settings: Annotated[Settings, Depends(get_settings)]
) -> HealthResponse:
    return HealthResponse(
        service=request.app.title,
        version=request.app.version,
        environment=settings.environment,
    )
