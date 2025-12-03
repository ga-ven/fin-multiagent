"""使用示例"""
from app.graph.master_graph import create_workflow
from app.state import AgentState
from dotenv import load_dotenv
import logging
from pathlib import Path
from datetime import datetime

logging.basicConfig(level=logging.INFO)
load_dotenv()

# 创建报告目录
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


def analyze_stock(symbol: str, query: str = None):
    """分析股票的便捷函数"""
    if query is None:
        query = f"请分析 {symbol} 的投资价值"
    
    print(f"\n{'='*80}")
    print(f"开始分析: {query}")
    print(f"{'='*80}\n")
    
    # 创建工作流
    workflow = create_workflow()
    
    # 初始化状态
    initial_state: AgentState = {
        "messages": [],
        "user_query": query,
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
    
    # 执行分析
    try:
        # 设置配置，增加递归限制
        config = {"recursion_limit": 50}
        result = workflow.invoke(initial_state, config=config)
        
        # 获取报告内容
        report_content = result.get("final_report", "未生成报告")
        
        # 生成文件名（包含股票代码和时间戳）
        stock_data = result.get("stock_data", {})
        symbol = stock_data.get("symbol", "UNKNOWN")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{symbol}_{timestamp}.md"
        filepath = REPORTS_DIR / filename
        
        # 保存报告到文件
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# 金融分析报告 - {symbol}\n\n")
            f.write(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("---\n\n")
            f.write(report_content)
        
        print(f"\n{'='*80}")
        print("分析报告")
        print(f"{'='*80}\n")
        print(report_content)
        print(f"\n{'='*80}\n")
        print(f"📄 报告已保存到: {filepath.absolute()}")
        
        return result
    except Exception as e:
        print(f"\n❌ 分析失败: {str(e)}")
        import traceback
        traceback.print_exc()
        raise


if __name__ == "__main__":
    # 示例1: 分析苹果公司
    analyze_stock("AAPL", "分析苹果公司AAPL的投资价值，包括基本面、技术面和市场情绪")
    
    # 示例2: 分析特斯拉
    # analyze_stock("TSLA", "特斯拉TSLA最近表现如何？值得投资吗？")
    
    # 示例3: 分析A股（需要使用6位代码）
    # analyze_stock("600519", "分析贵州茅台600519的投资机会")
