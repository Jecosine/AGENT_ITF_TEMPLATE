# FastAPI Agent Service Template

面向算法同学的轻量 FastAPI Agent 服务模板，支持快速原型与预研。

## 亮点
- 结构清晰：路由、模型、服务、Agent、基础设施分层
- Pydantic 模型：自动校验与文档生成
- 流式/非流式示例：SSE 响应
- 图片接口示例：上传与 Base64 处理
- 配置管理与 Debug 指南
- Docker / K8s 快速部署
- 测试用例与脚手架入口

## 目录结构
详见 `docs/DIRECTORY.md`。

## 本地运行
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

访问：`http://localhost:8000/docs`

## 依赖文件说明
- `requirements.txt`：面向 `pip` 的依赖清单，适合快速安装与 Docker 构建。
- `pyproject.toml`：PEP 621 标准依赖与元数据，适合 `uv`/`pip`/`poetry` 等现代工具链。

## 快速部署
部署方式与命令请看 `docs/DEPLOYMENT.md`。

## 测试与脚手架
- 测试说明：`docs/TESTING.md`
- 脚手架说明：`docs/SCAFFOLD.md`

## 文档
- `docs/DEBUG.md`：调试指南
- `docs/DIRECTORY.md`：目录职责说明
- `docs/AI_SKILLS.md`：AI 辅助开发技能说明
- `docs/DEV_GUIDE.md`：开发规范与指导

## 接口示例
### 非流式
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "你好"}'
```

### 流式
```bash
curl -N -X POST "http://localhost:8000/api/chat/stream" \
  -H "Content-Type: application/json" \
  -d '{"message": "你好"}'
```

### 图片上传
```bash
curl -X POST "http://localhost:8000/api/image/upload" \
  -F "file=@/path/to/image.jpg" \
  -F "task=describe"
```
