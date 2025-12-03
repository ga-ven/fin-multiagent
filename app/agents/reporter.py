"""Reporter Agent - 报告生成"""
from app.state import AgentState
from app.llm.doubao_llm import get_llm
from langchain_core.messages import SystemMessage
from datetime import datetime


def reporter_node(state: AgentState) -> AgentState:
    """报告生成员：综合所有分析生成最终报告"""
    llm = get_llm()
    
    # 获取当前日期和时间
    current_date = datetime.now().strftime("%Y年%m月%d日")
    current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 提取股票信息
    stock_data = state.get('stock_data', {})
    stock_info = stock_data.get('info', {})
    symbol = stock_data.get('symbol', 'N/A')
    company_name = stock_info.get('longName', symbol)
    current_price = stock_info.get('currentPrice') or stock_info.get('regularMarketPrice', 'N/A')
    
    prompt = f"""你是一位专业的金融分析报告撰写专家。请综合以下分析结果，生成一份结构化的投资分析报告。

**重要：报告日期必须使用 {current_date}，这是今天的实际日期。**

用户查询：{state['user_query']}

股票信息：
- 股票代码：{symbol}
- 公司名称：{company_name}
- 当前价格：{current_price}
- 分析时间：{current_datetime}

基本面分析：
{state.get('fundamental_analysis', '暂无')}

技术面分析：
{state.get('technical_analysis', '暂无')}

情绪面分析：
{state.get('sentiment_analysis', '暂无')}

请生成一份专业的分析报告，必须包括：
1. 报告标题（包含公司名称和股票代码）
2. 报告日期（使用 {current_date}）
3. 执行摘要
4. 多维度分析综述（基本面、技术面、情绪面）
5. 风险提示
6. 投资建议（短期、中期、长期）
7. 结论

报告格式要求：
- 使用Markdown格式
- 数据要具体、准确
- 分析要客观、专业
- 建议要明确、可操作
- 必须在报告开头明确标注今天的日期：{current_date}
"""
    
    response = llm.invoke([SystemMessage(content=prompt)])
    state["final_report"] = response.content
    state["next"] = "FINISH"
    
    return state
