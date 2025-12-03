"""测试完整工作流（简化版）"""
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.state import AgentState
from app.llm.doubao_llm import get_llm
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

print("="*60)
print("测试LangGraph工作流")
print("="*60)

# 测试状态初始化
initial_state: AgentState = {
    "messages": [],
    "user_query": "分析AAPL的投资价值",
    "current_task": "初始化",
    "next": "supervisor",
    "stock_data": {},
    "news_data": [],
    "fundamental_data": {},
    "fundamental_analysis": "",
    "technical_analysis": "",
    "sentiment_analysis": "",
    "final_report": ""
}

print("✓ 状态初始化成功")
print(f"  用户查询: {initial_state['user_query']}")

# 测试LLM调用
print("\n测试智能体LLM调用...")
llm = get_llm()

response = llm.invoke([
    HumanMessage(content="请用一句话说明如何分析一只股票的投资价值")
])

print(f"✓ LLM响应: {response.content[:150]}...")

# 测试数据工具
print("\n测试数据获取工具...")
from app.tools.data_tools import fetch_stock_data

stock_data = fetch_stock_data("AAPL", "5d")
if stock_data.get("success"):
    print(f"✓ 成功获取股票数据: {stock_data['symbol']}")
else:
    print(f"✗ 数据获取失败: {stock_data.get('error')}")

# 测试工作流创建
print("\n测试工作流创建...")
try:
    from app.graph.master_graph import create_workflow
    workflow = create_workflow()
    print("✓ 工作流创建成功")
    print(f"  节点数量: {len(workflow.nodes)}")
except Exception as e:
    print(f"✗ 工作流创建失败: {str(e)}")

print("\n" + "="*60)
print("工作流测试完成")
print("="*60)
print("\n提示：运行 'uv run python main.py' 执行完整分析")
