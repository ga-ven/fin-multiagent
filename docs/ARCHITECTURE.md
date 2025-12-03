# 项目架构说明

## 目录结构

```
fin-multiagent-mvp/
├── app/                          # 应用核心代码
│   ├── agents/                   # 智能体模块
│   │   ├── supervisor.py         # 调度员智能体
│   │   ├── data_engineer.py      # 数据工程师智能体
│   │   ├── analysts.py           # 分析师团队（基本面/技术面/情绪面）
│   │   └── reporter.py           # 报告生成员智能体
│   ├── graph/                    # LangGraph工作流
│   │   └── master_graph.py       # 主工作流定义
│   ├── llm/                      # 大模型集成
│   │   └── doubao_llm.py         # 豆包大模型封装
│   ├── tools/                    # 工具函数
│   │   └── data_tools.py         # 数据获取工具
│   └── state.py                  # 状态定义
├── main.py                       # 命令行入口
├── api.py                        # FastAPI服务
├── test_basic.py                 # 基础测试
├── pyproject.toml                # 项目配置
├── Dockerfile                    # Docker镜像
├── docker-compose.yml            # 容器编排
└── .env                          # 环境变量

```

## 工作流程

1. **用户输入** → Supervisor（任务规划）
2. **Supervisor** → Data Engineer（获取数据）
3. **Data Engineer** → Supervisor → Analysts（并行分析）
   - Fundamental Analyst（基本面）
   - Technical Analyst（技术面）
   - Sentiment Analyst（情绪面）
4. **Analysts** → Supervisor → Reporter（生成报告）
5. **Reporter** → 输出最终报告

## 核心组件

### AgentState
所有智能体共享的状态对象，包含：
- 用户查询
- 数据存储（股票数据、新闻、财务报表）
- 分析结果
- 最终报告

### LangGraph工作流
使用状态图编排智能体协作，支持条件路由和循环控制。

### 豆包大模型
通过火山引擎API调用，兼容OpenAI SDK接口。

## 使用方式

### 命令行
```bash
uv run python main.py
```

### API服务
```bash
uv run python api.py
# 访问 http://localhost:8000/docs
```

### Docker
```bash
docker-compose up --build
```
