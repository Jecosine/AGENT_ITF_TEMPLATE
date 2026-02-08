"""MCP 工具调用接口。"""

from fastapi import APIRouter

import logging

from app.models.request import MCPToolRequest
from app.models.response import StandardResponse
from app.services.mcp_service import MCPService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/mcp/tool", response_model=StandardResponse)
async def call_tool(request: MCPToolRequest) -> StandardResponse:
    """对外提供 MCP 工具调用入口。"""
    service = MCPService()
    logger.info("/mcp/tool 收到请求 %s", request.tool_name)
    result = await service.invoke_tool(request.tool_name, request.payload)
    return StandardResponse(success=True, data=result)
