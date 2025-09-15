#!/usr/bin/env python3
"""
AI集成调试脚本
用于详细检查AI集成的每个环节
"""

import os
import requests
import json
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def debug_ai_integration():
    """调试AI集成的每个环节"""
    
    print("🔍 开始AI集成调试...")
    print("=" * 50)
    
    # 1. 检查环境变量
    api_key = os.getenv('SILICONFLOW_API_KEY')
    print(f"1️⃣ 环境变量检查:")
    print(f"   API密钥存在: {bool(api_key)}")
    if api_key:
        print(f"   API密钥长度: {len(api_key)}")
        print(f"   API密钥前缀: {api_key[:8]}...")
        if not api_key.startswith('sk-'):
            print("   ⚠️ 警告: API密钥格式可能不正确")
    else:
        print("   ❌ 错误: 未找到SILICONFLOW_API_KEY环境变量")
        return False
    
    print()
    
    # 2. 检查URL格式
    base_url = "https://api.siliconflow.cn/v1"
    chat_endpoint = f"{base_url}/chat/completions"
    print(f"2️⃣ URL格式检查:")
    print(f"   基础URL: {base_url}")
    print(f"   聊天端点: {chat_endpoint}")
    
    print()
    
    # 3. 检查请求头
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    print(f"3️⃣ 请求头检查:")
    for key, value in headers.items():
        print(f"   {key}: {value}")
    
    print()
    
    # 4. 构建测试请求
    test_messages = [
        {"role": "system", "content": "你是一个友好的助手。"},
        {"role": "user", "content": "你好，请简单回复"}
    ]
    
    payload = {
        "model": "Qwen/QwQ-32B",
        "messages": test_messages,
        "temperature": 0.7,
        "max_tokens": 50,
        "top_p": 0.9
    }
    
    print(f"4️⃣ 请求体检查:")
    print(f"   模型: {payload['model']}")
    print(f"   消息数量: {len(payload['messages'])}")
    print(f"   完整请求体: {json.dumps(payload, ensure_ascii=False, indent=2)}")
    
    print()
    
    # 5. 发送测试请求
    print(f"5️⃣ 发送API请求...")
    try:
        response = requests.post(
            chat_endpoint,
            headers=headers,
            json=payload,
            timeout=15
        )
        
        print(f"   响应状态码: {response.status_code}")
        print(f"   响应头: {dict(response.headers)}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ 响应成功!")
            print(f"   响应结构: {list(result.keys())}")
            
            if 'choices' in result:
                choice = result['choices'][0]
                if 'message' in choice:
                    content = choice['message']['content']
                    print(f"   AI回复: {content}")
                    return True
                else:
                    print("   ❌ choices[0]中缺少message字段")
            else:
                print("   ❌ 响应中缺少choices字段")
                
        elif response.status_code == 401:
            print("   ❌ 401未授权 - 请检查API密钥")
            print(f"   错误详情: {response.text}")
        elif response.status_code == 404:
            print("   ❌ 404未找到 - 请检查URL或模型名称")
            print(f"   错误详情: {response.text}")
        elif response.status_code == 429:
            print("   ❌ 429限流 - 请求过于频繁")
        else:
            print(f"   ❌ 未知错误: {response.status_code}")
            print(f"   错误详情: {response.text}")
            
    except requests.exceptions.Timeout:
        print("   ❌ 请求超时 - 网络连接问题")
    except requests.exceptions.ConnectionError:
        print("   ❌ 连接错误 - 请检查网络连接")
    except Exception as e:
        print(f"   ❌ 其他错误: {e}")
        import traceback
        traceback.print_exc()
    
    return False

def test_real_game_usage():
    """测试游戏中的实际使用场景"""
    
    print("\n🎮 测试游戏场景调用...")
    print("=" * 50)
    
    # 模拟游戏场景
    npc_info = {
        'name': 'Alicia',
        'role': '酒馆老板',
        'description': '一位神秘的酒馆老板',
        'personality': '神秘、谨慎'
    }
    
    scene_context = {
        'name': '迷雾酒吧',
        'description': '一个充满神秘气息的古老酒吧',
        'items': ['古老的日记本', '神秘符号'],
        'characters': ['Alicia', '神秘客人']
    }
    
    player_message = "你好，这个酒吧有什么特别的吗？"
    
    # 构建系统提示词（复制游戏中的实际逻辑）
    system_prompt = f"""你是一位沉浸式的哥特式恐怖角色扮演游戏中的NPC。

角色设定：
- 姓名：{npc_info['name']}
- 身份：{npc_info['role']}
- 描述：{npc_info['description']}
- 当前场景：{scene_context['name']}
- 场景描述：{scene_context['description']}

游戏规则：
1. 保持角色一致性，符合哥特式恐怖氛围
2. 使用中文回复，语言风格要神秘、简洁、有韵味
3. 回复要简洁自然，1-2句话为宜
4. 可以适当透露一些线索或神秘信息，但不要直接给出答案

请用第一人称回复，直接开始对话。"""
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": player_message}
    ]
    
    print(f"📝 游戏场景消息:")
    print(f"   NPC: {npc_info['name']} ({npc_info['role']})")
    print(f"   场景: {scene_context['name']}")
    print(f"   玩家消息: {player_message}")
    print(f"   系统提示词长度: {len(system_prompt)}字符")
    
    # 发送请求
    api_key = os.getenv('SILICONFLOW_API_KEY')
    if not api_key:
        print("❌ 缺少API密钥")
        return
    
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        "model": "Qwen/QwQ-32B",
        "messages": messages,
        "temperature": 0.8,
        "max_tokens": 150
    }
    
    try:
        response = requests.post(
            "https://api.siliconflow.cn/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=15
        )
        
        if response.status_code == 200:
            result = response.json()
            content = result['choices'][0]['message']['content']
            print(f"💬 AI回复: {content}")
            return True
        else:
            print(f"❌ 游戏场景调用失败: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ 游戏场景调用错误: {e}")
    
    return False

if __name__ == "__main__":
    print("🚀 AI集成详细调试工具")
    print("=" * 60)
    
    # 运行基础调试
    success = debug_ai_integration()
    
    if success:
        print("\n✅ 基础调试通过，测试游戏场景...")
        test_real_game_usage()
    else:
        print("\n❌ 基础调试失败，请检查上述问题")
    
    print("\n🔧 调试完成")