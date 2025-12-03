"""测试报告保存功能"""
from pathlib import Path
from datetime import datetime

# 创建报告目录
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)

# 模拟报告内容
symbol = "AAPL"
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"{symbol}_{timestamp}.md"
filepath = REPORTS_DIR / filename

report_content = """# 苹果公司（AAPL）投资分析报告

**报告日期**: 2025年12月3日
**分析时间**: 2025-12-03 18:45:30

---

## 执行摘要

苹果公司目前处于技术面强势上升通道，股价创历史新高...

## 多维度分析

### 基本面分析
- 财务健康度：优秀
- 盈利能力：强劲
- 成长性：稳定

### 技术面分析
- 趋势：上升
- 支撑位：275美元
- 阻力位：287美元

### 情绪面分析
- 市场情绪：中性偏乐观
- 主要催化剂：新品发布

## 投资建议

**短期（1-3个月）**: 持有观望
**中期（3-12个月）**: 逢低买入
**长期（1年以上）**: 长期持有

## 结论

综合来看，AAPL具有良好的投资价值...
"""

# 保存报告
with open(filepath, 'w', encoding='utf-8') as f:
    f.write(f"# 金融分析报告 - {symbol}\n\n")
    f.write(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    f.write("---\n\n")
    f.write(report_content)

print("✅ 报告保存测试")
print(f"📄 文件名: {filename}")
print(f"📁 路径: {filepath.absolute()}")
print(f"✓ 文件已创建: {filepath.exists()}")

# 读取并显示前几行
if filepath.exists():
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()[:10]
    print("\n📖 报告前10行预览:")
    print("".join(lines))
