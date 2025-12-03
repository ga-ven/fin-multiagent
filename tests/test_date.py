"""测试日期显示"""
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from datetime import datetime
from app.llm.doubao_llm import get_llm
from langchain_core.messages import SystemMessage

current_date = datetime.now().strftime("%Y年%m月%d日")
current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"当前日期: {current_date}")
print(f"当前时间: {current_datetime}")

# 测试LLM是否能正确使用日期
llm = get_llm()

prompt = f"""你是一位金融分析师。今天是 {current_date}，当前时间是 {current_datetime}。

请生成一份简短的AAPL股票分析报告开头，必须包含：
1. 报告标题
2. 今天的日期（{current_date}）
3. 当前时间（{current_datetime}）

格式示例：
# 苹果公司（AAPL）投资分析报告
**报告日期**: {current_date}
**分析时间**: {current_datetime}
"""

response = llm.invoke([SystemMessage(content=prompt)])

print("\n" + "="*60)
print("LLM生成的报告开头：")
print("="*60)
print(response.content)
print("="*60)
