#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
前端映射调试工具
用于检查前端场景中的角色ID是否正确映射到后端
"""

import json
import os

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
            {'id': 'old-bartender', 'name': '老酒保', 'description': '看起来经验丰富的酒保，似乎知道很多秘密'},
            {'id': 'mysterious-stranger', 'name': '神秘陌生人', 'description': '坐在角落里的神秘人物，散发着危险的气息'}
        ]
    },
    'forest': {
        'characters': [
            {'id': 'mystery-girl', 'name': '神秘少女', 'description': '一个神秘的女孩，似乎在等待着什么'},
            {'id': 'forest-witch', 'name': '森林女巫', 'description': '居住在森林深处的女巫，据说能实现愿望'},
            {'id': 'lost-traveler', 'name': '迷路的旅人', 'description': '看起来需要帮助的人，也许知道一些信息'}
        ]
    },
    'castle': {
        'characters': [
            {'id': 'castle-ghost', 'name': '城堡幽灵', 'description': '古老的城堡守护者，似乎有未完成的心愿'},
            {'id': 'old-guard', 'name': '老守卫', 'description': '忠诚的城堡守卫，虽然已经变成了幽灵'}
        ]
    },
    'market': {
        'characters': [
            {'id': 'mystery-merchant', 'name': '神秘商人', 'description': '出售各种奇异商品的商人'},
            {'id': 'fortune-teller', 'name': '占卜师', 'description': '能预知未来的神秘女子'}
        ]
    },
    'harbor': {
        'characters': [
            {'id': 'old-sailor', 'name': '老水手', 'description': '经历过无数风浪的老船长'},
            {'id': 'mermaid-statue', 'name': '美人鱼雕像', 'description': '会说话的神秘雕像'}
        ]
    },
    'cave': {
        'characters': [
            {'id': 'cave-hermit', 'name': '洞穴隐士', 'description': '独居在洞穴中的神秘老人'},
            {'id': 'shadow-figure', 'name': '暗影人', 'description': '居住在黑暗中的神秘存在'}
        ]
    },
    'ruins': {
        'characters': [
            {'id': 'ruin-keeper', 'name': '遗迹守护者', 'description': '守护着古老秘密的幽灵'},
            {'id': 'archaeologist', 'name': '考古学家', 'description': '研究古代文明的学者'}
        ]
    }
}

def debug_frontend_mapping():
    """调试前端映射"""
    print("🔍 前端角色映射调试")
    print("=" * 50)
    
    # 收集所有前端场景的角色ID
    all_frontend_ids = set()
    for scene_name, scene_data in FRONTEND_SCENES.items():
        for char in scene_data['characters']:
            all_frontend_ids.add(char['id'])
    
    print(f"📋 前端所有角色ID:")
    for i, char_id in enumerate(sorted(all_frontend_ids), 1):
        print(f"  {i:2d}. {char_id}")
    
    print(f"\n📋 前端映射表中的角色ID:")
    for i, char_id in enumerate(sorted(FRONTEND_MAPPING.keys()), 1):
        print(f"  {i:2d}. {char_id}")
    
    print(f"\n🔍 检查映射覆盖:")
    missing_in_mapping = []
    for char_id in all_frontend_ids:
        if char_id in FRONTEND_MAPPING:
            backend_name = FRONTEND_MAPPING[char_id]
            print(f"  ✅ {char_id} -> {backend_name}")
        else:
            print(f"  ❌ {char_id} (映射缺失)")
            missing_in_mapping.append(char_id)
    
    print(f"\n🌍 各场景角色配置:")
    for scene_name, scene_data in FRONTEND_SCENES.items():
        print(f"\n  📍 {scene_name}:")
        for char in scene_data['characters']:
            char_id = char['id']
            backend_name = FRONTEND_MAPPING.get(char_id, "❌ 映射缺失")
            print(f"    - {char_id} -> {backend_name} ({char['name']})")
    
    print(f"\n🎯 问题总结:")
    if missing_in_mapping:
        print(f"  ❌ 映射缺失的角色ID: {missing_in_mapping}")
    else:
        print("  ✅ 所有前端角色ID都有对应的映射")
    
    return {
        'all_frontend_ids': sorted(all_frontend_ids),
        'mapped_ids': sorted(FRONTEND_MAPPING.keys()),
        'missing_in_mapping': missing_in_mapping
    }

if __name__ == "__main__":
    debug_frontend_mapping()