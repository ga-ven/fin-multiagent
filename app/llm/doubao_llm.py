"""豆包大模型集成（通过火山引擎API）"""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def get_doubao_client():
    """获取豆包大模型客户端"""
    api_key = os.getenv('ARK_API_KEY')
    base_url = os.getenv('ARK_BASE_URL', 'https://ark.cn-beijing.volces.com/api/v3')
    
    return OpenAI(
        base_url=base_url,
        api_key=api_key
    )


def get_llm():
    """获取LangChain兼容的LLM实例"""
    from langchain_openai import ChatOpenAI
    
    return ChatOpenAI(
        model=os.getenv('ARK_MODEL', 'deepseek-v3-1-terminus'),
        openai_api_key=os.getenv('ARK_API_KEY'),
        openai_api_base=os.getenv('ARK_BASE_URL', 'https://ark.cn-beijing.volces.com/api/v3'),
        temperature=0.7,
    )
