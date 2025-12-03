# 项目结构说明

## 📁 目录结构

```
fin-multiagent-mvp/
│
├── 📂 app/                          # 应用核心代码
│   ├── 📂 agents/                   # 智能体模块
│   │   ├── __init__.py
│   │   ├── supervisor.py            # 调度员智能体
│   │   ├── data_engineer.py         # 数据工程师智能体
│   │   ├── analysts.py              # 分析师团队
│   │   └── reporter.py              # 报告生成员智能体
│   │
│   ├── 📂 graph/                    # LangGraph工作流
│   │   ├── __init__.py
│   │   └── master_graph.py          # 主工作流定义
│   │
│   ├── 📂 llm/                      # 大模型集成
│   │   ├── __init__.py
│   │   └── doubao_llm.py            # 豆包大模型封装
│   │
│   ├── 📂 tools/                    # 数据工具
│   │   ├── __init__.py
│   │   └── data_tools.py            # 数据获取工具
│   │
│   ├── __init__.py
│   └── state.py                     # 状态定义
│
├── 📂 docs/                         # 项目文档
│   ├── README.md                    # 文档索引
│   ├── 开始使用.md                  # 快速上手
│   ├── QUICKSTART.md                # 详细启动指南
│   ├── ARCHITECTURE.md              # 架构说明
│   ├── PROJECT_SUMMARY.md           # 项目总结
│   ├── CHANGELOG.md                 # 更新日志
│   ├── BUGFIX.md                    # Bug修复记录
│   ├── 报告保存功能说明.md          # 功能说明
│   ├── 功能更新完成.md              # 更新总结
│   ├── 项目搭建完成.md              # 搭建总结
│   ├── 修复完成.md                  # 修复总结
│   ├── 接入豆包.md                  # 豆包接入指南
│   └── 金融量化多智能体分析平台TSD.md  # 技术方案设计
│
├── 📂 tests/                        # 测试文件
│   ├── __init__.py
│   ├── README.md                    # 测试说明
│   ├── test_basic.py                # 基础功能测试
│   ├── test_workflow.py             # 工作流测试
│   ├── test_date.py                 # 日期测试
│   └── test_report_save.py          # 报告保存测试
│
├── 📂 reports/                      # 分析报告（自动生成）
│   ├── .gitkeep                     # 保持目录结构
│   ├── README.md                    # 报告说明
│   └── *.md                         # 生成的报告文件
│
├── 📄 main.py                       # 命令行入口
├── 📄 api.py                        # FastAPI服务
├── 📄 example_usage.py              # 使用示例
│
├── 📄 pyproject.toml                # 项目配置
├── 📄 uv.lock                       # 依赖锁定文件
├── 📄 .env                          # 环境变量
├── 📄 .gitignore                    # Git忽略配置
├── 📄 .python-version               # Python版本
│
├── 📄 Dockerfile                    # Docker镜像配置
├── 📄 docker-compose.yml            # Docker编排配置
│
├── 📄 README.md                     # 项目说明（主文档）
└── 📄 PROJECT_STRUCTURE.md          # 本文件
```

## 📋 文件分类

### 核心代码 (app/)
所有应用逻辑代码，按功能模块组织：
- **agents/** - 各个智能体的实现
- **graph/** - LangGraph工作流定义
- **llm/** - 大模型接口封装
- **tools/** - 数据获取和处理工具
- **state.py** - 共享状态定义

### 文档 (docs/)
所有项目文档，包括：
- 使用指南
- 架构设计
- 功能说明
- 更新记录
- 问题修复

### 测试 (tests/)
所有测试文件，包括：
- 单元测试
- 集成测试
- 功能测试

### 报告 (reports/)
自动生成的分析报告：
- Markdown格式
- 按股票代码和时间命名
- 包含完整分析结果

### 入口文件
- **main.py** - 命令行运行
- **api.py** - API服务
- **example_usage.py** - 使用示例

### 配置文件
- **pyproject.toml** - 项目依赖和配置
- **.env** - 环境变量（API密钥等）
- **Dockerfile** - Docker镜像
- **docker-compose.yml** - 容器编排

## 🎯 快速导航

### 我想...

#### 开始使用
→ 查看 [README.md](README.md) 和 [docs/开始使用.md](docs/开始使用.md)

#### 了解架构
→ 查看 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

#### 运行测试
→ 查看 [tests/README.md](tests/README.md)

#### 查看报告
→ 查看 [reports/](reports/) 目录

#### 添加新功能
→ 在 [app/](app/) 相应模块添加代码

#### 修改智能体
→ 编辑 [app/agents/](app/agents/) 中的文件

#### 调整工作流
→ 编辑 [app/graph/master_graph.py](app/graph/master_graph.py)

#### 添加数据源
→ 编辑 [app/tools/data_tools.py](app/tools/data_tools.py)

## 📊 代码统计

- **智能体数量**: 6个（Supervisor + 5个工作节点）
- **测试文件**: 4个
- **文档文件**: 12个
- **核心模块**: 4个（agents, graph, llm, tools）

## 🔄 工作流程

```
用户输入
    ↓
Supervisor（调度）
    ↓
Data Engineer（获取数据）
    ↓
Supervisor
    ↓
Analysts（并行分析）
    ├── Fundamental Analyst
    ├── Technical Analyst
    └── Sentiment Analyst
    ↓
Supervisor
    ↓
Reporter（生成报告）
    ↓
保存到 reports/
    ↓
返回结果
```

## 📝 命名规范

### 文件命名
- Python文件：`snake_case.py`
- 测试文件：`test_*.py`
- 文档文件：`UPPERCASE.md` 或 `中文名称.md`
- 报告文件：`{SYMBOL}_{TIMESTAMP}.md`

### 代码命名
- 类名：`PascalCase`
- 函数名：`snake_case`
- 常量：`UPPER_CASE`
- 私有变量：`_leading_underscore`

## 🚀 扩展指南

### 添加新智能体
1. 在 `app/agents/` 创建新文件
2. 实现节点函数
3. 在 `app/graph/master_graph.py` 注册节点
4. 更新 `app/agents/supervisor.py` 路由逻辑

### 添加新数据源
1. 在 `app/tools/data_tools.py` 添加函数
2. 在 `app/agents/data_engineer.py` 调用
3. 更新 `app/state.py` 添加状态字段

### 添加新测试
1. 在 `tests/` 创建 `test_*.py`
2. 实现测试函数
3. 更新 `tests/README.md`

---

**最后更新**: 2025-12-03
**版本**: v0.2.0
