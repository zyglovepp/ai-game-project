#!/usr/bin/env python3
"""
调试AI对话功能的详细测试脚本
"""

import requests
import json
import os
import sys

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ai_integration import get_ai_client, init_ai_client

def test_direct_ai():
    """直接测试AI客户端"""
    print("🔍 直接测试AI客户端...")
    
    try:
        # 确保AI客户端已初始化
        try:
            client = get_ai_client()
            print("✅ AI客户端已获取")
        except:
            print("🔄 正在初始化AI客户端...")
            init_ai_client()
            client = get_ai_client()
            print("✅ AI客户端初始化完成")
        
        # 测试AI对话
        response = client.generate_npc_response(
            player_message="你好，你是谁？",
            npc_info={
                'name': '测试角色',
                'role': 'NPC',
                'description': '一个友好的NPC',
                'personality': '友善且乐于助人'
            },
            scene_context={
                'name': '测试场景',
                'description': '一个安全的测试环境'
            },
            dialogue_history=[]
        )
        
        print(f"🤖 AI回复: {response}")
        return True
        
    except Exception as e:
        print(f"❌ 直接AI测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_web_chat():
    """测试Web端/chat接口"""
    print("\n🌐 测试Web端/chat接口...")
    
    try:
        url = "http://localhost:5000/api/chat"
        payload = {
            "message": "你好，测试一下",
            "context": {
                "scene": "迷雾酒馆",
                "history": []
            }
        }
        
        response = requests.post(url, json=payload, timeout=10)
        print(f"✅ 状态码: {response.status_code}")
        print(f"📄 响应: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"🤖 AI回复: {data.get('response', '无回复')}")
            return True
        
    except Exception as e:
        print(f"❌ Web接口测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def debug_data_structures():
    """调试数据结构"""
    print("\n🔧 调试数据结构...")
    
    try:
        # 检查游戏对象结构
        from web_app import web_game
        
        print(f"当前场景: {web_game.game.current_scene.name}")
        print(f"场景字符: {list(web_game.game.current_scene.characters.keys())}")
        
        # 检查角色信息
        for char_name, char_obj in web_game.game.characters.items():
            print(f"角色 {char_name}: {type(char_obj)}")
            if hasattr(char_obj, 'name'):
                print(f"  - 名称: {char_obj.name}")
            if hasattr(char_obj, 'role'):
                print(f"  - 角色: {char_obj.role}")
        
    except Exception as e:
        print(f"❌ 数据结构调试失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("🧪 AI对话功能调试脚本")
    print("=" * 50)
    
    # 1. 直接测试AI
    direct_success = test_direct_ai()
    
    # 2. 调试数据结构
    debug_data_structures()
    
    # 3. 测试Web接口（如果服务器运行）
    web_success = test_web_chat()
    
    print("\n📊 测试结果总结:")
    print(f"直接AI测试: {'✅ 成功' if direct_success else '❌ 失败'}")
    print(f"Web接口测试: {'✅ 成功' if web_success else '❌ 失败'}")