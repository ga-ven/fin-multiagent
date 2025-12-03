"""LangGraph工作流定义"""
from langgraph.graph import StateGraph, END
from app.state import AgentState
from app.agents.supervisor import supervisor_node
from app.agents.data_engineer import data_engineer_node
from app.agents.analysts import (
    fundamental_analyst_node,
    technical_analyst_node,
    sentiment_analyst_node
)
from app.agents.reporter import reporter_node


def create_workflow():
    """创建多智能体工作流"""
    workflow = StateGraph(AgentState)
    
    # 添加节点
    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("data_engineer", data_engineer_node)
    workflow.add_node("fundamental_analyst", fundamental_analyst_node)
    workflow.add_node("technical_analyst", technical_analyst_node)
    workflow.add_node("sentiment_analyst", sentiment_analyst_node)
    workflow.add_node("reporter", reporter_node)
    
    # 定义路由逻辑
    def route_supervisor(state: AgentState) -> str:
        """根据supervisor的决策路由到下一个节点"""
        next_agent = state.get("next", "FINISH")
        if next_agent == "FINISH":
            return END
        return next_agent
    
    # 设置入口点
    workflow.set_entry_point("supervisor")
    
    # 添加条件边：supervisor根据决策路由
    workflow.add_conditional_edges(
        "supervisor",
        route_supervisor,
        {
            "data_engineer": "data_engineer",
            "fundamental_analyst": "fundamental_analyst",
            "technical_analyst": "technical_analyst",
            "sentiment_analyst": "sentiment_analyst",
            "reporter": "reporter",
            END: END
        }
    )
    
    # 所有其他节点完成后返回supervisor
    workflow.add_edge("data_engineer", "supervisor")
    workflow.add_edge("fundamental_analyst", "supervisor")
    workflow.add_edge("technical_analyst", "supervisor")
    workflow.add_edge("sentiment_analyst", "supervisor")
    workflow.add_edge("reporter", "supervisor")
    
    # 编译工作流，设置递归限制
    return workflow.compile(
        checkpointer=None,
        debug=False
    )
