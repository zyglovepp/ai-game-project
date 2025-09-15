#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
模拟用户实际遇到问题的场景
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from web_app import WebGame

def test_actual_user_issue():
    """模拟用户实际操作流程"""
    print("🎯 模拟用户实际遇到问题的场景")
    print("=" * 50)
    
    # 创建WebGame实例（相当于用户打开网页）
    web_game = WebGame()
    
    print(f"🌍 初始场景: {web_game.game.current_scene.name}")
    print(f"🧑‍🤝‍🧑 当前场景角色: {web_game.game.current_scene.characters}")
    
    # 模拟用户尝试与当前场景角色对话（应该成功）
    print("\n📞 测试1: 与当前场景角色对话")
    result1 = web_game.start_dialogue("Alicia")
    print(f"   与Alicia对话: {'✅成功' if result1['success'] else '❌失败'} - {result1.get('message', '')}")
    
    # 模拟用户尝试与不在当前场景的角色对话（应该失败）
    print("\n📞 测试2: 与不在当前场景的角色对话")
    result2 = web_game.start_dialogue("Forest Witch")
    print(f"   与Forest Witch对话: {'✅成功' if result2['success'] else '❌失败'} - {result2.get('message', '')}")
    
    # 模拟用户切换场景后再对话（应该成功）
    print("\n🔄 测试3: 切换到森林场景再与Forest Witch对话")
    move_result = web_game.move_scene("Forest Beyond")
    print(f"   场景切换: {'✅成功' if move_result['success'] else '❌失败'} - {move_result.get('message', '')}")
    
    if move_result['success']:
        print(f"   新场景: {web_game.game.current_scene.name}")
        print(f"   新场景角色: {web_game.game.current_scene.characters}")
        
        result3 = web_game.start_dialogue("Forest Witch")
        print(f"   与Forest Witch对话: {'✅成功' if result3['success'] else '❌失败'} - {result3.get('message', '')}")
    
    # 总结问题
    print("\n🎯 问题总结:")
    print("   1. 用户必须在正确的场景才能与对应角色对话")
    print("   2. 如果用户尝试与不在当前场景的角色，会收到'该角色不存在'的错误")
    print("   3. 这不是技术问题，而是游戏设计逻辑")
    
    return {
        'current_scene': web_game.game.current_scene.name,
        'current_characters': list(web_game.game.current_scene.characters.keys()),
        'test1_success': result1['success'],
        'test2_success': result2['success'],
        'test3_success': result3['success'] if move_result['success'] else False
    }

if __name__ == "__main__":
    test_actual_user_issue()