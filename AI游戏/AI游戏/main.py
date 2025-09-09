import random
import time

# 定义游戏中的角色
class Character:
    def __init__(self, name, role, personality, dialogue_style):
        self.name = name
        self.role = role
        self.personality = personality
        self.dialogue_style = dialogue_style
        self.emotion = "neutral"
        
    def respond(self, player_input, current_scene):
        # 在实际实现中，这里应该调用AI模型生成回应
        # 这里使用简单的规则来模拟AI回应
        response = self._generate_response(player_input, current_scene)
        self._update_emotion(player_input)
        return response
        
    def _generate_response(self, player_input, current_scene):
        # 简单的对话生成逻辑，实际实现应替换为AI调用
        responses = {
            "Alicia": {
                "greeting": ["欢迎来到迷雾酒吧，需要喝点什么？", "你好啊，旅行者，第一次来迷雾镇吗？"],
                "question": ["关于这个小镇...有些事情还是不知道比较好。", "你想了解什么？我知道的都可以告诉你。"],
                "threat": ["请不要这样...这里的人都很敏感。", "冷静点，我们可以好好谈谈。"],
                "default": ["嗯...", "我明白了。", "有意思。"]
            },
            "Old Tom": {
                "greeting": ["嘿，小子，你是新来的吧？", "哼，又一个好奇的外来者。"],
                "question": ["你问这个干什么？该知道的自然会知道。", "想听故事？我可以给你讲三天三夜。"],
                "threat": ["小子，你想找架打吗？", "老子当年当警察的时候，你还没出生呢！"],
                "default": ["哈！", "嗯。", "继续说。"]
            },
            "Mystery Girl": {
                "greeting": ["...你能看到我？", "迷雾...遮蔽了真相..."],
                "question": ["答案就在迷雾中...", "当月亮变红时，一切都会揭晓。"],
                "threat": ["不要靠近...否则...", "迷雾会吞噬一切..."],
                "default": ["...", "...", "..."]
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
            
        return random.choice(responses[self.name][intent])
        
    def _update_emotion(self, player_input):
        # 根据玩家输入更新角色情绪
        if any(word in player_input.lower() for word in ["打", "杀", "揍", "威胁", "砍"]):
            self.emotion = "fearful" if self.name != "Old Tom" else "angry"
        elif any(word in player_input.lower() for word in ["你好", "谢谢", "请", "对不起"]):
            self.emotion = "happy"
        else:
            self.emotion = "neutral"

# 定义游戏中的场景
class Scene:
    def __init__(self, name, description, key_items, characters):
        self.name = name
        self.description = description
        self.key_items = key_items
        self.characters = characters
        self.visited = False

# 定义游戏主类
class FoggyTownGame:
    def __init__(self):
        # 创建游戏角色
        self.characters = {
            "Alicia": Character("Alicia", "调酒师", "热情好客但谨慎", "友好但谨慎"),
            "Old Tom": Character("Old Tom", "退休警察", "直率粗豪但善良", "直接不拐弯抹角"),
            "Mystery Girl": Character("Mystery Girl", "神秘少女", "诡异神秘", "隐晦充满隐喻")
        }
        
        # 创建游戏场景
        self.scenes = {
            "Foggy Tavern": Scene(
                "迷雾酒吧", 
                "温暖的灯光照亮了这个小小的酒吧，空气中弥漫着酒精和木柴的味道。几张破旧的桌子旁坐着几个看起来心事重重的镇民。",
                ["古老的日记本"],
                ["Alicia", "Old Tom"]
            ),
            "Abandoned Church": Scene(
                "废弃教堂", 
                "这座古老的教堂已经很久没有人打理了，墙壁上的壁画已经模糊不清，空气中弥漫着灰尘的味道。",
                ["神秘符号"],
                []
            ),
            "Forest Beyond": Scene(
                "镇外森林", 
                "茂密的树木遮挡了阳光，地面上覆盖着厚厚的落叶，不时传来奇怪的声音。",
                ["发光的蘑菇"],
                ["Mystery Girl"]
            )
        }
        
        # 设置初始场景
        self.current_scene = self.scenes["Foggy Tavern"]
        self.player_inventory = []
        self.game_over = False
    
    def start_game(self):
        # 游戏开始
        print("欢迎来到迷雾镇！")
        print("你是一名偶然路过的旅行者，被迷雾笼罩的小镇吸引，决定进去一探究竟...")
        print("\n")
        
        while not self.game_over:
            self._show_current_scene()
            self._show_available_actions()
            action = input("请输入你的选择：").strip().lower()
            self._process_action(action)
            print("\n")
            
    def _show_current_scene(self):
        # 显示当前场景
        print(f"=== {self.current_scene.name} ===")
        print(self.current_scene.description)
        
        if self.current_scene.visited:
            print("你已经来过这里了，但也许还有什么你没注意到的细节...")
        else:
            self.current_scene.visited = True
            
        if self.current_scene.key_items:
            print("你注意到这里有一些可能重要的物品：")
            for item in self.current_scene.key_items:
                print(f"- {item}")
                
        if self.current_scene.characters:
            print("这里有一些人：")
            for char_name in self.current_scene.characters:
                char = self.characters[char_name]
                print(f"- {char.name} ({char.role})")
                
    def _show_available_actions(self):
        # 显示可用的行动
        print("\n你可以：")
        print("1. 查看物品 (inventory)")
        print("2. 移动场景 (move)")
        
        if self.current_scene.key_items:
            print("3. 调查物品 (examine)")
            
        if self.current_scene.characters:
            print("4. 与某人交谈 (talk)")
            
        print("0. 退出游戏 (quit)")
        
    def _process_action(self, action):
        # 处理玩家的行动
        if action == "0" or action == "quit":
            self.game_over = True
            print("谢谢你玩迷雾镇！再见！")
        elif action == "1" or action == "inventory":
            self._show_inventory()
        elif action == "2" or action == "move":
            self._move_scene()
        elif action == "3" or action == "examine" and self.current_scene.key_items:
            self._examine_item()
        elif action == "4" or action == "talk" and self.current_scene.characters:
            self._talk_to_character()
        else:
            print("无效的选择，请重试。")
            
    def _show_inventory(self):
        # 显示玩家物品栏
        if not self.player_inventory:
            print("你的物品栏是空的。")
        else:
            print("你的物品：")
            for item in self.player_inventory:
                print(f"- {item}")
                
    def _move_scene(self):
        # 移动场景
        print("你可以前往以下地点：")
        for i, scene_name in enumerate(self.scenes.keys(), 1):
            if scene_name != self.current_scene.name:
                print(f"{i}. {scene_name}")
                
        choice = input("请输入你想去的地点编号：").strip()
        try:
            choice_idx = int(choice) - 1
            available_scenes = [scene for scene in self.scenes.values() if scene.name != self.current_scene.name]
            if 0 <= choice_idx < len(available_scenes):
                self.current_scene = available_scenes[choice_idx]
                print(f"你来到了{self.current_scene.name}。")
            else:
                print("无效的选择。")
        except ValueError:
            print("请输入有效的数字。")
            
    def _examine_item(self):
        # 调查物品
        print("你想调查哪个物品？")
        for i, item in enumerate(self.current_scene.key_items, 1):
            print(f"{i}. {item}")
            
        choice = input("请输入物品编号：").strip()
        try:
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(self.current_scene.key_items):
                item = self.current_scene.key_items[choice_idx]
                print(f"你仔细查看了{item}...")
                # 简单的物品描述
                if item == "古老的日记本":
                    print("这是一本看起来很旧的日记本，封面已经有些破损。第一页写着'1897年10月31日'。")
                elif item == "神秘符号":
                    print("墙壁上刻着一些奇怪的符号，看起来像是某种古老的文字。")
                elif item == "发光的蘑菇":
                    print("这些蘑菇在黑暗中发出微弱的蓝光，看起来有些诡异。")
                
                # 将物品添加到物品栏
                if item not in self.player_inventory:
                    self.player_inventory.append(item)
                    print(f"你将{item}放进了背包。")
            else:
                print("无效的选择。")
        except ValueError:
            print("请输入有效的数字。")
            
    def _talk_to_character(self):
        # 与角色交谈
        print("你想和谁说话？")
        for i, char_name in enumerate(self.current_scene.characters, 1):
            char = self.characters[char_name]
            print(f"{i}. {char.name} ({char.role})")
            
        choice = input("请输入人物编号：").strip()
        try:
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(self.current_scene.characters):
                char_name = self.current_scene.characters[choice_idx]
                char = self.characters[char_name]
                print(f"你开始与{char.name}交谈。")
                print(f"({char.name}看起来{self._get_emotion_description(char.emotion)})")
                
                # 简单的对话循环
                while True:
                    player_input = input("你说：").strip()
                    if player_input.lower() in ["再见", "拜拜", "停止", "exit"]:
                        print(f"你结束了与{char.name}的对话。")
                        break
                    
                    # 获取角色回应
                    response = char.respond(player_input, self.current_scene)
                    
                    # 模拟思考时间
                    print("...")
                    time.sleep(1)
                    
                    # 显示回应和生成的图片提示
                    print(f"{char.name}：{response}")
                    print(f"[AI生成了{char.name}{self._get_emotion_image_description(char.emotion)}的图片]")
            else:
                print("无效的选择。")
        except ValueError:
            print("请输入有效的数字。")
            
    def _get_emotion_description(self, emotion):
        # 获取情绪描述
        descriptions = {
            "happy": "很开心",
            "sad": "很悲伤",
            "angry": "很生气",
            "fearful": "很害怕",
            "surprised": "很惊讶",
            "neutral": "面无表情"
        }
        return descriptions.get(emotion, "面无表情")
        
    def _get_emotion_image_description(self, emotion):
        # 获取情绪图片描述
        descriptions = {
            "happy": "微笑",
            "sad": "哭泣",
            "angry": "愤怒",
            "fearful": "害怕",
            "surprised": "惊讶",
            "neutral": "平静"
        }
        return descriptions.get(emotion, "平静")

# 启动游戏
if __name__ == "__main__":
    game = FoggyTownGame()
    game.start_game()