"""外部工具的 HTTP 客户端。"""

from typing import Any, Dict

import aiohttp


class HTTPClient:
    """基于 aiohttp 封装的异步 HTTP 客户端。"""

    def __init__(self) -> None:
        self.session = aiohttp.ClientSession()

    async def call_tool(self, tool_url: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """调用外部 HTTP 接口并返回 JSON。"""
        async with self.session.post(tool_url, json=params) as response:
            return await response.json()

    async def close(self) -> None:
        """关闭连接。"""
        await self.session.close()
