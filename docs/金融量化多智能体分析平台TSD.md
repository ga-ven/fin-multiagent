**金融量化多智能体分析平台 TSD（技术方案设计） - 调整版**

**文档版本** 1.1
**项目名称** 金融量化多智能体分析平台 (FinMultiAgent-MVP)
**技术负责人** [待填写]
**最后更新** 2025-12-02

**调整说明**：本版技术方案根据要求，将部分外部技术栈调整为更适合国内环境或指定替代方案，核心架构与设计思想保持不变。

**1. 技术架构总览**

本项目采用“微服务化智能体”架构，以LangGraph为编排核心，将每个智能体节点构建为可独立开发、测试的模块。系统通过清晰定义的`AgentState`进行通信，并利用Docker容器化确保环境一致性。

**1.1 架构目标**
- **模块化**：每个智能体（Agent）职责单一，便于迭代和维护。
- **可编排**：使用LangGraph定义并执行复杂的、带状态的协作工作流。
- **可观测**：集成主流日志与追踪方案，实现关键链路监控与调试。
- **易部署**：使用Docker Compose一键部署所有服务，实现环境隔离。

**1.2 技术栈选型（调整后）**

| 类别 | 技术选型 | 说明 |
| :--- | :--- | :--- |
| **核心框架** | LangGraph, LangChain | LangGraph实现工作流编排，LangChain作为智能体基础框架。 |
| **开发与包管理** | uv | 替代pip/pipenv/poetry，提供极速的依赖解析和虚拟环境管理。 |
| **编程语言** | Python 3.11+ | 生态丰富，是AI/量化领域的主流语言。 |
| **大模型** | 豆包大模型 (API) | 作为核心推理与生成模型。需关注其Token限制与金融领域表现。 |
| **外部数据与工具** | yfinance, akshare, **DuckDuckGo Search**, 自定义MCP Server | 获取市场数据、新闻（通过DuckDuckGo），并通过MCP协议标准化工具暴露。 |
| **向量存储/记忆** | Chroma (轻量级) | 用于存储会话历史，实现短期记忆。 |
| **部署与容器化** | Docker, Docker Compose | 实现应用、依赖和服务的标准化打包与编排。 |
| **监控与追溯** | **LangChain Callbacks, Logging, 可选Prometheus/Grafana** | 使用LangChain回调进行基础追踪，结合结构化日志。可扩展至专业监控栈。 |
| **API服务** | FastAPI | 为系统提供轻量级REST API接口。 |

**2. 系统核心模块设计**

**2.1 项目结构与模块划分**
*(此部分结构不变，具体文件内的实现将调整)*

**2.2 核心数据流与状态设计**
*(`AgentState` 定义保持不变，是系统通信的基石)*

**2.3 智能体节点详细设计（调整要点）**

1.  **Supervisor Agent (调度员)**
    - **职责**：任务规划、路由与流程控制。
    - **调整**：提示词设计需适配豆包大模型的理解与输出格式，确保其能稳定输出包含 `next` 和 `current_task` 的JSON。

2.  **Data Engineer Agent (数据工程师)**
    - **职责**：统一数据获取与预处理。
    - **关键工具调整 (`app/tools/data_tools.py`)**：
        ```python
        def fetch_stock_data(symbol: str, period: str=”1mo”) -> dict:
            “”“使用 yfinance 获取股票行情数据。”“”
            # ... 实现 ... (可保留，yfinance数据源可访问)
            
        def search_financial_news(query: str, max_results: int=10) -> list:
            “”“使用 DuckDuckGo Search 获取金融新闻/信息。”“”
            # 实现需使用 `duckduckgo-search` 库或 `requests` 调用DDG HTML/API
            # 注意：需处理HTML解析或API限制，结果质量需评估。
            
        def get_financial_statements(symbol: str) -> dict:
            “”“使用 akshare 获取基本面数据。”“”
            # ... 实现 ... (可保留，akshare为国内库)
        ```
    - **MCP集成**：`app/tools/mcp_server.py` 将调整后的工具封装为MCP Server。

3.  **Quant Analyst Agents (量化分析师团队)**
    - **基本面/技术面分析师**：工具函数基本不变，依赖`akshare`, `TA-Lib`等。
    - **情绪面分析师调整**：
        - **方案A（本地模型）**：继续使用 `transformers` 库的轻量级预训练模型进行中文文本情感分析。
        - **方案B（大模型API）**：调用豆包大模型的API进行情感分析，准确性可能更高，但增加成本和延迟。

4.  **Reporter Agent (报告生成员)**
    - **职责**：综合所有分析结果，生成结构化报告并直接回答用户。
    - **调整**：提示词模板需针对豆包大模型进行优化，引导其生成符合格式要求的金融报告。

**3. LangGraph 工作流实现**
*(工作流逻辑与图结构完全不变，仅智能体内部实现调整)*

**4. 开发、构建与部署**

**4.1 初始化与依赖管理 (uv)**
1.  安装uv: `pip install uv`
2.  创建项目并初始化虚拟环境。
3.  调整`pyproject.toml`依赖：
    ```toml
    [project]
    dependencies = [
        “langgraph==0.0.*”,
        “langchain-core”,
        “langchain-community”,
        # “langchain-openai”, # 移除
        # 添加豆包LangChain集成（若官方未提供，需自定义LLM封装）或使用通用HTTPAILLM
        “fastapi”,
        “uvicorn[standard]”,
        “pydantic”,
        “yfinance”,
        “akshare”,
        # “tavily-python”, # 移除
        “duckduckgo-search”, # 新增
        “requests”, # 用于可能的数据获取
        “beautifulsoup4”, # 用于解析DDG搜索结果
        “ta-lib”,
        “chromadb”,
        “python-dotenv”,
        “transformers”, # 情感分析备选
        “torch”, # 情感分析备选
    ]
    ```
4.  安装依赖：`uv sync`

**4.2 Docker化配置**
*(Dockerfile 和 docker-compose.yml 示例不变，仅依赖内容随之调整)*

**4.3 环境配置与密钥管理**
创建 `.env` 文件：
```bash
# 大模型 (豆包)
DOUBAO_API_KEY=...
DOUBAO_BASE_URL=... # 若提供

# 移除了 OPENAI_API_KEY, TAVILY_API_KEY 等

# LangSmith (若决定不使用，可移除相关配置)
# LANGCHAIN_API_KEY=...
# LANGCHAIN_TRACING_V2=true
# LANGCHAIN_PROJECT=FinMultiAgent-MVP

# 应用自身配置
LOG_LEVEL=INFO
# 其他...
```

**5. 测试、监控与上线**

**5.1 测试策略**
*(策略不变，具体mock对象变为豆包大模型和DuckDuckGo搜索的响应)*

**5.2 可观测性与监控（调整后）**
- **LangChain Callbacks**：使用 `ConsoleCallbackHandler` 或 `FileCallbackHandler` 在开发和测试阶段进行基础链式追踪。
- **结构化日志**：使用Python `logging` 模块，在关键节点（如状态转换、工具调用）输出JSON格式日志，便于ELK等工具收集。
- **API监控**：在FastAPI层添加中间件，记录请求/响应时间、状态码。可集成 `prometheus-client` 暴露指标，供Prometheus拉取。
- **简化方案**：初期可重点依赖详细的文件日志和标准输出，在Docker Compose中统一收集。

**5.3 上线步骤**
*(步骤不变)*

**6. 演进与优化方向**

1.  **性能与成本优化**：
    - **缓存**：对DuckDuckGo搜索结果、频繁请求的金融数据进行本地缓存，减少调用和提升速度。
    - **模型调度**：评估豆包不同版本模型的成本与性能，对复杂推理和简单摘要任务进行区分调用。
2.  **数据源增强**：
    - **备用搜索**：集成百度搜索API或其他国内商业金融信息API作为DuckDuckGo的补充或升级。
    - **专业数据**：考虑接入Wind、同花顺等专业金融数据终端的API（如有权限）。
3.  **稳定性与可靠性**：
    - **重试与降级**：为所有外部API调用（豆包、数据源）添加指数退避重试机制。当主要搜索源失效时，降级至备用数据源或返回缓存。
    - **输入过滤与验证**：加强对用户输入和外部数据的安全检查与清洗，防止提示词注入或脏数据影响分析。

---
**附录：快速启动清单（调整版）**

1.  `uv init fin-multiagent-mvp && cd fin-multiagent-mvp`
2.  配置 `pyproject.toml`（使用调整后的依赖列表）和 `Dockerfile`。
3.  编写核心 `AgentState` 和 `master_graph.py` 骨架。
4.  实现 `tools/` 下的基础数据工具，重点是集成 `akshare` 和 **DuckDuckGo搜索**。
5.  实现豆包大模型的LangChain自定义封装（`app/llm/doubao_llm.py`）。
6.  实现第一个Supervisor和Data Engineer智能体，连接成简单工作流，并测试豆包LLM的调用。
7.  通过 `uv run` 本地测试基础流程。
8.  `docker-compose up` 进行容器化验证，观察日志输出。