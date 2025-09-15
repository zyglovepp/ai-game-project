#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
角色映射调试工具
用于检查前后端角色映射是否正确
"""

import sys
import os

# 添加当前目录到Python路径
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

def debug_character_mapping():
    """调试角色映射"""
    print("🔍 角色映射调试工具")
    print("=" * 50)
    
    # 创建游戏实例
    game = FoggyTownGame()
    
    print("📋 后端实际角色名称:")
    backend_characters = list(game.characters.keys())
    for i, char in enumerate(backend_characters, 1):
        print(f"  {i:2d}. {char}")
    
    print(f"\n📋 前端映射表:")
    for i, (frontend_id, backend_name) in enumerate(FRONTEND_MAPPING.items(), 1):
        print(f"  {i:2d}. {frontend_id} -> {backend_name}")
    
    print(f"\n🔍 检查映射有效性:")
    missing_in_backend = []
    for frontend_id, backend_name in FRONTEND_MAPPING.items():
        if backend_name in backend_characters:
            print(f"  ✅ {frontend_id} -> {backend_name} (有效)")
        else:
            print(f"  ❌ {frontend_id} -> {backend_name} (后端不存在)")
            missing_in_backend.append(backend_name)
    
    print(f"\n🌍 各场景角色配置:")
    for scene_name, scene in game.scenes.items():
        print(f"\n  📍 {scene_name}:")
        for char_name in scene.characters:
            char = game.characters[char_name]
            print(f"    - {char.name} ({char.role})")
    
    print(f"\n🎯 问题诊断:")
    
    # 检查是否有后端角色在前端映射中缺失
    missing_in_frontend = []
    for backend_name in backend_characters:
        found = False
        for frontend_id, mapped_name in FRONTEND_MAPPING.items():
            if mapped_name == backend_name:
                found = True
                break
        if not found:
            missing_in_frontend.append(backend_name)
    
    if missing_in_backend:
        print(f"  ❌ 前端映射到不存在的后端角色: {missing_in_backend}")
    
    if missing_in_frontend:
        print(f"  ❌ 后端角色在前端映射中缺失: {missing_in_frontend}")
    
    if not missing_in_backend and not missing_in_frontend:
        print("  ✅ 所有映射都正确")
    
    return {
        'backend_characters': backend_characters,
        'frontend_mapping': FRONTEND_MAPPING,
        'missing_in_backend': missing_in_backend,
        'missing_in_frontend': missing_in_frontend,
        'scenes': {name: scene.characters for name, scene in game.scenes.items()}
    }

if __name__ == "__main__":
    debug_character_mapping()