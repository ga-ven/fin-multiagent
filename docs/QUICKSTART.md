# 快速启动指南

## 前置要求

- Python 3.11+
- uv 包管理器
- 豆包大模型API密钥（火山引擎）

## 步骤1：安装uv

```bash
pip install uv
```

## 步骤2：安装依赖

```bash
cd fin-multiagent-mvp
uv sync
```

## 步骤3：配置环境变量

`.env` 文件已包含配置，确认API密钥正确：

```bash
ARK_API_KEY=你的密钥
ARK_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
ARK_MODEL=deepseek-v3-1-terminus
```

## 步骤4：运行测试

```bash
# 基础功能测试
uv run python test_basic.py

# 完整分析测试
uv run python main.py
```

## 步骤5：启动API服务

```bash
uv run python api.py
```

访问 http://localhost:8000/docs 查看API文档

## API调用示例

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "分析AAPL苹果公司的投资价值"}'
```

## Docker部署

```bash
docker-compose up --build
```

## 常见问题

### Q: 依赖安装失败？
A: 确保使用Python 3.11+，某些包（如ta-lib）可能需要系统级依赖。

### Q: API调用失败？
A: 检查 `.env` 中的API密钥和网络连接。

### Q: 数据获取失败？
A: yfinance需要网络访问，akshare主要支持A股数据。

## 下一步

- 查看 `ARCHITECTURE.md` 了解系统架构
- 修改 `app/agents/` 中的智能体逻辑
- 扩展 `app/tools/` 添加更多数据源
- 调整 `app/graph/master_graph.py` 优化工作流
