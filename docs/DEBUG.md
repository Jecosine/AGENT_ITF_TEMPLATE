# Debug 调试指南（详细版）

本手册适用于你开发新功能时的快速定位问题流程。

## 1. 启动服务（推荐方式）
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

访问：`http://localhost:8000/docs`

## 2. 常见问题排查路径

### 2.1 接口 500
1. 查看日志输出（控制台或日志文件）
2. 检查栈信息定位到哪一行
3. 在对应函数加 `print` 或日志
4. 加断点复现

### 2.2 接口超时
1. 确认是否外部 LLM / 工具调用超时
2. 检查 `app/infra/` 调用是否阻塞
3. 简化逻辑逐步排查

### 2.3 流式 vs 非流式行为
1. 非流式：`chat` 函数会等待 `LLMClient.chat_completion` 完整返回，确认 `AgentService.chat` 中没有同步 I/O。
2. 流式：`chat_stream` 通过 `StreamingResponse` 持续产出，新增日志 `logger.debug("chunk ...")` 来证实每次 `yield` 前 chunk 都有数据。
3. 如果客户端无法及时收到 SSE 数据，使用 `curl -N` 观察 `data:` 行是否连续；否则进一步排查外部 LLM 是否分页发送。

### 2.3 数据格式错误
1. 查看 Pydantic 报错
2. 确保请求字段名/类型一致
3. 在 `app/models/` 增加字段校验

## 3. 断点调试

### 3.1 使用 `breakpoint()`
```python
@router.post("/chat")
async def chat(request: ChatRequest):
    breakpoint()
    return {"ok": True}
```

### 3.2 VSCode 配置
`.vscode/launch.json` 示例：
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: FastAPI",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": ["app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"],
      "justMyCode": false
    }
  ]
}
```

## 4. 使用日志进行调试

### 4.1 开启 DEBUG
在 `.env` 中：
```bash
LOG_LEVEL=DEBUG
LOG_TO_CONSOLE=true
LOG_FILE=./logs/app.log
```

### 4.2 代码中使用
```python
import logging
logger = logging.getLogger(__name__)

logger.info("开始处理")
logger.debug(f"输入参数: {payload}")
```

## 5. 请求调试技巧

### 5.1 curl 测试
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -H "X-Request-Id: demo-123" \
  -d '{"message": "你好"}'
```

### 5.2 流式 SSE 调试
```bash
curl -N -X POST "http://localhost:8000/api/chat/stream" \
  -H "Content-Type: application/json" \
  -H "X-Request-Id: demo-stream" \
  -d '{"message": "你好"}'
```
- 观察 `data:` 事件是否每次都包含 JSON，并且以双换行结束。
- 如果中间断流，在 `generate_stream` 添加 `logger.debug("yielding chunk: %s", chunk)` 进一步确认。

### 5.3 /docs 页面测试
- 打开 `http://localhost:8000/docs`
- 直接填写参数点击 Execute

## 6. 调试外部依赖

### 6.1 LLM 不返回
- 检查 `LLM_API_KEY`
- 确保 `LLM_BASE_URL` 可访问
- 在 `app/infra/llm_client.py` 添加日志

### 6.2 HTTP 工具调用失败
- 在 `app/infra/http_client.py` 打印请求与响应
- 检查网络与超时设置

## 7. 常用调试命令（pdb）
```text
n  -> 下一行
s  -> 进入函数
c  -> 继续执行
p  -> 打印变量
l  -> 查看上下文
q  -> 退出调试
```
### 6.3 MCP 工具调试
- 调用 `/api/mcp/tool` 并观察请求日志；如果没看到日志，确认路由是否注册。  
- MCP client 由 `app/services/mcp_service.py` 控制，可以在 `MCPService.invoke_tool` 增加 `logger.debug` 查看 payload。  
- 如果 MCP 服务器不可达，`MCPClient` 会返回 `status: error`，此时检查 `MCP_TOOL_URL` 与网络。  
