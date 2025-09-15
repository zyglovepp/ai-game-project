#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
实际错误调试工具
模拟前端到后端的完整流程，找出"角色不存在"的具体原因
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import FoggyTownGame

# 前端映射表（来自game.js）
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

# 前端场景配置（来自game.js）
FRONTEND_SCENES = {
    'tavern': {
        'characters': [
            {'id': 'old-bartender', 'name': '老酒保'},
            {'id': 'mysterious-stranger', 'name': '神秘陌生人'}
        ]
    },
    'forest': {
        'characters': [
            {'id': 'mystery-girl', 'name': '神秘少女'},
            {'id': 'forest-witch', 'name': '森林女巫'},
            {'id': 'lost-traveler', 'name': '迷路的旅人'}
        ]
    },
    'castle': {
        'characters': [
            {'id': 'castle-ghost', 'name': '城堡幽灵'},
            {'id': 'old-guard', 'name': '老守卫'}
        ]
    },
    'market': {
        'characters': [
            {'id': 'mystery-merchant', 'name': '神秘商人'},
            {'id': 'fortune-teller', 'name': '占卜师'}
        ]
    },
    'harbor': {
        'characters': [
            {'id': 'old-sailor', 'name': '老水手'},
            {'id': 'mermaid-statue', 'name': '美人鱼雕像'}
        ]
    },
    'cave': {
        'characters': [
            {'id': 'cave-hermit', 'name': '洞穴隐士'},
            {'id': 'shadow-figure', 'name': '暗影人'}
        ]
    },
    'ruins': {
        'characters': [
            {'id': 'ruin-keeper', 'name': '遗迹守护者'},
            {'id': 'archaeologist', 'name': '考古学家'}
        ]
    }
}

def debug_actual_flow():
    """调试实际流程"""
    print("🔍 模拟前端到后端的完整流程")
    print("=" * 60)
    
    # 创建游戏实例
    game = FoggyTownGame()
    
    # 模拟每个场景的角色测试
    scene_mapping = {
        'tavern': 'Foggy Tavern',
        'forest': 'Forest Beyond',
        'castle': 'Old Castle',
        'market': 'Mysterious Market',
        'harbor': 'Foggy Harbor',  # 注意：这里可能有名称不匹配
        'cave': 'Dark Cave',
        'ruins': 'Ancient Ruins'
    }
    
    for frontend_scene, backend_scene_name in scene_mapping.items():
        print(f"\n📍 测试场景: {frontend_scene} -> {backend_scene_name}")
        
        # 设置当前场景
        for scene_key, scene_obj in game.scenes.items():
            if scene_obj.name == backend_scene_name:
                game.current_scene = scene_obj
                break
        
        print(f"   当前场景角色: {game.current_scene.characters}")
        
        # 测试该场景的所有角色
        if frontend_scene in FRONTEND_SCENES:
            for char_data in FRONTEND_SCENES[frontend_scene]['characters']:
                char_id = char_data['id']
                backend_name = FRONTEND_MAPPING.get(char_id)
                
                print(f"\n   🎭 测试角色: {char_id} -> {backend_name}")
                
                # 检查映射
                if backend_name is None:
                    print(f"      ❌ 映射缺失: {char_id}")
                    continue
                
                # 检查角色是否存在于当前场景
                if backend_name in game.current_scene.characters:
                    print(f"      ✅ 角色存在于当前场景")
                    
                    # 模拟start_dialogue调用
                    result = game.start_dialogue(backend_name)
                    if result['success']:
                        print(f"      ✅ start_dialogue成功")
                    else:
                        print(f"      ❌ start_dialogue失败: {result['message']}")
                else:
                    print(f"      ❌ 角色不存在于当前场景")
                    print(f"         场景角色: {game.current_scene.characters}")
                    print(f"         查找角色: {backend_name}")

if __name__ == "__main__":
    debug_actual_flow()