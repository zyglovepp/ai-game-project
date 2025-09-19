#!/usr/bin/env python3
"""
设置API密钥的实用脚本
注意：请不要将.env文件提交到版本控制系统
"""

import os
import sys

def set_api_key():
    """设置API密钥"""
    print("🔑 设置SiliconFlow API密钥")
    print("=" * 40)
    print("⚠️  注意：.env文件包含敏感信息，请不要将其提交到版本控制系统！")
    print("=" * 40)
    
    # 检查现有API密钥
    current_key = os.getenv('SILICONFLOW_API_KEY')
    if current_key:
        print("当前已设置API密钥")
        choice = input("是否重新设置？(y/N): " ).strip().lower()
        if choice != 'y':
            return current_key
    
    # 获取新的API密钥
    api_key = input("请输入您的SiliconFlow API密钥: ").strip()
    if not api_key:
        print("❌ 未输入API密钥")
        return None
    
    # 设置环境变量
    os.environ['SILICONFLOW_API_KEY'] = api_key
    
    # 写入.env文件
    env_file = os.path.join(os.path.dirname(__file__), '.env')
    try:
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(f"SILICONFLOW_API_KEY={api_key}\n")
        print(f"✅ API密钥已保存到 {env_file}")
    except Exception as e:
        print(f"⚠️  写入.env文件失败: {e}")
        print("✅ 环境变量已设置")
    
    return api_key

if __name__ == "__main__":
    key = set_api_key()
    if key:
        print("\n🎉 API密钥设置完成！")
        print("现在可以重新启动服务器测试AI对话功能了。")
    else:
        print("\n❌ 未设置API密钥，AI功能将无法使用。")