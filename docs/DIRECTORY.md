# 目录职责说明

```
app/
  main.py          FastAPI 入口
  routers/         路由层（HTTP 接口）
  models/          Pydantic 请求/响应模型
  services/        业务逻辑与服务编排
  agents/          Agent 实现
  infra/           外部依赖与基础设施（LLM/HTTP 等）
  utils/           工具函数
config/
  settings.py      配置定义与加载
  agents_config.yaml  Agent 相关配置示例
k8s/               Kubernetes 资源清单

docs/              文档
requirements.txt   pip 依赖清单
pyproject.toml     现代 Python 工具链依赖与元数据
```

## 常见新增场景
- 新增接口：`app/routers/` + `app/models/` + `app/services/`
- 新增 Agent：`app/agents/`
- 新增外部工具客户端：`app/infra/`
- 新增配置：`config/settings.py`
