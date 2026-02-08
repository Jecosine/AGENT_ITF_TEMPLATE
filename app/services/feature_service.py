"""示例功能服务，演示配置使用。"""

import logging

from config.settings import config

logger = logging.getLogger(__name__)


class FeatureService:
    """演示如何在业务层读取配置。"""

    def is_feature_enabled(self) -> bool:
        """读取配置并返回。"""
        enabled = config.feature_enabled
        logger.info("FeatureService: feature_enabled=%s", enabled)
        return enabled
