"""数据获取工具"""
import yfinance as yf
import akshare as ak
from duckduckgo_search import DDGS
from datetime import datetime, timedelta


def fetch_stock_data(symbol: str, period: str = "1mo") -> dict:
    """使用yfinance获取股票行情数据"""
    try:
        stock = yf.Ticker(symbol)
        hist = stock.history(period=period)
        
        return {
            "symbol": symbol,
            "data": hist.to_dict(),
            "info": stock.info,
            "success": True
        }
    except Exception as e:
        return {"symbol": symbol, "error": str(e), "success": False}


def search_financial_news(query: str, max_results: int = 10) -> list:
    """使用DuckDuckGo搜索金融新闻"""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(
                f"{query} 金融 财经",
                max_results=max_results
            ))
        return results
    except Exception as e:
        return [{"error": str(e)}]


def get_financial_statements(symbol: str) -> dict:
    """使用akshare获取基本面数据（A股）"""
    try:
        # 移除股票代码的后缀（如.SS, .SZ）
        clean_symbol = symbol.split('.')[0]
        
        # 获取财务数据
        balance_sheet = ak.stock_balance_sheet_by_report_em(symbol=clean_symbol)
        income_statement = ak.stock_profit_sheet_by_report_em(symbol=clean_symbol)
        
        return {
            "symbol": symbol,
            "balance_sheet": balance_sheet.to_dict() if not balance_sheet.empty else {},
            "income_statement": income_statement.to_dict() if not income_statement.empty else {},
            "success": True
        }
    except Exception as e:
        return {"symbol": symbol, "error": str(e), "success": False}
