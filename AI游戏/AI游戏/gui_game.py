import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import random
import time
from PIL import Image, ImageTk
import io
import threading
import os

# 定义游戏中的角色
class Character:
    def __init__(self, name, role, personality, dialogue_style):
        self.name = name
        self.role = role
        self.personality = personality
        self.dialogue_style = dialogue_style
        self.emotion = "neutral"
        self.appearance = {
            "Alicia": "年轻女性，金色长发，蓝色眼睛，穿着酒吧调酒师的服装，友善的表情",
            "Old Tom": "老年男性，灰色短发，满脸皱纹，穿着旧警察制服，严肃的表情",
            "Mystery Girl": "年轻女孩，黑色长发，紫色眼睛，穿着复古连衣裙，神秘的表情"
        }
        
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

# 定义AI集成类
class AIIntegration:
    def __init__(self, api_key=None):
        # 在实际应用中，API密钥应该从环境变量或配置文件中加载
        self.api_key = api_key
        
    def generate_dialogue(self, character, player_input, current_scene, history=None):
        """
        生成角色回应的对话
        """
        # 模拟生成的对话（实际应用中应替换为真实的API调用）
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
            
        return random.choice(mock_responses.get(character.name, {}).get(intent, ["..."]))
        
    def generate_character_image(self, character, emotion, scene=None):
        """
        生成角色的表情图片
        """
        # 在实际应用中，这里应该返回真实的图片
        # 这里我们只是返回一个None，表示图片生成成功
        return None

# 定义游戏主类
class FoggyTownGame:
    def __init__(self, root):
        # 创建游戏角色
        self.characters = {
            "Alicia": Character("Alicia", "调酒师", "热情好客但谨慎", "友好但谨慎"),
            "Old Tom": Character("Old Tom", "退休警察", "直率粗豪但善良", "直接不拐弯抹角"),
            "Mystery Girl": Character("Mystery Girl", "神秘少女", "诡异神秘", "隐晦充满隐喻")
        }
        
        # 创建样式
        self.style = ttk.Style()
        # 使用真正的透明背景
        self.style.configure("Transparent.TFrame", background="", borderwidth=0)
        self.style.configure("Transparent.TButton", background="", borderwidth=1, relief=tk.RAISED)
        self.style.configure("Transparent.TLabel", background="")
        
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
        
        # AI集成
        self.ai = AIIntegration()
        
        # GUI相关设置
        self.root = root
        self.root.title("迷雾镇 - AI跑团游戏")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # 设置中文字体
        self.default_font = ("SimHei", 10)
        
        # 初始化背景图片路径映射
        self.background_images = {
            "迷雾酒吧": "images/foggy_tavern_background.png",
            "废弃教堂": "images/abandoned_church_background.png",
            "镇外森林": "images/forest_beyond_background.png"
        }
        
        # 创建背景画布（作为底层）
        self.canvas = tk.Canvas(self.root)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # 初始化背景图片
        self.background_photo = None
        self.background_item = None
        
        # 创建一个覆盖整个窗口的透明框架层（用于放置UI组件）
        self.ui_frame = ttk.Frame(self.root)
        self.ui_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
        
        # 绑定事件，使画布大小改变时更新背景
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        
        # 创建顶部场景信息框架
        self.scene_frame = ttk.LabelFrame(self.ui_frame, text="场景", padding="10", style="Transparent.TFrame")
        self.scene_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 5))
        
        # 场景描述文本区域
        self.scene_text = scrolledtext.ScrolledText(self.scene_frame, wrap=tk.WORD, font=self.default_font, height=8, bg="#f0f0f0", relief=tk.FLAT)
        self.scene_text.pack(fill=tk.BOTH, expand=True)
        self.scene_text.config(state=tk.DISABLED)
        
        # 创建底部交互框架
        self.interaction_frame = ttk.Frame(self.ui_frame, style="Transparent.TFrame")
        self.interaction_frame.pack(fill=tk.BOTH, expand=True, pady=(5, 10))
        
        # 左侧按钮区域
        self.buttons_frame = ttk.Frame(self.interaction_frame, width=200, style="Transparent.TFrame")
        self.buttons_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(10, 5))
        
        # 创建游戏操作按钮
        self.btn_inventory = ttk.Button(self.buttons_frame, text="查看物品", command=self._show_inventory, style="Transparent.TButton")
        self.btn_inventory.pack(fill=tk.X, pady=5)
        
        self.btn_move = ttk.Button(self.buttons_frame, text="移动场景", command=self._move_scene, style="Transparent.TButton")
        self.btn_move.pack(fill=tk.X, pady=5)
        
        self.btn_examine = ttk.Button(self.buttons_frame, text="调查物品", command=self._examine_item, style="Transparent.TButton")
        self.btn_examine.pack(fill=tk.X, pady=5)
        
        self.btn_talk = ttk.Button(self.buttons_frame, text="与某人交谈", command=self._talk_to_character, style="Transparent.TButton")
        self.btn_talk.pack(fill=tk.X, pady=5)
        
        self.btn_quit = ttk.Button(self.buttons_frame, text="退出游戏", command=self._quit_game, style="Transparent.TButton")
        self.btn_quit.pack(fill=tk.X, pady=5)
        
        # 右侧对话和图片区域
        self.right_frame = ttk.Frame(self.interaction_frame, style="Transparent.TFrame")
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 10))
        
        # 创建对话历史文本区域
        self.dialogue_text = scrolledtext.ScrolledText(self.right_frame, wrap=tk.WORD, font=self.default_font, height=15, bg="#f0f0f0", relief=tk.FLAT)
        self.dialogue_text.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        self.dialogue_text.config(state=tk.DISABLED)
        
        # 创建图片显示区域
        self.image_frame = ttk.LabelFrame(self.right_frame, text="角色形象", padding="10", style="Transparent.TFrame")
        self.image_frame.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        
        # 图片标签
        self.image_label = ttk.Label(self.image_frame, text="暂无图片", style="Transparent.TLabel")
        self.image_label.pack(fill=tk.BOTH, expand=True)
        
        # 初始化游戏
        self._update_ui()
        self._display_welcome_message()
        
    def _update_ui(self):
        # 更新UI显示
        self._show_current_scene()
        self._update_background_image()
        
        # 更新按钮状态
        self.btn_examine.config(state=tk.NORMAL if self.current_scene.key_items else tk.DISABLED)
        self.btn_talk.config(state=tk.NORMAL if self.current_scene.characters else tk.DISABLED)
        
        # 确保UI框架在背景之上
        self.ui_frame.lift()
        
    def _display_welcome_message(self):
        # 显示欢迎信息
        self._append_dialogue("系统", "欢迎来到迷雾镇！")
        self._append_dialogue("系统", "你是一名偶然路过的旅行者，被迷雾笼罩的小镇吸引，决定进去一探究竟...")
        
    def _show_current_scene(self):
        # 显示当前场景
        self.scene_text.config(state=tk.NORMAL)
        self.scene_text.delete(1.0, tk.END)
        
        scene_info = f"【{self.current_scene.name}】\n\n"
        scene_info += f"{self.current_scene.description}\n\n"
        
        if self.current_scene.visited:
            scene_info += "你已经来过这里了，但也许还有什么你没注意到的细节...\n\n"
        else:
            self.current_scene.visited = True
            
        if self.current_scene.key_items:
            scene_info += "你注意到这里有一些可能重要的物品：\n"
            for item in self.current_scene.key_items:
                scene_info += f"- {item}\n"
            scene_info += "\n"
            
        if self.current_scene.characters:
            scene_info += "这里有一些人：\n"
            for char_name in self.current_scene.characters:
                char = self.characters[char_name]
                scene_info += f"- {char.name} ({char.role})\n"
                
        self.scene_text.insert(tk.END, scene_info)
        self.scene_text.config(state=tk.DISABLED)
        
    def _append_dialogue(self, speaker, message):
        # 添加对话到对话历史
        self.dialogue_text.config(state=tk.NORMAL)
        if self.dialogue_text.get(1.0, tk.END).strip():
            self.dialogue_text.insert(tk.END, "\n")
        self.dialogue_text.insert(tk.END, f"{speaker}：{message}")
        self.dialogue_text.see(tk.END)
        self.dialogue_text.config(state=tk.DISABLED)
        
    def _update_character_image(self, character, emotion):
        # 更新角色图片（在实际应用中应调用AI生成图片）
        # 这里只是一个示例实现，使用描述性文字
        emotion_descriptions = {
            "happy": "微笑",
            "sad": "哭泣",
            "angry": "愤怒",
            "fearful": "害怕",
            "surprised": "惊讶",
            "neutral": "平静"
        }
        
        # 显示图片生成的提示
        self.image_label.config(text=f"[AI生成了{character.name}{emotion_descriptions.get(emotion, '平静')}的图片]")
        
        # 注意：在实际应用中，这里应该显示真实的图片
        # 由于没有实际的图片生成API，我们只是显示提示信息
        
    def _update_background_image(self):
        # 更新背景图片
        scene_name = self.current_scene.name
        image_path = self.background_images.get(scene_name)
        
        if image_path:
            # 构建绝对路径
            abs_image_path = os.path.join(os.getcwd(), image_path)
            print(f"尝试加载背景图片: {abs_image_path}")
            if os.path.exists(abs_image_path):
                try:
                    # 对于图片格式，使用PIL加载
                    image = Image.open(abs_image_path)
                    # 调整图片大小以适应窗口
                    canvas_width = self.canvas.winfo_width()
                    canvas_height = self.canvas.winfo_height()
                    if canvas_width < 1 or canvas_height < 1:
                        canvas_width = self.root.winfo_width()
                        canvas_height = self.root.winfo_height()
                        if canvas_width < 1 or canvas_height < 1:
                            canvas_width = 800
                            canvas_height = 600
                        print(f"画布尺寸无效，使用窗口大小: {canvas_width}x{canvas_height}")
                    
                    # 保持图片比例
                    image.thumbnail((canvas_width, canvas_height), Image.LANCZOS)
                    photo = ImageTk.PhotoImage(image)
                    
                    # 清除旧的背景图片
                    if hasattr(self, 'background_photo') and self.background_photo:
                        self.canvas.delete(self.background_item)
                    
                    # 设置新的背景图片
                    self.background_photo = photo
                    self.background_item = self.canvas.create_image(0, 0, image=photo, anchor="nw")
                    # 确保背景在最底层
                    self.canvas.tag_lower(self.background_item)
                    print(f"成功加载背景图片: {scene_name}")
                except Exception as e:
                    print(f"加载背景图片失败: {e}")
                    # 如果无法加载图片，设置纯色背景
                    self._set_background_color()
            else:
                print(f"背景图片文件不存在: {abs_image_path}")
                # 设置纯色背景
                self._set_background_color()
        else:
            print(f"没有找到场景'{scene_name}'的背景图片路径")
            # 设置纯色背景
            self._set_background_color()
            
    def _set_background_color(self):
        # 根据场景设置纯色背景
        scene_colors = {
            "迷雾酒吧": "#2c2c2c",  # 深灰色
            "废弃教堂": "#1a1a1a",  # 黑色
            "镇外森林": "#1a1a2e"   # 深蓝色
        }
        
        # 清除旧的背景
        if hasattr(self, 'background_item'):
            self.canvas.delete(self.background_item)
        
        # 设置新的背景色
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        if canvas_width < 1 or canvas_height < 1:
            canvas_width = self.root.winfo_width()
            canvas_height = self.root.winfo_height()
            if canvas_width < 1 or canvas_height < 1:
                canvas_width = 800
                canvas_height = 600
        
        bg_color = scene_colors.get(self.current_scene.name, "#f0f0f0")
        self.background_item = self.canvas.create_rectangle(0, 0, canvas_width, canvas_height, fill=bg_color, outline="")
        self.canvas.tag_lower(self.background_item)
        
    def _on_canvas_configure(self, event):
        # 当画布大小改变时，更新背景图片
        # 避免不必要的循环更新
        if hasattr(self, 'last_canvas_width') and hasattr(self, 'last_canvas_height'):
            if abs(event.width - self.last_canvas_width) < 5 and abs(event.height - self.last_canvas_height) < 5:
                return  # 尺寸变化很小，忽略
        
        self.last_canvas_width = event.width
        self.last_canvas_height = event.height
        
        # 检查是否已经有UI框架，如果有，确保它在最上层
        if hasattr(self, 'ui_frame'):
            self.ui_frame.lift()
            
        # 更新背景图片
        self._update_background_image()
        
    def _show_inventory(self):
        # 显示玩家物品栏
        if not self.player_inventory:
            messagebox.showinfo("物品栏", "你的物品栏是空的。")
        else:
            inventory_text = "你的物品：\n"
            for item in self.player_inventory:
                inventory_text += f"- {item}\n"
            messagebox.showinfo("物品栏", inventory_text)
            
    def _move_scene(self):
        # 移动场景
        move_window = tk.Toplevel(self.root)
        move_window.title("移动场景")
        move_window.geometry("300x200")
        move_window.resizable(False, False)
        
        # 确保子窗口在主窗口上方
        move_window.grab_set()
        
        ttk.Label(move_window, text="你可以前往以下地点：", font=self.default_font).pack(pady=10)
        
        # 创建场景列表
        scene_listbox = tk.Listbox(move_window, font=self.default_font)
        scene_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        available_scenes = []
        for scene in self.scenes.values():
            if scene.name != self.current_scene.name:
                available_scenes.append(scene)
                scene_listbox.insert(tk.END, scene.name)
        
        def select_scene():
            selection = scene_listbox.curselection()
            if selection:
                index = selection[0]
                self.current_scene = available_scenes[index]
                move_window.destroy()
                self._update_ui()
                self._append_dialogue("系统", f"你来到了{self.current_scene.name}。")
        
        ttk.Button(move_window, text="确定", command=select_scene).pack(pady=10)
        
    def _examine_item(self):
        # 调查物品
        if not self.current_scene.key_items:
            messagebox.showinfo("调查物品", "这里没有可以调查的物品。")
            return
        
        examine_window = tk.Toplevel(self.root)
        examine_window.title("调查物品")
        examine_window.geometry("300x200")
        examine_window.resizable(False, False)
        
        # 确保子窗口在主窗口上方
        examine_window.grab_set()
        
        ttk.Label(examine_window, text="你想调查哪个物品？", font=self.default_font).pack(pady=10)
        
        # 创建物品列表
        item_listbox = tk.Listbox(examine_window, font=self.default_font)
        item_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for item in self.current_scene.key_items:
            item_listbox.insert(tk.END, item)
        
        def select_item():
            selection = item_listbox.curselection()
            if selection:
                index = selection[0]
                item = self.current_scene.key_items[index]
                examine_window.destroy()
                
                # 显示物品描述
                description = f"你仔细查看了{item}...\n\n"
                if item == "古老的日记本":
                    description += "这是一本看起来很旧的日记本，封面已经有些破损。第一页写着'1897年10月31日'。"
                elif item == "神秘符号":
                    description += "墙壁上刻着一些奇怪的符号，看起来像是某种古老的文字。"
                elif item == "发光的蘑菇":
                    description += "这些蘑菇在黑暗中发出微弱的蓝光，看起来有些诡异。"
                
                messagebox.showinfo("物品调查", description)
                
                # 将物品添加到物品栏
                if item not in self.player_inventory:
                    self.player_inventory.append(item)
                    self._append_dialogue("系统", f"你将{item}放进了背包。")
        
        ttk.Button(examine_window, text="确定", command=select_item).pack(pady=10)
        
    def _talk_to_character(self):
        # 与角色交谈
        if not self.current_scene.characters:
            messagebox.showinfo("与某人交谈", "这里没有人可以交谈。")
            return
        
        talk_window = tk.Toplevel(self.root)
        talk_window.title("与某人交谈")
        talk_window.geometry("300x200")
        talk_window.resizable(False, False)
        
        # 确保子窗口在主窗口上方
        talk_window.grab_set()
        
        ttk.Label(talk_window, text="你想和谁说话？", font=self.default_font).pack(pady=10)
        
        # 创建角色列表
        char_listbox = tk.Listbox(talk_window, font=self.default_font)
        char_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for char_name in self.current_scene.characters:
            char = self.characters[char_name]
            char_listbox.insert(tk.END, f"{char.name} ({char.role})")
        
        def select_character():
            selection = char_listbox.curselection()
            if selection:
                index = selection[0]
                char_name = self.current_scene.characters[index]
                char = self.characters[char_name]
                talk_window.destroy()
                
                # 打开对话窗口
                self._open_dialogue_window(char)
        
        ttk.Button(talk_window, text="确定", command=select_character).pack(pady=10)
        
    def _open_dialogue_window(self, character):
        # 打开对话窗口
        dialogue_window = tk.Toplevel(self.root)
        dialogue_window.title(f"与{character.name}交谈")
        dialogue_window.geometry("600x500")
        
        # 确保子窗口在主窗口上方
        dialogue_window.grab_set()
        
        # 创建对话历史文本区域
        dialogue_history = scrolledtext.ScrolledText(dialogue_window, wrap=tk.WORD, font=self.default_font, height=15)
        dialogue_history.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        dialogue_history.config(state=tk.DISABLED)
        
        # 初始对话信息
        def append_dialogue_history(speaker, message):
            dialogue_history.config(state=tk.NORMAL)
            if dialogue_history.get(1.0, tk.END).strip():
                dialogue_history.insert(tk.END, "\n")
            dialogue_history.insert(tk.END, f"{speaker}：{message}")
            dialogue_history.see(tk.END)
            dialogue_history.config(state=tk.DISABLED)
        
        append_dialogue_history("系统", f"你开始与{character.name}交谈。")
        append_dialogue_history("系统", f"({character.name}看起来{self._get_emotion_description(character.emotion)})")
        
        # 创建输入框和发送按钮
        input_frame = ttk.Frame(dialogue_window)
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        entry = ttk.Entry(input_frame, font=self.default_font)
        entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        def send_message():
            player_input = entry.get().strip()
            if player_input:
                # 添加玩家对话
                append_dialogue_history("你", player_input)
                entry.delete(0, tk.END)
                
                # 检查是否结束对话
                if player_input.lower() in ["再见", "拜拜", "停止", "exit"]:
                    append_dialogue_history("系统", f"你结束了与{character.name}的对话。")
                    send_button.config(state=tk.DISABLED)
                    return
                
                # 禁用发送按钮，模拟思考
                send_button.config(state=tk.DISABLED)
                append_dialogue_history("系统", "...")
                
                # 使用线程处理AI回应，避免界面卡顿
                def process_response():
                    # 获取角色回应
                    response = character.respond(player_input, self.current_scene)
                    
                    # 更新角色情绪
                    character._update_emotion(player_input)
                    
                    # 在主线程中更新UI
                    dialogue_window.after(1000, lambda: update_response(response))
                    
                def update_response(response):
                    # 移除思考提示
                    dialogue_history.config(state=tk.NORMAL)
                    last_line = dialogue_history.index("end-2l linestart")
                    dialogue_history.delete(last_line, tk.END)
                    dialogue_history.config(state=tk.DISABLED)
                    
                    # 添加角色回应
                    append_dialogue_history(character.name, response)
                    
                    # 更新角色图片
                    self._update_character_image(character, character.emotion)
                    
                    # 重新启用发送按钮
                    send_button.config(state=tk.NORMAL)
                
                # 启动线程处理回应
                threading.Thread(target=process_response).start()
        
        send_button = ttk.Button(input_frame, text="发送", command=send_message)
        send_button.pack(side=tk.RIGHT)
        
        # 按Enter键发送消息
        entry.bind("<Return>", lambda event: send_message())
        
        # 聚焦输入框
        entry.focus_set()
        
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
        
    def _quit_game(self):
        # 退出游戏
        if messagebox.askyesno("退出游戏", "确定要退出游戏吗？"):
            self.root.destroy()

# 启动游戏
if __name__ == "__main__":
    root = tk.Tk()
    game = FoggyTownGame(root)
    root.mainloop()