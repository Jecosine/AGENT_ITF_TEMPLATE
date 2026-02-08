"""图片处理示例服务。"""

from typing import Any, Dict

import logging

logger = logging.getLogger(__name__)


class ImageService:
    """提供简单的图片任务响应。"""

    async def process_image(self, image_data: str, task: str) -> Dict[str, Any]:
        """演示如何在 service 中写日志和返回结构化结果。"""
        logger.info("ImageService.process_image 接收任务 %s", task)
        result = {
            "task": task,
            "summary": "图像处理示例返回",
            "length": len(image_data),
        }
        logger.debug("ImageService 结果 %s", result)
        return result
