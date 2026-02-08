"""FastAPI 应用入口文件。"""

from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware

from config.settings import config
from app.routers import agents, health, image, mcp
from app.utils.logger import setup_logging
from app.utils.request_id import new_request_id, set_request_id

class RequestIdMiddleware(BaseHTTPMiddleware):
    """每个请求注入 request_id，并写回响应。"""

    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-Id") or new_request_id()
        set_request_id(request_id)
        response = await call_next(request)
        response.headers["X-Request-Id"] = request_id
        return response


def create_app() -> FastAPI:
    setup_logging(
        debug=config.debug,
        level=config.log_level,
        log_to_console=config.log_to_console,
        log_file=config.log_file,
    )

    app = FastAPI(
        title=config.project_name,
        description="FastAPI Agent 服务模板",
        version="0.1.0",
    )

    app.add_middleware(RequestIdMiddleware)

    app.include_router(health.router, prefix="/api", tags=["health"])
    app.include_router(agents.router, prefix="/api", tags=["agents"])
    app.include_router(image.router, prefix="/api", tags=["image"])
    app.include_router(mcp.router, prefix="/api", tags=["mcp"])

    return app


app = create_app()


