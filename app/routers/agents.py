"""Agent 接口示例。"""

import json
import asyncio
import logging
from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.models.request import ChatRequest
from app.models.response import StandardResponse
from app.services.agent_service import AgentService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/chat", response_model=StandardResponse)
async def chat_non_stream(request: ChatRequest) -> StandardResponse:
    """
    Non-streaming chat response.

    FastAPI waits for the `service.chat` coroutine to resolve before
    serializing the response. The client receives one complete payload.
    This behavior suits short conversations or when you need the entire
    reply before proceeding.
    """
    logger.info("chat_non_stream 收到请求，stream=%s", request.stream)
    service = AgentService()
    result = await service.chat(request.message)
    return StandardResponse(success=True, data=result, message="ok")


@router.post("/chat/stream")
async def chat_stream(request: ChatRequest) -> StreamingResponse:
    """
    Streaming chat response.

    Produces a Server-Sent Events stream that forwards each chunk as it
    arrives from the LLM client. Good for long replies or real-time user
    feedback because the first token reaches the client quickly.
    """
    logger.info("chat_stream 开始流式接口：stream=%s", request.stream)
    service = AgentService()

    async def generate_stream():
        try:
            async for chunk in service.chat_stream(request.message):
                payload = json.dumps({"chunk": chunk})
                yield f"data: {payload}\n\n"
                await asyncio.sleep(0)
            yield f"data: {json.dumps({'done': True})}\n\n"
        except Exception as exc:
            yield f"data: {json.dumps({'error': str(exc)})}\n\n"

    return StreamingResponse(
        generate_stream(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"},
    )
