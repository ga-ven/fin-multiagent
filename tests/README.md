# 测试目录

此目录包含项目的所有测试文件。

## 测试文件

### 基础测试
- **test_basic.py** - 基础功能测试
  - 环境配置检查
  - 豆包大模型连接测试
  - 数据工具测试

### 工作流测试
- **test_workflow.py** - LangGraph工作流测试
  - 状态初始化测试
  - LLM调用测试
  - 工作流创建测试

### 功能测试
- **test_date.py** - 日期显示测试
  - 当前日期获取
  - LLM日期使用测试

- **test_report_save.py** - 报告保存功能测试
  - 报告目录创建
  - 文件保存测试
  - 文件命名测试

## 运行测试

### 运行所有测试
```bash
# 基础测试
uv run python tests/test_basic.py

# 工作流测试
uv run python tests/test_workflow.py

# 日期测试
uv run python tests/test_date.py

# 报告保存测试
uv run python tests/test_report_save.py
```

### 快速验证
```bash
# 运行基础测试验证环境
uv run python tests/test_basic.py
```

## 测试覆盖

- ✅ 环境配置
- ✅ 大模型连接
- ✅ 数据获取
- ✅ 工作流编排
- ✅ 报告生成
- ✅ 文件保存

## 添加新测试

在此目录创建新的测试文件，命名格式：`test_*.py`

示例：
```python
"""测试描述"""
from app.xxx import xxx

def test_something():
    # 测试代码
    pass

if __name__ == "__main__":
    test_something()
```
