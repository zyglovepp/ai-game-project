# AI集成示例
# 本文件展示如何集成AI模型来生成对话和人物图片

import requests
from PIL import Image
from io import BytesIO

class AIIntegration:
    def __init__(self, api_key=None):
        # 在实际应用中，API密钥应该从环境变量或配置文件中加载
        self.api_key = api_key
        
    def generate_dialogue(self, character, player_input, current_scene, history=None):
        """
        生成角色回应的对话
        参数:
            character: 角色对象
            player_input: 玩家输入
            current_scene: 当前场景
            history: 对话历史
        返回:
            生成的对话文本
        """
        # 在实际应用中，这里应该调用真实的AI API
        # 这里只是一个示例实现
        
        # 构建提示词
        prompt = self._build_dialogue_prompt(character, player_input, current_scene, history)
        
        try:
            # 模拟API调用
            # 在实际应用中，这里应该替换为真实的API调用代码
            # 例如OpenAI API调用
            # response = openai.Completion.create(
            #     engine="text-davinci-003",
            #     prompt=prompt,
            #     max_tokens=150,
            #     n=1,
            #     stop=None,
            #     temperature=0.7,
            #     api_key=self.api_key
            # )
            # generated_text = response.choices[0].text.strip()
            
            # 模拟生成的对话（实际应用中应替换为上面的API调用）
            generated_text = self._mock_dialogue_generation(character, player_input)
            
            return generated_text
        except Exception as e:
            print(f"生成对话时出错: {e}")
            # 返回一个默认回应
            return "我...我不知道该说什么。"
            
    def generate_character_image(self, character, emotion, scene=None):
        """
        生成角色的表情图片
        参数:
            character: 角色对象
            emotion: 角色情绪
            scene: 当前场景
        返回:
            图片对象（PIL.Image）
        """
        # 在实际应用中，这里应该调用真实的图像生成API
        # 这里只是一个示例实现
        
        # 构建图片生成的提示词
        prompt = self._build_image_prompt(character, emotion, scene)
        
        try:
            # 模拟API调用
            # 在实际应用中，这里应该替换为真实的API调用代码
            # 例如DALL-E API调用
            # response = openai.Image.create(
            #     prompt=prompt,
            #     n=1,
            #     size="1024x1024",
            #     api_key=self.api_key
            # )
            # image_url = response['data'][0]['url']
            # image_response = requests.get(image_url)
            # image = Image.open(BytesIO(image_response.content))
            
            # 模拟生成的图片（实际应用中应替换为上面的API调用）
            image = self._mock_image_generation(character, emotion)
            
            return image
        except Exception as e:
            print(f"生成图片时出错: {e}")
            # 返回一个默认图片或None
            return None
            
    def _build_dialogue_prompt(self, character, player_input, current_scene, history=None):
        """构建对话生成的提示词"""
        prompt = f""
        prompt += f"角色：{character.name}（{character.role}）\n"
        prompt += f"性格：{character.personality}，对话风格：{character.dialogue_style}\n"
        prompt += f"当前场景：{current_scene.name}\n"
        prompt += f"场景描述：{current_scene.description}\n"
        
        if history:
            prompt += "对话历史：\n"
            for i, (p, r) in enumerate(history, 1):
                prompt += f"玩家{i}：{p}\n"
                prompt += f"{character.name}{i}：{r}\n"
                
        prompt += f"玩家当前输入：{player_input}\n"
        prompt += f"请以{character.name}的身份，根据其性格和对话风格，生成一个自然的回应：\n"
        
        return prompt
        
    def _build_image_prompt(self, character, emotion, scene=None):
        """构建图片生成的提示词"""
        # 角色外观描述（在实际应用中，这部分信息应该存储在角色对象中）
        appearance = {
            "Alicia": "年轻女性，金色长发，蓝色眼睛，穿着酒吧调酒师的服装，友善的表情",
            "Old Tom": "老年男性，灰色短发，满脸皱纹，穿着旧警察制服，严肃的表情",
            "Mystery Girl": "年轻女孩，黑色长发，紫色眼睛，穿着复古连衣裙，神秘的表情"
        }
        
        # 情绪描述
        emotion_descriptions = {
            "happy": "开心地微笑，眼睛弯成月牙，嘴角上扬",
            "sad": "悲伤地哭泣，眼泪顺着脸颊流下，眉头紧锁",
            "angry": "愤怒地皱眉，眼睛圆睁，嘴巴紧闭或大喊",
            "fearful": "害怕地退缩，眼睛睁大，嘴巴微张，身体发抖",
            "surprised": "惊讶地瞪大眼睛，嘴巴张开成O形，身体微微后仰",
            "neutral": "面无表情，眼神平静，嘴巴紧闭"
        }
        
        prompt = f"""
        一个高质量的、细节丰富的插画，展示{character.name}，{appearance.get(character.name, "一个角色")}。
        角色处于{emotion_descriptions.get(emotion, "平静的")}状态。
        """
        
        if scene:
            prompt += f"背景是{scene.name}，{scene.description}"
            
        prompt += "风格：动漫风格，色彩鲜艳，细节丰富，高清。"
        
        return prompt
        
    def _mock_dialogue_generation(self, character, player_input):
        """模拟对话生成（用于演示，实际应用中应替换为真实的API调用）"""
        # 简单的模拟逻辑，根据角色和玩家输入生成回应
        mock_responses = {
            "Alicia": {
                "greeting": ["欢迎来到迷雾酒吧，有什么我可以帮你的吗？", "你好啊，今天过得怎么样？"],
                "question": ["关于这个问题...我有些话想说但又不知道怎么开口。", "这是个好问题，让我想想怎么回答你。"],
                "threat": ["请不要这样，我们可以好好沟通的。", "你吓到我了...为什么要这么说？"],
                "default": ["嗯，我明白你的意思。", "原来是这样啊。"]
            },
            "Old Tom": {
                "greeting": ["嘿，年轻人，又来酒吧了？", "今天想喝点什么？我请客。"],
                "question": ["这个问题问得好，让我给你讲讲当年的故事。", "想知道答案？先陪我喝一杯。"],
                "threat": ["小子，你是不是活腻了？敢这么跟我说话！", "别以为我老了就好欺负，我当年可是警察！"],
                "default": ["哼，有意思。", "继续说，我在听。"]
            },
            "Mystery Girl": {
                "greeting": ["...你能看到我？很少有人能注意到我。", "迷雾中的相遇...是命运的安排吗？"],
                "question": ["答案就在你的内心深处...", "当迷雾散尽，真相自然会浮现。"],
                "threat": ["不要靠近我！否则你会后悔的！", "迷雾会保护我的..."],
                "default": ["...", "..."]
            }
        }
        
        # 简单的意图识别
        if any(word in player_input.lower() for word in ["你好", "嗨", "您好", "早上好", "晚上好"]):
            intent = "greeting"
        elif any(word in player_input.lower() for word in ["什么", "为什么", "怎么", "哪里", "谁"]):
            intent = "question"
        elif any(word in player_input.lower() for word in ["打", "杀", "揍", "威胁", "砍"]):
            intent = "threat"
        else:
            intent = "default"
            
        import random
        return random.choice(mock_responses.get(character.name, {}).get(intent, ["..."]))
        
    def _mock_image_generation(self, character, emotion):
        """模拟图片生成（用于演示，实际应用中应替换为真实的API调用）"""
        # 在实际应用中，这里应该返回真实的图片
        # 这里我们只是返回一个None，表示图片生成成功
        return None

# 使用示例
if __name__ == "__main__":
    # 创建AI集成实例
    ai = AIIntegration()
    
    # 模拟一个角色
    class MockCharacter:
        def __init__(self, name, role, personality, dialogue_style):
            self.name = name
            self.role = role
            self.personality = personality
            self.dialogue_style = dialogue_style
    
    # 模拟一个场景
    class MockScene:
        def __init__(self, name, description):
            self.name = name
            self.description = description
    
    # 创建角色和场景
    alicia = MockCharacter("Alicia", "调酒师", "热情好客但谨慎", "友好但谨慎")
    foggy_tavern = MockScene("迷雾酒吧", "温暖的灯光照亮了这个小小的酒吧，空气中弥漫着酒精和木柴的味道。")
    
    # 生成对话
    player_input = "我要打你"
    response = ai.generate_dialogue(alicia, player_input, foggy_tavern)
    print(f"生成的对话：{response}")
    
    # 生成图片
    emotion = "fearful"  # 害怕的情绪
    image = ai.generate_character_image(alicia, emotion, foggy_tavern)
    print(f"图片生成{'成功' if image else '失败'}")