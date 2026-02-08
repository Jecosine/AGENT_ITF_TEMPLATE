"""简单的 MCP 工具客户端示例。"""

from typing import Any, Dict

import logging

from app.infra.http_client import HTTPClient
from config.settings import config

logger = logging.getLogger(__name__)


class MCPClient:
    """模拟连接到一个 MCP Server 的 HTTP 客户端。"""

    def __init__(self) -> None:
        self.http = HTTPClient()
        self.base_url = config.mcp_tool_url
        self.timeout = config.mcp_timeout_seconds

    async def call(self, tool: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """调用具体工具，并附带 task 信息。"""
        if not self.base_url:
            logger.warning("未配置 MCP_TOOL_URL，返回默认示例")
            return {"status": "noop", "tool": tool, "payload": payload}
        url = f"{self.base_url}/tools/{tool}"
        logger.info("调用 MCP 工具 %s -> %s", tool, url)
        try:
            return await self.http.call_tool(url, {"payload": payload, "timeout": self.timeout})
        except Exception as exc:
            logger.error("调用 MCP 失败：%s", exc, exc_info=True)
            return {"status": "error", "detail": str(exc)}

