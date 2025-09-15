#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试场景切换功能
"""

import requests
import json

# 测试URL
base_url = "http://127.0.0.1:5000"

def test_scene_switch():
    print("🎮 开始测试场景切换功能...")
    
    # 1. 测试当前场景
    print("\n📍 测试1: 获取当前场景")
    response = requests.get(f"{base_url}/api/game_state")
    if response.status_code == 200:
        data = response.json()
        print(f"当前场景: {data.get('current_scene', '未知')}")
        print(f"当前场景角色: {list(data.get('characters', {}).keys())}")
    
    # 2. 测试切换到森林场景
    print("\n🌲 测试2: 切换到森林场景")
    response = requests.post(f"{base_url}/api/move_scene", 
                           json={"scene_name": "Forest Beyond"})
    print(f"响应: {response.json()}")
    
    # 3. 再次获取当前场景
    print("\n📍 测试3: 再次获取当前场景")
    response = requests.get(f"{base_url}/api/game_state")
    if response.status_code == 200:
        data = response.json()
        print(f"当前场景: {data.get('current_scene', '未知')}")
        print(f"当前场景角色: {list(data.get('characters', {}).keys())}")
        
        # 测试与Forest Witch对话
        print("\n🧙‍♀️ 测试4: 与Forest Witch对话")
        response = requests.post(f"{base_url}/api/start_dialogue",
                               json={"character_name": "Forest Witch"})
        print(f"对话响应: {response.json()}")
    
    # 4. 测试切换回酒馆
    print("\n🏠 测试5: 切换回酒馆")
    response = requests.post(f"{base_url}/api/move_scene", 
                           json={"scene_name": "Foggy Tavern"})
    print(f"响应: {response.json()}")
    
    # 5. 测试与酒馆角色对话
    print("\n🍺 测试6: 与酒馆角色对话")
    response = requests.get(f"{base_url}/api/game_state")
    if response.status_code == 200:
        data = response.json()
        characters = list(data.get('characters', {}).keys())
        print(f"酒馆角色: {characters}")
        
        if characters:
            response = requests.post(f"{base_url}/api/start_dialogue",
                                   json={"character_name": characters[0]})
            print(f"与{characters[0]}对话: {response.json()}")

if __name__ == "__main__":
    test_scene_switch()