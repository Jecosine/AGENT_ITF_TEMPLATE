"""Agent 服务逻辑。"""

from typing import Any, Dict, List

import logging

from app.infra.llm_client import LLMClient

logger = logging.getLogger(__name__)


class AgentService:
    """提供 Agent 核心对话能力。"""

    def __init__(self) -> None:
        self.llm = LLMClient()

    async def chat(self, message: str) -> Dict[str, Any]:
        """非流式接口：等待 LLM 返回整段结果再交给调用方。"""
        logger.info("AgentService.chat 开始处理")
        messages: List[Dict[str, str]] = [{"role": "user", "content": message}]
        try:
            result = await self.llm.chat_completion(messages)
            logger.debug("LLM 返回结果 %s", result)
            return result
        except Exception as exc:
            logger.error("LLM 调用失败", exc_info=True)
            return {"content": f"Echo: {message}", "usage": None, "model": "fallback"}

    async def chat_stream(self, message: str):
        """流式接口：逐 chunk 发送，适合长文本与实时反馈。"""
        logger.info("AgentService.chat_stream 开始流式处理")
        messages: List[Dict[str, str]] = [{"role": "user", "content": message}]
        async for chunk in self.llm.chat_completion_stream(messages):
            logger.debug("LLM chunk %s", chunk)
            yield chunk
