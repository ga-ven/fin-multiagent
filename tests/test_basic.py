"""基础功能测试"""
import sys
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
import os

load_dotenv()

print("="*60)
print("环境配置检查")
print("="*60)

# 检查环境变量
ark_key = os.getenv('ARK_API_KEY')
ark_url = os.getenv('ARK_BASE_URL')
ark_model = os.getenv('ARK_MODEL')

print(f"✓ ARK_API_KEY: {'已配置' if ark_key else '未配置'}")
print(f"✓ ARK_BASE_URL: {ark_url}")
print(f"✓ ARK_MODEL: {ark_model}")

print("\n" + "="*60)
print("测试豆包大模型连接")
print("="*60)

try:
    from app.llm.doubao_llm import get_llm
    llm = get_llm()
    
    response = llm.invoke("你好，请用一句话介绍你自己")
    print(f"✓ 模型响应: {response.content[:100]}...")
    print("✓ 豆包大模型连接成功！")
except Exception as e:
    print(f"✗ 连接失败: {str(e)}")

print("\n" + "="*60)
print("测试数据工具")
print("="*60)

try:
    from app.tools.data_tools import fetch_stock_data
    
    print("正在获取AAPL股票数据...")
    data = fetch_stock_data("AAPL", "5d")
    
    if data.get("success"):
        print(f"✓ 成功获取 {data['symbol']} 数据")
        print(f"  公司名称: {data['info'].get('longName', 'N/A')}")
    else:
        print(f"✗ 获取失败: {data.get('error')}")
except Exception as e:
    print(f"✗ 测试失败: {str(e)}")

print("\n" + "="*60)
print("所有基础测试完成")
print("="*60)
