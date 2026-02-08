"""响应模型。"""

from typing import Any, Optional

from pydantic import BaseModel, Field


class StandardResponse(BaseModel):
    """标准响应结构。"""

    success: bool = Field(..., description="请求是否成功")
    data: Optional[Any] = Field(default=None, description="响应数据")
    message: Optional[str] = Field(default=None, description="响应说明")
    error: Optional[str] = Field(default=None, description="错误信息")
