"""LLM 客户端封装（基于 litellm）。"""

from typing import Any, AsyncGenerator, Dict, List

import litellm

from config.settings import config


class LLMClient:
    """与 LLM 交互的客户端。"""

    def __init__(self) -> None:
        self.api_key = config.llm.api_key
        self.base_url = config.llm.base_url
        self.model = config.llm.model
        self.temperature = config.llm.temperature

    async def chat_completion(self, messages: List[Dict[str, Any]], **kwargs: Any) -> Dict[str, Any]:
        """非流式调用：一次性获取结果。"""
        response = await litellm.acompletion(
            model=self.model,
            messages=messages,
            api_key=self.api_key,
            base_url=self.base_url,
            temperature=self.temperature,
            **kwargs,
        )
        return {
            "content": response.choices[0].message.content,
            "usage": response.usage,
            "model": response.model,
        }

    async def chat_completion_stream(
        self, messages: List[Dict[str, Any]], **kwargs: Any
    ) -> AsyncGenerator[str, None]:
        """流式调用：逐 token 返回结果。"""
        response = await litellm.acompletion(
            model=self.model,
            messages=messages,
            stream=True,
            api_key=self.api_key,
            base_url=self.base_url,
            temperature=self.temperature,
            **kwargs,
        )
        async for chunk in response:
            delta = chunk.choices[0].delta
            if delta and getattr(delta, "content", None):
                yield delta.content
