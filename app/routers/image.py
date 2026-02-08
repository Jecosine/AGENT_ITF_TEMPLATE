"""图片处理接口。"""

import base64
import logging

from fastapi import APIRouter, File, Form, UploadFile

from app.models.request import ImageRequest
from app.models.response import StandardResponse
from app.services.image_service import ImageService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/image/upload", response_model=StandardResponse)
async def upload_image(
    file: UploadFile = File(..., description="Image file"),
    task: str = Form("describe", description="Task"),
) -> StandardResponse:
    logger.info("upload_image 接收文件 %s", file.filename)
    if not file.content_type or not file.content_type.startswith("image/"):
        logger.error("文件格式错误：%s", file.content_type)
        return StandardResponse(success=False, error="只支持图片文件")

    contents = await file.read()
    image_base64 = base64.b64encode(contents).decode("utf-8")
    image_data = f"data:{file.content_type};base64,{image_base64}"

    service = ImageService()
    result = await service.process_image(image_data, task)
    return StandardResponse(success=True, data=result, message="ok")


@router.post("/image/base64", response_model=StandardResponse)
async def process_image_base64(request: ImageRequest) -> StandardResponse:
    logger.info("process_image_base64 任务 %s", request.task)
    service = ImageService()
    result = await service.process_image(request.image_data, request.task)
    return StandardResponse(success=True, data=result, message="ok")
