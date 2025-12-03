# 金融量化多智能体分析平台

基于LangGraph和豆包大模型的金融分析系统，采用多智能体协作架构。

## 功能特性

- 🤖 多智能体协作：Supervisor、数据工程师、分析师团队、报告生成员
- 📊 多维度分析：基本面、技术面、情绪面综合分析
- 🔄 LangGraph编排：清晰的状态管理和工作流控制
- 📄 报告自动保存：生成的分析报告自动保存为Markdown文件
- 🚀 快速部署：使用uv包管理器和Docker容器化

## 快速开始

### 1. 安装依赖

```bash
# 安装uv
pip install uv

# 同步依赖
cd fin-multiagent-mvp
uv sync
```

### 2. 配置环境变量

编辑 `.env` 文件，填入你的豆包API密钥。

### 3. 运行测试

```bash
# 基础测试
uv run python tests/test_basic.py

# 完整分析
uv run python main.py

# 启动API服务
uv run python api.py
```

### 4. Docker部署

```bash
docker-compose up --build
```

## 架构说明

系统采用LangGraph状态图编排多个智能体：

1. **Supervisor**: 任务调度和流程控制
2. **Data Engineer**: 获取股票数据、新闻、财务报表
3. **Analysts**: 基本面、技术面、情绪面分析师
4. **Reporter**: 综合生成投资分析报告

## API使用

```bash
# 分析并保存报告
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "分析AAPL苹果公司的投资价值", "save_report": true}'

# 仅分析不保存
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "分析AAPL苹果公司的投资价值", "save_report": false}'
```

## 报告管理

所有生成的分析报告自动保存在 `reports/` 目录中：
- 文件格式：Markdown (.md)
- 命名规则：`{股票代码}_{时间戳}.md`
- 示例：`AAPL_20251203_184530.md`

查看报告：
```bash
# 列出所有报告
ls reports/*.md

# 查看最新报告（PowerShell）
Get-ChildItem reports/*.md | Sort-Object LastWriteTime -Descending | Select-Object -First 1
```

## 项目结构

```
fin-multiagent-mvp/
├── app/                    # 应用核心代码
│   ├── agents/            # 智能体模块
│   ├── graph/             # LangGraph工作流
│   ├── llm/               # 大模型集成
│   ├── tools/             # 数据工具
│   └── state.py           # 状态定义
├── docs/                   # 项目文档
│   ├── QUICKSTART.md      # 快速启动指南
│   ├── ARCHITECTURE.md    # 架构说明
│   ├── CHANGELOG.md       # 更新日志
│   └── BUGFIX.md          # Bug修复记录
├── tests/                  # 测试文件
│   ├── test_basic.py      # 基础测试
│   ├── test_workflow.py   # 工作流测试
│   └── test_*.py          # 其他测试
├── reports/                # 分析报告（自动生成）
├── main.py                 # 命令行入口
├── api.py                  # API服务
├── example_usage.py        # 使用示例
└── README.md               # 本文件
```

## 技术栈

- LangGraph + LangChain
- 豆包大模型（火山引擎API）
- FastAPI
- yfinance, akshare, DuckDuckGo Search
- Docker + uv

## 文档

- 📖 [快速启动指南](docs/QUICKSTART.md)
- 🏗️ [架构说明](docs/ARCHITECTURE.md)
- 📋 [项目总结](docs/PROJECT_SUMMARY.md)
- 📝 [更新日志](docs/CHANGELOG.md)
- 🐛 [Bug修复记录](docs/BUGFIX.md)
