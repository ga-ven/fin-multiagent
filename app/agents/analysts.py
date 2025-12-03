"""分析师智能体"""
from app.state import AgentState
from app.llm.doubao_llm import get_llm
from langchain_core.messages import SystemMessage
from datetime import datetime


def fundamental_analyst_node(state: AgentState) -> AgentState:
    """基本面分析师"""
    llm = get_llm()
    
    fundamental_data = state.get("fundamental_data", {})
    stock_data = state.get("stock_data", {})
    stock_info = stock_data.get('info', {})
    current_date = datetime.now().strftime("%Y年%m月%d日")
    
    prompt = f"""你是一位专业的基本面分析师。今天是 {current_date}。

请分析以下财务数据和公司信息：

股票信息：
{stock_info}

财务数据：
{fundamental_data}

请提供简洁的基本面分析，包括：
1. 财务健康状况（资产负债、现金流）
2. 盈利能力（营收、利润、ROE等）
3. 成长性（增长率、市场前景）
4. 估值水平（市盈率、市净率等）
5. 基本面投资建议

注意：如果数据获取失败，请基于股票的公开信息和行业知识进行合理分析。
"""
    
    response = llm.invoke([SystemMessage(content=prompt)])
    state["fundamental_analysis"] = response.content
    
    return state


def technical_analyst_node(state: AgentState) -> AgentState:
    """技术面分析师"""
    llm = get_llm()
    
    stock_data = state.get("stock_data", {})
    current_date = datetime.now().strftime("%Y年%m月%d日")
    
    # 提取关键技术数据
    data = stock_data.get('data', {})
    info = stock_data.get('info', {})
    
    prompt = f"""你是一位专业的技术分析师。今天是 {current_date}。

请分析以下股票技术数据：

历史价格数据：
{data}

当前市场数据：
- 当前价格：{info.get('currentPrice') or info.get('regularMarketPrice', 'N/A')}
- 52周最高：{info.get('fiftyTwoWeekHigh', 'N/A')}
- 52周最低：{info.get('fiftyTwoWeekLow', 'N/A')}
- 50日均线：{info.get('fiftyDayAverage', 'N/A')}
- 200日均线：{info.get('twoHundredDayAverage', 'N/A')}
- 成交量：{info.get('volume', 'N/A')}

请提供简洁的技术面分析，包括：
1. 趋势判断（上升/下降/震荡）
2. 关键支撑位和阻力位
3. 技术指标信号（均线、成交量等）
4. 短期走势预测（1-3个月）
5. 技术面交易建议
"""
    
    response = llm.invoke([SystemMessage(content=prompt)])
    state["technical_analysis"] = response.content
    
    return state


def sentiment_analyst_node(state: AgentState) -> AgentState:
    """情绪面分析师"""
    llm = get_llm()
    
    news_data = state.get("news_data", [])
    stock_data = state.get("stock_data", {})
    symbol = stock_data.get('symbol', 'N/A')
    current_date = datetime.now().strftime("%Y年%m月%d日")
    
    # 格式化新闻数据
    news_summary = []
    for i, news in enumerate(news_data[:5], 1):
        if isinstance(news, dict) and 'title' in news:
            news_summary.append(f"{i}. {news.get('title', '')} - {news.get('body', '')[:100]}")
    
    prompt = f"""你是一位专业的市场情绪分析师。今天是 {current_date}。

请分析 {symbol} 的市场情绪和舆论环境：

最近新闻：
{chr(10).join(news_summary) if news_summary else '暂无新闻数据'}

请提供简洁的情绪面分析，包括：
1. 市场整体情绪（乐观/中性/悲观）
2. 主要影响因素和催化剂
3. 舆论热点和关注焦点
4. 情绪对股价的潜在影响
5. 情绪面投资建议

注意：如果新闻数据不足，请基于该股票的行业地位和市场认知进行分析。
"""
    
    response = llm.invoke([SystemMessage(content=prompt)])
    state["sentiment_analysis"] = response.content
    
    return state
