"""Data Engineer Agent - 数据获取与预处理"""
from app.state import AgentState
from app.tools.data_tools import fetch_stock_data, search_financial_news, get_financial_statements
import re


def extract_stock_symbol(query: str) -> str:
    """从查询中提取股票代码"""
    # 简单的股票代码提取逻辑
    patterns = [
        r'\b([A-Z]{1,5})\b',  # 美股代码
        r'\b(\d{6})\b',  # A股代码
    ]
    
    for pattern in patterns:
        match = re.search(pattern, query)
        if match:
            return match.group(1)
    
    return "AAPL"  # 默认


def data_engineer_node(state: AgentState) -> AgentState:
    """数据工程师节点：获取所有必要的数据"""
    query = state["user_query"]
    symbol = extract_stock_symbol(query)
    
    # 获取股票数据
    stock_data = fetch_stock_data(symbol)
    state["stock_data"] = stock_data
    
    # 获取新闻
    news_data = search_financial_news(f"{symbol} 股票")
    state["news_data"] = news_data
    
    # 获取财务数据
    fundamental_data = get_financial_statements(symbol)
    state["fundamental_data"] = fundamental_data
    
    state["current_task"] = f"已获取 {symbol} 的数据"
    
    return state
