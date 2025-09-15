#!/usr/bin/env python3
"""
测试硅基流动API调用格式的脚本
"""

import requests
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_api_format():
    """测试API调用格式"""
    
    # 获取API密钥
    api_key = os.getenv('SILICONFLOW_API_KEY')
    if not api_key:
        print("❌ 未找到API密钥，请检查.env文件")
        return False
    
    print(f"🔑 使用API密钥: {api_key[:8]}...")
    
    # 构建请求
    url = "https://api.siliconflow.cn/v1/chat/completions"
    
    payload = {
        "model": "Qwen/QwQ-32B",
        "messages": [
            {
                "role": "user",
                "content": "你好，请简单介绍一下自己。"
            }
        ],
        "temperature": 0.8,
        "max_tokens": 50
    }
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    print(f"🌐 请求URL: {url}")
    print(f"📦 请求头: {headers}")
    print(f"📄 请求体: {payload}")
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        print(f"📊 响应状态码: {response.status_code}")
        print(f"📋 响应头: {dict(response.headers)}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ 成功响应: {result}")
            if 'choices' in result and len(result['choices']) > 0:
                content = result['choices'][0]['message']['content']
                print(f"💬 AI回复: {content}")
                return True
            else:
                print("❌ 响应格式异常")
                return False
        else:
            print(f"❌ 请求失败: {response.status_code}")
            print(f"❌ 错误响应: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ 网络错误: {e}")
        return False
    except Exception as e:
        print(f"❌ 其他错误: {e}")
        return False

if __name__ == "__main__":
    print("🔍 测试硅基流动API调用格式...")
    success = test_api_format()
    if success:
        print("✅ API调用格式正确，可以正常使用")
    else:
        print("❌ API调用存在问题，请检查配置")