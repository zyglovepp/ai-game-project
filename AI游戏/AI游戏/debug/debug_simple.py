#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化错误调试工具
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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

def debug_simple():
    print("🔍 简化调试：检查场景角色匹配")
    print("=" * 50)
    
    from main import FoggyTownGame
    game = FoggyTownGame()
    
    # 检查每个场景
    scene_names = {
        'tavern': 'Foggy Tavern',
        'forest': 'Forest Beyond', 
        'castle': 'Old Castle',
        'market': 'Mysterious Market',
        'harbor': 'Foggy Harbor',  # 注意：这里可能有名称不匹配
        'cave': 'Dark Cave',
        'ruins': 'Ancient Ruins'
    }
    
    for frontend_scene, backend_scene_name in scene_names.items():
        print(f"\n📍 {frontend_scene} -> {backend_scene_name}")
        
        # 找到对应的后端场景
        backend_scene = None
        for scene_key, scene_obj in game.scenes.items():
            if scene_obj.name == backend_scene_name:
                backend_scene = scene_obj
                break
        
        if backend_scene:
            print(f"   场景角色: {backend_scene.characters}")
            
            # 检查前端映射
            from main import FoggyTownGame
            frontend_chars = {
                'tavern': ['old-bartender', 'mysterious-stranger'],
                'forest': ['mystery-girl', 'forest-witch', 'lost-traveler'],
                'castle': ['castle-ghost', 'old-guard'],
                'market': ['mystery-merchant', 'fortune-teller'],
                'harbor': ['old-sailor', 'mermaid-statue'],
                'cave': ['cave-hermit', 'shadow-figure'],
                'ruins': ['ruin-keeper', 'archaeologist']
            }
            
            for char_id in frontend_chars.get(frontend_scene, []):
                backend_name = FRONTEND_MAPPING[char_id]
                exists = backend_name in backend_scene.characters
                print(f"   {'✅' if exists else '❌'} {char_id} -> {backend_name} {'存在' if exists else '不存在'}")
        else:
            print(f"   ❌ 场景未找到")

if __name__ == "__main__":
    debug_simple()