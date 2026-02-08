# 部署说明（Docker / Kubernetes）

## Docker
### 方式一：Dockerfile
```bash
# 构建镜像
docker build -t agent-service:latest .

# 运行容器
docker run --rm -p 8000:8000 --env-file .env.example agent-service:latest
```

### 方式二：docker-compose
```bash
docker compose up --build
```

访问：`http://localhost:8000/docs`

## Kubernetes
### 1. 准备镜像
```bash
# 本地构建镜像
docker build -t agent-service:latest .

# 如果使用集群，请按需要推送到镜像仓库
```

### 2. 创建配置
```bash
kubectl apply -f k8s/configmap.yaml
```

如需 LLM API Key，请创建 Secret：
```bash
kubectl create secret generic agent-service-secrets \
  --from-literal=LLM_API_KEY=your_key_here
```

### 3. 部署服务
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
```

### 4. 访问
- 集群内访问：`http://agent-service` (ClusterIP)
- Ingress 示例域名：`http://agent-service.local`

> 如需域名解析，请在本地 hosts 或 DNS 中添加映射。
