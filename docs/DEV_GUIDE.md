# 开发规范与指导

本文档帮助你快速理解模板的设计理念、规范与推荐的开发流程。

## 1. 模板设计理念

### 1.1 目标
- 让你用最少的工程知识就能跑起来并新增接口。
- 保持代码结构清晰，适合快速原型和预研。

### 1.2 结构原则
- 分层清晰：路由只负责 HTTP，业务逻辑在 service，Agent/Infra 做核心能力与外部依赖。
- 低心智负担：避免复杂依赖注入，直接实例化服务类。
- 自文档化：Pydantic 模型 + 注释即可自动生成 API 文档。

### 1.3 目录职责
- `app/routers/`：HTTP 接口定义
- `app/models/`：请求/响应模型
- `app/services/`：业务逻辑
- `app/agents/`：Agent 实现
- `app/infra/`：外部工具/LLM/HTTP 客户端
- `config/`：配置管理
- `docs/`：文档

## 2. 推荐开发流程（适用于大多数需求）

注意事项：新增依赖请在requirements.txt中及时更新

### 2.1 新增一个接口
1. 在 `app/models/request.py` 新增请求模型
2. 在 `app/services/` 新增业务逻辑
3. 在 `app/routers/` 新增路由
4. 在 `app/main.py` 注册路由（如果是新文件）
5. 在 `/docs` 页面测试

### 2.2 新增 Agent
1. 在 `app/agents/` 创建新 Agent 类
2. 在 `app/services/` 调用 Agent
3. 如果需要配置，在 `config/settings.py` 添加

### 2.3 新增外部工具
1. 在 `app/infra/` 封装客户端
2. 在 `app/services/` 里使用
3. 配置放到 `config/`

## 3. 常见开发场景示例

### 场景：新增业务接口
```python
# app/routers/new_feature.py
from fastapi import APIRouter
from app.models.request import ChatRequest
from app.services.agent_service import AgentService

router = APIRouter()

@router.post("/new-feature")
async def new_feature(request: ChatRequest):
    service = AgentService()
    return await service.chat(request.message)
```

### 场景：新增配置
```python
# config/settings.py
class AgentServiceConfig(BaseModel):
    # ...已有配置...
    feature_enabled: bool = Field(default=False)
```
```python
# service 里使用配置
from app.services.feature_service import FeatureService

service = FeatureService()
service.is_feature_enabled()
```

## 4. 统一日志规范

### 4.1 配置方式（环境变量）
- `LOG_LEVEL`: 日志级别（INFO/DEBUG/WARNING/ERROR）
- `LOG_TO_CONSOLE`: 是否输出到控制台（true/false）
- `LOG_FILE`: 日志文件路径（为空则不写文件）

示例：
```bash
LOG_LEVEL=DEBUG
LOG_TO_CONSOLE=true
LOG_FILE=./logs/app.log
```

### 4.2 使用方式（代码中）
```python
import logging

logger = logging.getLogger(__name__)

logger.info("业务开始")
logger.debug("调试信息")
logger.error("错误信息")
```

### 4.3 Request ID
- 每个请求都会自动生成 `X-Request-Id`，并写入日志字段 `request_id`。
- 客户端也可以手动传入 `X-Request-Id`，保持链路追踪一致。

### 4.4 推荐规范
- 关键流程：`info`
- 细节排查：`debug`
- 异常捕获：`error` 并带 `exc_info=True`

## 5. 调试建议
详见 `docs/DEBUG.md`。

## 6. 场景与目录映射

| 场景 | 推荐文件夹 | 说明 |
| --- | --- | --- |
| 新增可复用工具（如 HTTP/LLM/数据库等） | `app/infra/` | 这里是基础设施层，所有与外部服务交互的客户端都放在此，便于多个 service/agent 复用。 |
| 集成 MCP 工具 | `app/infra/mcp_tools/` 或类似命名空间 | 每个工具（calculator/web search/vision）封装成独立 client，提供统一的 `call` 接口，服务层按需组合。 |
| 业务组合逻辑（多 Agent/工具协作） | `app/services/` | 把工具与 Agent 组合成具体业务，service 只依赖已经封装好的 infra/agents。 |
| HTTP 接口 | `app/routers/` | 路由只做参数校验、调用 service，并返回标准响应，避免在这里写复杂的业务逻辑。 |
| Agent 实现 | `app/agents/` | 纯粹的 Agent 行为（如 `process`、`tool` 回调），service 负责协调并调用 Agent。 |
| 配置 | `config/` | 所有可配置项在此集中，`.env` + `pydantic` 模型确保可观察与可拓展。 |

## 7. MCP Server 使用指导

本模板也可以直接作为 MCP Server 仓库。关键适配点如下：

1. **统一入口**：模板已经提供 `app/routers/mcp.py`，通过 `MCPService` 调用 `app/infra/mcp_tools/mcp_client.py`。
2. **工具目录**：在 `app/infra/mcp_tools/` 里放置每个 MCP 工具的客户端（REST/gRPC/HTTP），可共享相同配置。
3. **配置扩展**：`config/settings.py` 增加 MCP 特有配置（例如工具地址、token、超时），并在 `.env.example` 中列出。
4. **日志/指标**：利用当前的 `request_id` + 日志封装，记录 MCP 请求链路；必要时把日志再暴露给 Prometheus/OTEL。
5. **部署**：继续使用当前 Docker/K8s 文件，mcp server 只需在 `Dockerfile` 中安装额外依赖（例如 `httpx`、`grpcio`）。

如果需要 MPC Server 的特殊路由模板或多工具超时策略，我可以继续补充 `app/routers/mcp.py` 与服务层逻辑。
