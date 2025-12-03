"""FastAPI服务"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.graph.master_graph import create_workflow
from app.state import AgentState
from dotenv import load_dotenv
import logging
from pathlib import Path
from datetime import datetime

load_dotenv()

app = FastAPI(title="金融量化多智能体分析平台")
logger = logging.getLogger(__name__)

# 创建报告目录
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


class AnalysisRequest(BaseModel):
    query: str
    save_report: bool = True  # 是否保存报告


class AnalysisResponse(BaseModel):
    report: str
    status: str
    report_file: str = None  # 报告文件路径


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze(request: AnalysisRequest):
    """分析接口"""
    try:
        workflow = create_workflow()
        
        initial_state: AgentState = {
            "messages": [],
            "user_query": request.query,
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
        
        config = {"recursion_limit": 50}
        result = workflow.invoke(initial_state, config=config)
        
        report_content = result.get("final_report", "")
        report_file = None
        
        # 保存报告到文件
        if request.save_report and report_content:
            stock_data = result.get("stock_data", {})
            symbol = stock_data.get("symbol", "UNKNOWN")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{symbol}_{timestamp}.md"
            filepath = REPORTS_DIR / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# 金融分析报告 - {symbol}\n\n")
                f.write(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                f.write("---\n\n")
                f.write(report_content)
            
            report_file = str(filepath)
            logger.info(f"报告已保存到: {filepath}")
        
        return AnalysisResponse(
            report=report_content,
            status="success",
            report_file=report_file
        )
    except Exception as e:
        logger.error(f"分析失败: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health():
    """健康检查"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
