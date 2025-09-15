#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最终调试：验证场景和角色匹配
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from web_app import WebGame

# 前端映射表
FRONTEND_MAPPING = {
    'old-bartender': 'Alicia',
    'mysterious-stranger': 'Old Tom',
    'mystery-girl': 'Mystery Girl',
    'forest-witch': 'Forest Witch',
    'lost-traveler': 'Lost Traveler',
    'castle-ghost': 'Castle Ghost',
    'old-guard': 'Old Guard',
    'mystery-merchant': 'Mystery Merchant',
    'fortune-teller': 'Fortune Teller',
    'old-sailor': 'Old Sailor',
    'mermaid-statue': 'Mermaid Statue',
    'cave-hermit': 'Cave Hermit',
    'shadow-figure': 'Shadow Figure',
    'ruin-keeper': 'Ruin Keeper',
    'archaeologist': 'Archaeologist'
}

def debug_final():
    print("🔍 最终调试：验证场景角色匹配")
    print("=" * 50)
    
    # 创建WebGame实例
    web_game = WebGame()
    
    # 前端场景到后端场景键的映射
    scene_key_mapping = {
        'tavern': 'Foggy Tavern',
        'forest': 'Forest Beyond',
        'castle': 'Old Castle',
        'market': 'Mysterious Market',
        'harbor': 'Foggy Harbor',  # 这里有问题！
        'cave': 'Dark Cave',
        'ruins': 'Ancient Ruins'
    }
    
    print("📋 后端实际场景：")
    for key, scene in web_game.game.scenes.items():
        print(f"  {key}: {scene.name}")
        print(f"    角色: {scene.characters}")
    
    print("\n🔍 检查前端场景映射：")
    frontend_scenes = {
        'tavern': ['old-bartender', 'mysterious-stranger'],
        'forest': ['mystery-girl', 'forest-witch', 'lost-traveler'],
        'castle': ['castle-ghost', 'old-guard'],
        'market': ['mystery-merchant', 'fortune-teller'],
        'harbor': ['old-sailor', 'mermaid-statue'],
        'cave': ['cave-hermit', 'shadow-figure'],
        'ruins': ['ruin-keeper', 'archaeologist']
    }
    
    for frontend_scene, char_ids in frontend_scenes.items():
        print(f"\n📍 {frontend_scene}:")
        
        # 找到对应的后端场景
        backend_scene = None
        for key, scene in web_game.game.scenes.items():
            if frontend_scene in key.lower():
                backend_scene = scene
                break
        
        if backend_scene:
            print(f"   对应场景: {backend_scene.name}")
            print(f"   场景角色: {backend_scene.characters}")
            
            for char_id in char_ids:
                backend_name = FRONTEND_MAPPING[char_id]
                exists = backend_name in backend_scene.characters
                print(f"   {'✅' if exists else '❌'} {char_id} -> {backend_name} {'✓' if exists else '✗'}")
                
                # 测试start_dialogue
                if exists:
                    result = web_game.start_dialogue(backend_name)
                    print(f"      对话测试: {'✅成功' if result['success'] else '❌失败'} - {result.get('message', '')}")
        else:
            print(f"   ❌ 未找到对应场景")

if __name__ == "__main__":
    debug_final()