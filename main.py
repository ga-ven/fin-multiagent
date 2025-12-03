"""主程序入口"""
from app.graph.master_graph import create_workflow
from app.state import AgentState
from dotenv import load_dotenv
import logging
from pathlib import Path
from datetime import datetime

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

load_dotenv()

# 创建报告目录
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


def run_analysis(user_query: str):
    """运行金融分析"""
    logger.info(f"开始分析: {user_query}")
    
    # 创建工作流
    workflow = create_workflow()
    
    # 初始化状态
    initial_state: AgentState = {
        "messages": [],
        "user_query": user_query,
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
    
    # 执行工作流
    try:
        config = {"recursion_limit": 50}
        result = workflow.invoke(initial_state, config=config)
        
        logger.info("分析完成")
        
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
        
        logger.info(f"报告已保存到: {filepath}")
        
        # 打印报告
        print("\n" + "="*80)
        print("金融分析报告")
        print("="*80)
        print(report_content)
        print("="*80 + "\n")
        print(f"📄 报告已保存到: {filepath.absolute()}")
        
        return result
    except Exception as e:
        logger.error(f"分析失败: {str(e)}")
        import traceback
        traceback.print_exc()
        raise


if __name__ == "__main__":
    # 测试查询
    query = "分析最近寒武纪公司的投资价值"
    run_analysis(query)
