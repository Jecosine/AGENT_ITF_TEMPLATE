"""请求模型。"""

from __future__ import annotations

from enum import Enum
from typing import Any, Dict

from pydantic import BaseModel, Field, field_validator


class AgentType(str, Enum):
    """Agent 类型枚举。"""

    CHAT = "chat"
    VISION = "vision"
    CODE = "code"


class ChatRequest(BaseModel):
    """聊天请求参数。"""

    message: str = Field(
        ..., min_length=1, max_length=2000, description="用户消息", examples=["你好"]
    )
    agent_type: AgentType = Field(default=AgentType.CHAT, description="Agent 类型")
    stream: bool = Field(default=False, description="是否使用流式返回")

    @field_validator("message")
    @classmethod
    def message_not_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("message 不能为空")
        return value.strip()


class ImageRequest(BaseModel):
    """图片任务请求。"""

    image_data: str = Field(
        ...,
        description="Base64 编码的图片",
        examples=["data:image/jpeg;base64,/9j/4AAQSkZJRg..."],
    )
    task: str = Field(default="describe", description="图片任务")


class MCPToolRequest(BaseModel):
    """调用 MCP 工具的请求。"""

    tool_name: str = Field(..., description="工具名称")
    payload: Dict[str, Any] = Field(default_factory=dict, description="工具参数")
