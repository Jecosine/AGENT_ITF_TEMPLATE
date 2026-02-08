"""健康检查接口。"""

from fastapi import APIRouter

import logging

from app.models.response import StandardResponse

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health", response_model=StandardResponse)
async def health_check() -> StandardResponse:
    """返回应用运行状态，用于 readiness/liveness 探针。"""
    logger.debug("健康检查被调用")
    return StandardResponse(success=True, data={"status": "ok"})
