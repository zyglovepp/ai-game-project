#!/usr/bin/env python3
"""
直接测试AI对话功能
"""
import requests
import json
import sys
import os

# 确保从当前目录运行
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 测试数据
test_message = "你好"
test_context = {
    "scene": "tavern",
    "playerState": {"health": 100, "location": "迷雾酒馆"},
    "history": []
}

print("🧪 直接测试AI对话功能...")
print("=" * 50)

try:
    # 测试/chat端点
    response = requests.post(
        'http://localhost:5000/api/chat',
        json={
            'message': test_message,
            'context': test_context
        },
        timeout=30
    )
    
    print(f"✅ 响应状态码: {response.status_code}")
    print(f"📄 响应内容: {response.text}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"🤖 AI回复: {data.get('response', '无回复')}")
        print(f"👤 角色: {data.get('character', '未知')}")
    else:
        print(f"❌ 请求失败: {response.status_code}")
        
except Exception as e:
    print(f"❌ 测试失败: {e}")
    import traceback
    traceback.print_exc()

print("\n🔍 测试AI客户端状态...")
try:
    from ai_integration import get_ai_client
    ai_client = get_ai_client()
    print("✅ AI客户端已初始化")
    
    # 测试直接调用
    npc_info = {
        'name': 'Alicia',
        'description': '酒馆老板，神秘而友好',
        'role': '酒馆老板'
    }
    scene_context = {
        'name': '迷雾酒馆',
        'description': '充满神秘气息的古老酒馆'
    }
    
    response = ai_client.generate_npc_response(
        player_message="你好",
        npc_info=npc_info,
        scene_context=scene_context,
        dialogue_history=[]
    )
    print(f"✅ 直接AI调用成功: {response}")
    
except RuntimeError as e:
    print(f"❌ AI客户端未初始化: {e}")
except Exception as e:
    print(f"❌ AI调用失败: {e}")
    import traceback
    traceback.print_exc()