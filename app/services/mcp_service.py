"""MCP 相关的业务示例。"""

import logging

from typing import Dict, Any

from app.infra.mcp_tools.mcp_client import MCPClient

logger = logging.getLogger(__name__)


class MCPService:
    """展示如何在服务层调用 MCP 工具。"""

    def __init__(self) -> None:
        self.client = MCPClient()

    async def invoke_tool(self, tool_name: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """封装具体 MCP 调用逻辑。"""
        logger.info("MCPService.invoke_tool 调用工具 %s", tool_name)
        result = await self.client.call(tool_name, payload)
        logger.debug("工具 %s 返回 %s", tool_name, result)
        return result
