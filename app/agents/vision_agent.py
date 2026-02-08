"""Vision agent example."""

from typing import Any, Dict

from app.agents.base_agent import BaseAgent


class VisionAgent(BaseAgent):
    def __init__(self) -> None:
        super().__init__("vision")

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        return {"agent": self.name, "output": "vision result (example)"}
