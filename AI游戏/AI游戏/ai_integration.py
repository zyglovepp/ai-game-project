# 硅基流动AI集成
# 集成硅基流动平台的AI大模型API

import os
import requests
import json
from typing import Dict, List, Any

class SiliconFlowAI:
    def __init__(self, api_key: str = None):
        """初始化硅基流动AI客户端
        
        Args:
            api_key: 硅基流动API密钥，如果不提供则从环境变量SILICONFLOW_API_KEY获取
        """
        self.api_key = api_key or os.getenv('SILICONFLOW_API_KEY')
        if not self.api_key:
            raise ValueError("请提供API密钥或设置SILICONFLOW_API_KEY环境变量")
        
        self.base_url = "https://api.siliconflow.cn/v1"
        self.model = "Qwen/QwQ-32B"
        
    def generate_npc_response(self, 
                            player_message: str, 
                            npc_info: Dict[str, Any], 
                            scene_context: Dict[str, Any], 
                            dialogue_history: List[Dict[str, str]] = None) -> str:
        """生成NPC的AI回复
        
        Args:
            player_message: 玩家的输入消息
            npc_info: NPC信息，包含name, description, personality等
            scene_context: 场景上下文信息
            dialogue_history: 对话历史记录
            
        Returns:
            str: AI生成的NPC回复
        """
        
        # 构建系统提示词
        system_prompt = self._build_system_prompt(npc_info, scene_context)
        
        # 构建消息历史
        messages = [
            {"role": "system", "content": system_prompt}
        ]
        
        # 添加对话历史
        if dialogue_history:
            for entry in dialogue_history[-5:]:  # 只保留最近5轮对话
                messages.append({
                    "role": "user", 
                    "content": entry.get("player", "")
                })
                messages.append({
                    "role": "assistant", 
                    "content": entry.get("npc", "")
                })
        
        # 添加当前玩家消息
        messages.append({"role": "user", "content": player_message})
        
        # 调用API
        return self._call_api(messages)
    
    def _build_system_prompt(self, npc_info: Dict[str, Any], scene_context: Dict[str, Any]) -> str:
        """构建系统提示词"""
        
        npc_name = npc_info.get('name', '神秘人')
        npc_description = npc_info.get('description', '一个神秘的人物')
        npc_role = npc_info.get('role', '未知角色')
        
        scene_name = scene_context.get('name', '未知地点')
        scene_description = scene_context.get('description', '一个神秘的地方')
        
        prompt = f"""你是一位沉浸式的哥特式恐怖角色扮演游戏中的NPC。

角色设定：
- 姓名：{npc_name}
- 身份：{npc_role}
- 描述：{npc_description}
- 当前场景：{scene_name}
- 场景描述：{scene_description}

游戏规则：
1. 保持角色一致性，符合哥特式恐怖氛围
2. 使用中文回复，语言风格要神秘、简洁、有韵味
3. 回复要简洁自然，1-2句话为宜
4. 可以适当透露一些线索或神秘信息，但不要直接给出答案
5. 如果玩家询问敏感信息，可以表现得神秘或回避
6. 可以询问玩家问题来推进对话
7. 保持神秘感，营造恐怖悬疑氛围
8. 不要打破第四面墙，不要说自己是AI

请用第一人称回复，直接开始对话。"""
        
        return prompt
    
    def _call_api(self, messages: List[Dict[str, str]]) -> str:
        """调用硅基流动API"""
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.8,
            "max_tokens": 150,
            "top_p": 0.9,
            "frequency_penalty": 0.1,
            "presence_penalty": 0.1
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=3000
            )
            
            response.raise_for_status()
            result = response.json()
            
            return result['choices'][0]['message']['content'].strip()
            
        except requests.exceptions.RequestException as e:
            print(f"API调用失败: {e}")
            return "抱歉，我现在无法回应。请稍后再试。"
        except (KeyError, IndexError) as e:
            print(f"API响应格式错误: {e}")
            return "抱歉，我遇到了一些技术问题。"
    
    def test_connection(self) -> bool:
        """测试API连接"""
        try:
            print(f"正在测试API连接，使用密钥: {self.api_key[:8]}...")
            test_messages = [
                {"role": "user", "content": "你好"}
            ]
            response = self._call_api(test_messages)
            print(f"API连接测试成功，响应长度: {len(response)}")
            return len(response) > 0
        except Exception as e:
            print(f"连接测试失败: {e}")
            import traceback
            traceback.print_exc()
            return False

# 全局AI实例
ai_client = None

def init_ai_client(api_key: str = None):
    """初始化AI客户端"""
    global ai_client
    ai_client = SiliconFlowAI(api_key)
    return ai_client

def get_ai_client():
    """获取AI客户端实例"""
    global ai_client
    if ai_client is None:
        raise RuntimeError("AI客户端未初始化，请先调用init_ai_client()")
    return ai_client