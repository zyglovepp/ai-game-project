#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
调试场景切换和角色对话流程
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from web_app import WebGame
import requests
import json

def debug_scene_switch():
    print("🔍 调试场景切换和角色对话流程")
    print("=" * 50)
    
    # 创建WebGame实例
    web_game = WebGame()
    
    # 测试场景切换和角色对话
    test_cases = [
        {
            'scene': 'Foggy Tavern',
            'characters': ['Alicia', 'Old Tom']
        },
        {
            'scene': 'Forest Beyond', 
            'characters': ['Mystery Girl', 'Forest Witch', 'Lost Traveler']
        },
        {
            'scene': 'Old Castle',
            'characters': ['Old Guard', 'Castle Ghost']
        }
    ]
    
    for test_case in test_cases:
        print(f"\n📍 测试场景: {test_case['scene']}")
        
        # 切换到场景
        result = web_game.move_scene(test_case['scene'])
        print(f"   场景切换: {'✅成功' if result['success'] else '❌失败'} - {result['message']}")
        
        if result['success']:
                print(f"   当前场景: {web_game.game.current_scene.name}")
                print(f"   场景角色: {web_game.game.current_scene.characters}")
                
                # 测试每个角色的对话
                for character in test_case['characters']:
                    dialogue_result = web_game.start_dialogue(character)
                    print(f"   {'✅' if dialogue_result['success'] else '❌'} {character}: {dialogue_result.get('message', '无消息')}")
    
    print("\n🔍 检查前端场景映射问题")
    
    # 前端场景ID到后端场景名的映射
    frontend_to_backend = {
        'tavern': 'Foggy Tavern',
        'forest': 'Forest Beyond', 
        'castle': 'Old Castle',
        'market': 'Mysterious Market',
        'harbor': 'Foggy Harbor',  # 注意：这个场景不存在！
        'cave': 'Dark Cave',
        'ruins': 'Ancient Ruins'
    }
    
    print("\n📋 前端场景映射检查：")
    for frontend_id, backend_name in frontend_to_backend.items():
        exists = backend_name in web_game.game.scenes
        print(f"{'✅' if exists else '❌'} {frontend_id} -> {backend_name} {'存在' if exists else '不存在'}")
        
        if exists:
            scene = web_game.game.scenes[backend_name]
            print(f"    角色: {scene.characters}")

if __name__ == "__main__":
    debug_scene_switch()