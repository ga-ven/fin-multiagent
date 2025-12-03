"""Supervisor Agent - 任务调度与流程控制"""
from app.state import AgentState


def supervisor_node(state: AgentState) -> AgentState:
    """Supervisor节点：基于规则的流程控制"""
    
    # 步骤1: 获取数据
    if not state.get("stock_data") or not state["stock_data"].get("success"):
        state["next"] = "data_engineer"
        state["current_task"] = "获取股票数据"
        return state
    
    # 步骤2: 基本面分析
    if not state.get("fundamental_analysis"):
        state["next"] = "fundamental_analyst"
        state["current_task"] = "进行基本面分析"
        return state
    
    # 步骤3: 技术面分析
    if not state.get("technical_analysis"):
        state["next"] = "technical_analyst"
        state["current_task"] = "进行技术面分析"
        return state
    
    # 步骤4: 情绪面分析
    if not state.get("sentiment_analysis"):
        state["next"] = "sentiment_analyst"
        state["current_task"] = "进行情绪面分析"
        return state
    
    # 步骤5: 生成报告
    if not state.get("final_report"):
        state["next"] = "reporter"
        state["current_task"] = "生成最终报告"
        return state
    
    # 完成
    state["next"] = "FINISH"
    state["current_task"] = "分析完成"
    return state
