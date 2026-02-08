# AI 辅助开发 Skills

本文件面向算法同学，结合模板已有文档与代码结构，提供可直接执行的开发技能清单。

## Skill 1：项目初始化与本地启动
目标：快速启动可用的 FastAPI Agent 服务模板。
- 目录位置：`app/`、`config/`、`docs/`、`tests/`、`k8s/`。
- 安装依赖：`requirements.txt` 或 `pyproject.toml`。
- 启动命令：`uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`。
- 验证入口：`/api/health` 与 `http://localhost:8000/docs`。
- 日志默认输出到控制台，必要时配置 `LOG_FILE` 写文件。

## Skill 2：新增 HTTP 接口（非流式/流式）
目标：快速新增业务接口并保证文档自动生成。
- 模型定义：`app/models/request.py` 与 `app/models/response.py`。
- 路由编写：`app/routers/`，只处理参数校验与调用 service。
- 业务实现：`app/services/`，负责组合 Agent/工具。
- 注册路由：`app/main.py` 中 `app.include_router(...)`。
- 流式接口：使用 `StreamingResponse`，采用 SSE 格式输出 `data: ...\n\n`。
- 非流式接口：一次性返回完整结构化结果。

参考：
- `app/routers/agents.py` 中 `/api/chat` 与 `/api/chat/stream`。

## Skill 3：新增配置并在 service 中使用
目标：新增配置项并在业务逻辑中读取。
- 配置位置：`config/settings.py`。
- 环境变量：`.env.example` 中同步新增。
- 业务读取：在 service 内部直接访问 `config.xxx`。

参考：
- `config/settings.py` 中 `feature_enabled` 示例。
- `app/services/feature_service.py` 的读取方式。

## Skill 4：集成外部工具与 MCP Client
目标：把可复用工具封装成 infra 组件，并在 service 组合调用。
- 外部客户端：放在 `app/infra/`。
- MCP 工具客户端：放在 `app/infra/mcp_tools/`。
- 业务调用：`app/services/mcp_service.py` 负责组合与日志。
- 路由入口：`app/routers/mcp.py` 提供 `/api/mcp/tool`。

参考：
- `app/infra/mcp_tools/mcp_client.py`
- `app/services/mcp_service.py`
- `app/routers/mcp.py`

## Skill 5：统一日志与 Request ID
目标：让每个请求都有统一日志、方便排查。
- 日志配置：`LOG_LEVEL`、`LOG_TO_CONSOLE`、`LOG_FILE`。
- Request ID：自动生成 `X-Request-Id`，写入日志字段 `request_id`。
- 日志写法：在 router/service 中 `logger.info/debug/error`。

参考：
- `app/utils/logger.py`
- `app/main.py` 的 `RequestIdMiddleware`

## Skill 6：调试与问题排查
目标：快速定位 500、超时、流式异常。
- 日志优先：先看控制台或文件日志。
- 断点调试：`breakpoint()` + VSCode 启动配置。
- 流式排查：`curl -N` 检查 SSE `data:` 是否连续。
- MCP 调试：调用 `/api/mcp/tool` 查看日志与返回。

参考：
- `docs/DEBUG.md`

## Skill 7：目录规范与职责划分
目标：把代码放在正确位置，避免混乱。
- `app/routers/`：HTTP 接口
- `app/models/`：请求/响应模型
- `app/services/`：业务逻辑
- `app/agents/`：Agent 实现
- `app/infra/`：外部依赖与工具
- `config/`：配置

参考：
- `docs/DIRECTORY.md`

## Skill 8：部署与交付（Docker / K8s）
目标：快速交付可运行服务。
- Docker：`Dockerfile` + `docker-compose.yml`。
- K8s：`k8s/deployment.yaml` + `k8s/service.yaml` + `k8s/ingress.yaml`。
- Secret：`LLM_API_KEY` 建议使用 K8s Secret。

参考：
- `docs/DEPLOYMENT.md`
