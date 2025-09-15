#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试跨场景对话功能
"""

import requests
import json

def test_cross_scene_dialogue():
    base_url = "http://127.0.0.1:5000"
    
    print("🎮 测试跨场景对话...")
    
    # 1. 当前在酒馆，尝试与森林的Forest Witch对话
    print("\n1️⃣ 当前在酒馆，尝试与Forest Witch对话")
    response = requests.post(f"{base_url}/api/start_dialogue", 
                           json={"character_name": "Forest Witch"})
    result = response.json()
    print(f"结果: {result}")
    
    # 2. 切换到森林场景
    print("\n2️⃣ 切换到森林场景")
    response = requests.post(f"{base_url}/api/move_scene", 
                           json={"scene_name": "Forest Beyond"})
    print(f"切换结果: {response.json()}")
    
    # 3. 在森林场景与Forest Witch对话
    print("\n3️⃣ 在森林场景与Forest Witch对话")
    response = requests.post(f"{base_url}/api/start_dialogue", 
                           json={"character_name": "Forest Witch"})
    result = response.json()
    print(f"结果: {result}")
    
    # 4. 获取当前场景的角色列表
    print("\n4️⃣ 当前场景角色列表")
    response = requests.get(f"{base_url}/api/game_state")
    data = response.json()
    print(f"当前场景: {data.get('current_scene')}")
    print(f"可用角色: {list(data.get('characters', {}).keys())}")

if __name__ == "__main__":
    test_cross_scene_dialogue()