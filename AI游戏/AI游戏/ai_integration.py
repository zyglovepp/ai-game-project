# 硅基流动AI集成
# 集成硅基流动平台的AI大模型API，包括对话和图像生成功能

import os
import requests
import json
import base64
from typing import Dict, List, Any, Optional, Tuple
from io import BytesIO
from PIL import Image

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
        self.chat_model = "Qwen/Qwen3-8B"
        self.image_model = "Kwai-Kolors/Kolors"
        
    def generate_npc_response(self, 
                            player_message: str, 
                            npc_info: Dict[str, Any], 
                            scene_context: Dict[str, Any], 
                            dialogue_history: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """生成NPC的AI回复和对应的表情图像
        
        Args:
            player_message: 玩家的输入消息
            npc_info: NPC信息，包含name, description, personality等
            scene_context: 场景上下文信息
            dialogue_history: 对话历史记录
            
        Returns:
            Dict: 包含text和image的字典，其中text是AI生成的NPC回复，image是base64格式的图像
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
        
        # 调用API获取文本回复
        text_response = self._call_api(messages)
        
        # 生成表情图像
        image_data = None
        try:
            # 生成图像提示词
            image_prompt = self._generate_image_prompt(npc_info, text_response, scene_context)
            
            # 调用图像生成API
            image_data = self.generate_image(image_prompt)
        except Exception as e:
            print(f"生成图像时出错: {e}")
        
        # 返回文本和图像
        return {
            "text": text_response,
            "image": image_data
        }
    
    def generate_image(self, prompt: str, base_image: Optional[str] = None) -> Optional[str]:
        """使用Kwai-Kolors/Kolors模型生成图像
        
        Args:
            prompt: 图像生成提示词
            base_image: 可选的基础图像（图生图），支持base64格式或文件路径
            
        Returns:
            str: base64格式的图像数据，失败时返回None
        """
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        # 构建图像生成请求数据
        data = {
            "model": self.image_model,
            "prompt": prompt,
            "n": 1,
            "size": "512x512"
        }
        
        # 如果有基础图像，添加到请求中（图生图）
        if base_image:
            # 检查base_image是否已经是base64格式
            if base_image.startswith("data:image/"):
                # 提取base64部分
                base64_data = base_image.split(",")[1]
            else:
                # 假设是文件路径，读取并转换为base64
                try:
                    with open(base_image, "rb") as f:
                        base64_data = base64.b64encode(f.read()).decode('utf-8')
                except:
                    print("无法读取基础图像文件")
                    base64_data = None
                    
            if base64_data:
                data["image"] = base64_data
                data["image_prompt"] = prompt
        
        try:
            response = requests.post(
                f"{self.base_url}/images/generations",
                headers=headers,
                json=data,
                timeout=60
            )
            
            response.raise_for_status()
            result = response.json()
            
            # 打印响应格式以便调试
            print(f"图像生成API响应: {json.dumps(result, ensure_ascii=False, indent=2)}")
            
            if "data" in result and len(result["data"]) > 0:
                # 尝试获取图像数据，适配不同模型的响应格式
                image_data = None
                first_data = result["data"][0]
                
                # 检查常见的图像数据字段
                if "b64_json" in first_data:
                    image_data = first_data["b64_json"]
                elif "image" in first_data:
                    image_data = first_data["image"]
                elif "url" in first_data:
                    # 如果返回的是URL，尝试下载并转换为base64
                    try:
                        img_response = requests.get(first_data["url"])
                        img_response.raise_for_status()
                        image_data = base64.b64encode(img_response.content).decode('utf-8')
                    except Exception as img_e:
                        print(f"下载图像失败: {img_e}")
                
                return image_data
            
            return None
        except requests.exceptions.RequestException as e:
            print(f"图像生成API调用失败: {e}")
            return None
        except (KeyError, IndexError) as e:
            print(f"图像生成API响应格式错误: {e}")
            return None
    
    def _generate_image_prompt(self, npc_info: Dict[str, Any], response_text: str, scene_context: Dict[str, Any]) -> str:
        """根据角色信息、对话内容和场景生成图像提示词
        
        Args:
            npc_info: NPC信息
            response_text: 对话内容
            scene_context: 场景信息
            
        Returns:
            str: 图像生成提示词
        """
        # 基础模板
        prompt_template = ""
        
        # 添加角色描述
        npc_name = npc_info.get('name', '神秘人')
        npc_description = npc_info.get('description', '一个神秘的人物')
        prompt_template += f"一个名为{npc_name}的角色，{npc_description}，"
        
        # 根据对话内容分析情绪并添加到提示词
        emotion = self._analyze_emotion(response_text)
        prompt_template += f"表现出{emotion}的表情，"
        
        # 添加场景元素
        scene_name = scene_context.get('name', '未知地点')
        scene_description = scene_context.get('description', '一个神秘的地方')
        prompt_template += f"在{scene_name}场景中，场景氛围是{scene_description}，"
        
        # 添加对话相关的元素
        key_elements = self._extract_key_elements(response_text)
        if key_elements:
            prompt_template += f"周围有{key_elements}，"
        
        # 添加视觉风格要求
        prompt_template += "游戏风格，高清，细节丰富，色彩鲜明，专业插画，4K，高质量，符合哥特式恐怖风格"
        
        return prompt_template
    
    def _analyze_emotion(self, text: str) -> str:
        """简单分析文本情绪
        
        Args:
            text: 要分析的文本
            
        Returns:
            str: 情绪描述
        """
        # 简单的关键词匹配情绪分析
        positive_words = ['开心', '高兴', '快乐', '愉悦', '满意', '喜欢', '欣慰']
        negative_words = ['生气', '难过', '伤心', '失望', '愤怒', '悲伤', '厌恶', '恐惧']
        neutral_words = ['平静', '正常', '普通', '一般', '平常']
        
        for word in positive_words:
            if word in text:
                return "开心"
        for word in negative_words:
            if word in text:
                if '恐惧' in word or '怕' in word:
                    return "恐惧"
                else:
                    return "生气"
        for word in neutral_words:
            if word in text:
                return "平静"
        
        # 检查特殊句型判断情绪
        if '?' in text and '你' in text:
            return "好奇"
        if '!' in text or '！' in text:
            return "激动"
        
        # 默认返回中性情绪
        return "神秘"
    
    def _extract_key_elements(self, text: str) -> str:
        """从文本中提取关键元素
        
        Args:
            text: 要分析的文本
            
        Returns:
            str: 关键元素描述
        """
        elements = []
        
        if '酒' in text or '酒馆' in text or '杯子' in text:
            elements.append('酒杯')
        if '书' in text or '卷轴' in text or '信' in text:
            elements.append('书籍')
        if '剑' in text or '武器' in text or '战斗' in text:
            elements.append('武器')
        if '魔法' in text or '咒语' in text or '法术' in text:
            elements.append('魔法元素')
        if '钥匙' in text or '门' in text or '锁' in text:
            elements.append('钥匙')
        if '光' in text or '蜡烛' in text or '火把' in text:
            elements.append('光源')
        
        return ','.join(elements) if elements else ''
    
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
        """调用硅基流动API进行对话生成"""
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            "model": self.chat_model,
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