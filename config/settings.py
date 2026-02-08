"""应用配置与示例。"""

from __future__ import annotations

import os
from typing import List

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class LLMConfig(BaseModel):
    # LLM 相关的基本配置
    api_key: str = Field(default="", description="LLM API key")
    base_url: str = Field(default="https://api.openai.com/v1", description="LLM base URL")
    model: str = Field(default="gpt-4o-mini", description="默认模型")
    temperature: float = Field(default=0.7, description="采样温度")


class ImageConfig(BaseModel):
    # 图片处理的配置
    max_size_mb: int = Field(default=10, description="最大图片尺寸（MB）")
    allowed_formats: List[str] = Field(
        default=["jpg", "jpeg", "png"], description="允许的图片格式"
    )


class AgentServiceConfig(BaseModel):
    # 服务级别的配置项
    project_name: str = Field(default="Agent Service", description="项目名称")
    debug: bool = Field(default=True, description="调试开关")

    llm: LLMConfig = Field(default_factory=LLMConfig, description="LLM 配置")
    image: ImageConfig = Field(default_factory=ImageConfig, description="图片配置")

    log_level: str = Field(default="INFO", description="日志等级")
    log_to_console: bool = Field(default=True, description="是否输出控制台日志")
    log_file: str = Field(default="", description="日志文件路径（空代表不写文件）")

    rate_limit_enabled: bool = Field(default=False, description="是否启用限流")
    cache_ttl: int = Field(default=300, description="缓存过期时间（秒）")
    mcp_tool_url: str = Field(default="", description="MCP 工具地址")
    mcp_timeout_seconds: int = Field(default=10, description="MCP 调用超时（秒）")
    feature_enabled: bool = Field(default=False, description="示例功能开关")

    @classmethod
    def from_env(cls) -> "AgentServiceConfig":
        return cls(
            project_name=os.getenv("PROJECT_NAME", "Agent Service"),
            debug=os.getenv("DEBUG", "true").lower() == "true",
            llm=LLMConfig(
                api_key=os.getenv("LLM_API_KEY", ""),
                base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1"),
                model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
                temperature=float(os.getenv("LLM_TEMPERATURE", "0.7")),
            ),
            image=ImageConfig(
                max_size_mb=int(os.getenv("IMAGE_MAX_SIZE_MB", "10")),
                allowed_formats=os.getenv("IMAGE_ALLOWED_FORMATS", "jpg,jpeg,png").split(
                    ","
                ),
            ),
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            log_to_console=os.getenv("LOG_TO_CONSOLE", "true").lower() == "true",
            log_file=os.getenv("LOG_FILE", ""),
            mcp_tool_url=os.getenv("MCP_TOOL_URL", ""),
            mcp_timeout_seconds=int(os.getenv("MCP_TIMEOUT_SECONDS", "10")),
            feature_enabled=os.getenv("FEATURE_ENABLED", "false").lower() == "true",
        )


config = AgentServiceConfig.from_env()
