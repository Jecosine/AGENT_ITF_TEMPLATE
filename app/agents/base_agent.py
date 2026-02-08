"""Base agent class."""

from typing import Any, Dict


class BaseAgent:
    def __init__(self, name: str) -> None:
        self.name = name

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError
