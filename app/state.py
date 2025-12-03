"""核心状态定义"""
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
import operator


class AgentState(TypedDict):
    """多智能体系统的共享状态"""
    messages: Annotated[Sequence[BaseMessage], operator.add]
    user_query: str
    current_task: str
    next: str
    
    # 数据存储
    stock_data: dict
    news_data: list
    fundamental_data: dict
    
    # 分析结果
    fundamental_analysis: str
    technical_analysis: str
    sentiment_analysis: str
    
    # 最终报告
    final_report: str
