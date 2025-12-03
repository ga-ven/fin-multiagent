# 更新日志

## [v0.2.0] - 2025-12-03

### 新增功能
- ✅ **报告自动保存**: 分析报告自动保存为Markdown文件
  - 保存位置：`reports/` 目录
  - 文件命名：`{股票代码}_{时间戳}.md`
  - 包含完整的生成时间和股票信息
  
- ✅ **日期时间优化**: 报告中显示实时的分析日期和时间
  - 所有分析师节点都使用当前日期
  - Reporter生成的报告包含准确的时间戳
  
- ✅ **API增强**: 
  - 新增 `save_report` 参数控制是否保存报告
  - 返回 `report_file` 字段显示保存路径

### 改进
- 📊 **分析师提示词优化**: 
  - 基本面分析师：增加更详细的财务指标分析
  - 技术面分析师：提取关键技术数据进行分析
  - 情绪面分析师：格式化新闻数据，提供更准确的情绪判断
  
- 📝 **报告格式优化**:
  - 统一的Markdown格式
  - 清晰的章节结构
  - 包含股票代码和公司名称

### 文档
- 📚 新增 `reports/README.md` - 报告目录说明
- 📚 更新 `README.md` - 添加报告管理说明
- 📚 新增 `CHANGELOG.md` - 更新日志

### 测试
- ✅ `test_report_save.py` - 报告保存功能测试
- ✅ `test_date.py` - 日期显示测试

---

## [v0.1.0] - 2025-12-03

### 初始版本
- 🎉 项目初始化
- 🤖 实现多智能体系统
  - Supervisor（调度员）
  - Data Engineer（数据工程师）
  - Fundamental Analyst（基本面分析师）
  - Technical Analyst（技术面分析师）
  - Sentiment Analyst（情绪面分析师）
  - Reporter（报告生成员）
  
- 🔄 LangGraph工作流编排
- 🌐 豆包大模型集成（DeepSeek-V3）
- 📊 数据工具集成
  - yfinance（股票数据）
  - akshare（A股数据）
  - DuckDuckGo Search（新闻搜索）
  
- 🚀 部署支持
  - uv包管理器
  - Docker容器化
  - FastAPI服务
  
- 🐛 Bug修复
  - 修复递归限制问题
  - 优化Supervisor流程控制
