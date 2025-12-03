# Bug修复说明

## 问题描述
运行 `example_usage.py` 时出现递归限制错误：
```
GraphRecursionError: Recursion limit of 25 reached without hitting a stop condition.
```

## 根本原因
1. **Supervisor使用LLM决策**：原实现依赖大模型返回JSON来决定下一步，但LLM输出不稳定，可能导致循环
2. **缺少明确的状态跟踪**：没有清晰的流程状态标记，导致重复执行相同节点
3. **默认递归限制过低**：LangGraph默认限制25次，对于多步骤工作流不够

## 解决方案

### 1. 重写Supervisor为基于规则的流程控制
**修改文件**: `app/agents/supervisor.py`

**改进**:
- 移除LLM决策逻辑
- 使用明确的if-else规则检查状态
- 按固定顺序执行：数据获取 → 基本面 → 技术面 → 情绪面 → 报告

```python
def supervisor_node(state: AgentState) -> AgentState:
    """基于规则的流程控制"""
    if not state.get("stock_data") or not state["stock_data"].get("success"):
        state["next"] = "data_engineer"
    elif not state.get("fundamental_analysis"):
        state["next"] = "fundamental_analyst"
    elif not state.get("technical_analysis"):
        state["next"] = "technical_analyst"
    elif not state.get("sentiment_analysis"):
        state["next"] = "sentiment_analyst"
    elif not state.get("final_report"):
        state["next"] = "reporter"
    else:
        state["next"] = "FINISH"
    return state
```

### 2. 增加递归限制配置
**修改文件**: `example_usage.py`, `main.py`

**改进**:
- 在invoke时传入config参数
- 将递归限制从25提升到50

```python
config = {"recursion_limit": 50}
result = workflow.invoke(initial_state, config=config)
```

### 3. 增强错误追踪
**改进**:
- 添加完整的traceback输出
- 便于调试和定位问题

## 测试结果

### 修复前
```
❌ GraphRecursionError: Recursion limit of 25 reached
```

### 修复后
```
✅ 成功生成完整的投资分析报告
✅ 工作流按预期顺序执行：
   1. Data Engineer → 获取数据
   2. Fundamental Analyst → 基本面分析
   3. Technical Analyst → 技术面分析
   4. Sentiment Analyst → 情绪面分析
   5. Reporter → 生成报告
   6. FINISH → 完成
```

## 优化建议

### 短期
- ✅ 使用基于规则的流程控制（已完成）
- ✅ 增加递归限制（已完成）
- 建议：添加步骤计数器，记录执行路径

### 长期
- 考虑使用LangGraph的checkpointer功能持久化状态
- 实现更复杂的条件分支（如根据数据质量决定是否重试）
- 添加并行执行支持（三个分析师可以并行）

## 相关文件
- `app/agents/supervisor.py` - Supervisor逻辑
- `app/graph/master_graph.py` - 工作流定义
- `example_usage.py` - 使用示例
- `main.py` - 主程序入口

## 经验教训
1. **简单优于复杂**：对于确定性流程，基于规则的控制比LLM决策更可靠
2. **状态管理很关键**：清晰的状态标记避免循环
3. **合理设置限制**：根据实际步骤数设置递归限制

---

**修复时间**: 2025-12-03
**状态**: ✅ 已解决并测试通过
