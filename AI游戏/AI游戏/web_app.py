from flask import Flask, render_template, jsonify, request
import os
import sys
import random
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import FoggyTownGame, Character, Scene
from ai_integration import init_ai_client, get_ai_client

app = Flask(__name__, template_folder='templates', static_folder='static')

# 初始化游戏
class WebGame:
    def __init__(self):
        self.game = FoggyTownGame()
        self.current_dialogue_character = None
        self.dialogue_history = []

    def get_current_scene(self):
        scene = self.game.current_scene
        # 根据场景名称选择合适的背景图片
        background_images = {
            '迷雾酒吧': 'foggy_tavern_background.png',
            '废弃教堂': 'abandoned_church_background.png',
            '镇外森林': 'forest_beyond_background.png'
        }
        background_image = background_images.get(scene.name, 'foggy_tavern_background.png')
        
        return {
            'name': scene.name,
            'description': scene.description,
            'items': scene.key_items,
            'characters': [char_name for char_name in scene.characters],
            'visited': scene.visited,
            'background_image': background_image
        }
        
    def get_all_scenes(self):
        # 获取所有场景名称（除了当前场景）
        current_scene_name = self.game.current_scene.name
        return {
            'scenes': [scene.name for scene in self.game.scenes.values() 
                       if scene.name != current_scene_name]
        }

    def get_inventory(self):
        return self.game.player_inventory

    def move_scene(self, scene_name):
        # 处理场景名称，支持中英文名称匹配
        scene_mapping = {
            '迷雾酒吧': 'Foggy Tavern',
            '废弃教堂': 'Abandoned Church',
            '镇外森林': 'Forest Beyond',
            '神秘集市': 'Mysterious Market',
            '古老遗迹': 'Ancient Ruins',
            '黑暗洞穴': 'Dark Cave',
            '古老城堡': 'Old Castle',
            'Foggy Tavern': 'Foggy Tavern',
            'Abandoned Church': 'Abandoned Church',
            'Forest Beyond': 'Forest Beyond',
            'Mysterious Market': 'Mysterious Market',
            'Ancient Ruins': 'Ancient Ruins',
            'Dark Cave': 'Dark Cave',
            'Old Castle': 'Old Castle'
        }
        
        # 获取英文场景键名
        scene_key = scene_mapping.get(scene_name, scene_name)
        
        # 检查场景是否存在且不是当前场景
        if scene_key in self.game.scenes and self.game.scenes[scene_key].name != self.game.current_scene.name:
            self.game.current_scene = self.game.scenes[scene_key]
            return {'success': True, 'message': f'你来到了{self.game.current_scene.name}。'}
        return {'success': False, 'message': '无效的场景选择。'}

    def examine_item(self, item_name):
        if item_name in self.game.current_scene.key_items:
            descriptions = {
                '古老的日记本': '这是一本看起来很旧的日记本，封面已经有些破损。第一页写着"1897年10月31日"。',
                '神秘符号': '墙壁上刻着一些奇怪的符号，看起来像是某种古老的文字。',
                '发光的蘑菇': '这些蘑菇在黑暗中发出微弱的蓝光，看起来有些诡异。'
            }
            description = descriptions.get(item_name, f'你仔细查看了{item_name}...')
            
            if item_name not in self.game.player_inventory:
                self.game.player_inventory.append(item_name)
                return {'success': True, 'description': description, 'obtained': True}
            return {'success': True, 'description': description, 'obtained': False}
        return {'success': False, 'message': '该物品不存在。'}

    def start_dialogue(self, character_name):
        if character_name in self.game.current_scene.characters:
            self.current_dialogue_character = self.game.characters[character_name]
            emotion = self._get_emotion_description(self.current_dialogue_character.emotion)
            # 生成初始对话
            initial_message = self.current_dialogue_character.respond('greeting', self.game.current_scene)
            return {
                'success': True,
                'message': initial_message,
                'character': {
                    'name': self.current_dialogue_character.name,
                    'role': self.current_dialogue_character.role,
                    'emotion': emotion
                }
            }
        return {'success': False, 'message': '该角色不存在。'}

    def continue_dialogue(self, player_input):
        if self.current_dialogue_character:
            try:
                # 使用AI生成对话回复
                ai_client = get_ai_client()
                
                # 准备NPC信息
                npc_info = {
                    'name': self.current_dialogue_character.name,
                    'role': self.current_dialogue_character.role,
                    'description': self.current_dialogue_character.description,
                    'personality': self.current_dialogue_character.personality
                }
                
                # 准备场景上下文
                scene_context = {
                    'name': self.game.current_scene.name,
                    'description': self.game.current_scene.description,
                    'items': list(self.game.current_scene.key_items.keys()),
                    'characters': list(self.game.current_scene.characters.keys())
                }
                
                # 调用AI生成回复（包含文本和图像）
                ai_result = ai_client.generate_npc_response(
                    player_message=player_input,
                    npc_info=npc_info,
                    scene_context=scene_context,
                    dialogue_history=self.dialogue_history
                )
                
                # 提取文本回复
                response_text = ai_result.get("text", "抱歉，我现在无法回应。")
                
                # 获取图像数据（如果有）
                response_image = ai_result.get("image", None)
                
                # 更新对话历史
                self.dialogue_history.append({
                    'player': player_input,
                    'npc': response_text
                })
                
                # 限制历史长度，最多保留10轮对话
                if len(self.dialogue_history) > 10:
                    self.dialogue_history = self.dialogue_history[-10:]
                
                return {
                    'success': True,
                    'message': response_text,
                    'image': response_image,
                    'ai_generated': True
                }
                
            except Exception as e:
                print(f"AI对话生成失败: {e}")
                # 回退到游戏逻辑生成
                response = self.current_dialogue_character.respond(player_input, self.game.current_scene)
                return {
                    'success': True,
                    'message': response,
                    'image': None,
                    'ai_generated': False
                }
        return {'success': False, 'message': '没有正在进行的对话。'}

    def end_dialogue(self):
        self.current_dialogue_character = None
        self.dialogue_history = []  # 清空对话历史
        return {'success': True}

    def _get_emotion_description(self, emotion):
        descriptions = {
            'happy': '很开心',
            'sad': '很悲伤',
            'angry': '很生气',
            'fearful': '很害怕',
            'surprised': '很惊讶',
            'neutral': '面无表情'
        }
        return descriptions.get(emotion, '面无表情')

    def _get_emotion_image_description(self, emotion):
        descriptions = {
            'happy': '微笑',
            'sad': '哭泣',
            'angry': '愤怒',
            'fearful': '害怕',
            'surprised': '惊讶',
            'neutral': '平静'
        }
        return descriptions.get(emotion, '平静')

# 创建全局游戏实例
web_game = WebGame()

# 应用启动时初始化AI客户端
try:
    init_ai_client()
    print("✅ AI客户端已初始化")
except Exception as e:
    print(f"❌ AI客户端初始化失败: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/scene')
def get_scene():
    return jsonify(web_game.get_current_scene())

@app.route('/api/inventory')
def get_inventory():
    return jsonify({'items': web_game.get_inventory()})

@app.route('/api/scenes')
def get_scenes():
    return jsonify(web_game.get_all_scenes())

@app.route('/api/move_scene', methods=['POST'])
def move_scene():
    data = request.json
    return jsonify(web_game.move_scene(data.get('scene_name')))

@app.route('/api/examine_item', methods=['POST'])
def examine_item():
    data = request.json
    return jsonify(web_game.examine_item(data.get('item_name')))

@app.route('/api/start_dialogue', methods=['POST'])
def start_dialogue():
    data = request.json
    return jsonify(web_game.start_dialogue(data.get('character_name')))

@app.route('/api/send_dialogue', methods=['POST'])
def send_dialogue():
    data = request.json
    return jsonify(web_game.continue_dialogue(data.get('message')))

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '')
    context = data.get('context', {})
    
    try:
        from ai_integration import get_ai_client
        ai_client = get_ai_client()
        
        # 获取当前场景和角色信息
        scene_name = context.get('scene', 'tavern')
        
        # 获取当前场景信息
        current_scene = web_game.game.current_scene
        scene = {
            'name': current_scene.name,
            'description': current_scene.description,
            'characters': current_scene.characters  # 已经是字符串列表
        }
        
        # 构建NPC信息
        characters = scene.get('characters', [])
        if characters:
            # 获取第一个角色的详细信息
            char_name = characters[0]
            char_obj = web_game.game.characters.get(char_name, {})
            current_character = {
                'name': char_obj.name if hasattr(char_obj, 'name') else char_name,
                'description': char_obj.description if hasattr(char_obj, 'description') else '一个神秘的角色',
                'role': char_obj.role if hasattr(char_obj, 'role') else '未知角色',
                'personality': char_obj.personality if hasattr(char_obj, 'personality') else '神秘'
            }
        else:
            current_character = {
                'name': '神秘声音',
                'description': '一个神秘的声音从迷雾中传来',
                'role': '未知存在',
                'personality': '神秘而深沉'
            }
        
        # 生成AI响应
        try:
            # 调用AI生成回复（包含文本和图像）
            ai_result = ai_client.generate_npc_response(
                player_message=message,
                npc_info=current_character,
                scene_context={
                    'name': scene.get('name', '未知地点'),
                    'description': scene.get('description', '一个神秘的地方')
                },
                dialogue_history=context.get('history', [])
            )
            
            # 提取文本回复
            response_text = ai_result.get("text", "抱歉，我现在无法回应。")
            
            # 获取图像数据（如果有）
            response_image = ai_result.get("image", None)
        except Exception as e:
            print(f"AI调用失败，使用模拟响应: {e}")
            # 回退到模拟响应
            npc_name = current_character.get('name', '神秘声音')
            scene_name = scene.get('name', '未知地点')
            
            # 基于场景和角色的模拟响应
            mock_responses = {
                'Alicia': [
                    f"欢迎来到{scene_name}！我是Alicia，这里的调酒师。",
                    "这个小镇有很多秘密，你想了解什么？",
                    "迷雾笼罩着一切，但真相总会浮出水面。"
                ],
                'Old Tom': [
                    f"哼，{scene_name}...我在这地方待了几十年。",
                    "年轻人，好奇心太重可不是好事。",
                    "有些事情，还是不知道比较好。"
                ],
                'Mystery Girl': [
                    "迷雾...迷雾中隐藏着真相...",
                    "当月亮变红时，一切都会揭晓...",
                    "你...能看到我吗？"
                ]
            }
            
            import random
            if npc_name in mock_responses:
                response_text = random.choice(mock_responses[npc_name])
            else:
                response_text = f"欢迎来到{scene_name}，旅行者。这里充满了神秘和未知。"
            
            # 模拟响应没有图像
            response_image = None
        
        # 构建返回数据
        response_data = {
            'response': response_text,
            'character': current_character.get('name', '神秘声音'),
            'gameUpdate': {
                'newItem': None,
                'sceneChange': None,
                'healthChange': 0
            }
        }
        
        # 如果有图像数据，添加到返回数据中
        if response_image:
            response_data['image'] = response_image
        
        return jsonify(response_data)
        
    except RuntimeError as e:
        # AI未初始化的情况
        return jsonify({
            'response': 'AI功能尚未激活，请先激活AI对话功能。',
            'character': '系统',
            'error': str(e)
        })
    except Exception as e:
        print(f"AI对话失败: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'response': '抱歉，AI暂时无法回应，请稍后重试。',
            'character': '系统',
            'error': str(e)
        })

@app.route('/api/game/state', methods=['GET'])
def get_game_state():
    """获取当前游戏状态"""
    return jsonify({
        'currentScene': 'tavern',
        'playerState': {
            'health': 100,
            'maxHealth': 100,
            'inventory': [],
            'location': '迷雾酒馆'
        }
    })

@app.route('/api/game/save', methods=['POST'])
def save_game():
    """保存游戏"""
    data = request.json
    # 这里可以保存到数据库
    return jsonify({'status': 'success', 'message': '游戏已保存'})

@app.route('/api/game/load', methods=['GET'])
def load_game():
    """加载游戏"""
    return jsonify({
        'playerState': {
            'health': 100,
            'maxHealth': 100,
            'inventory': [],
            'location': '迷雾酒馆'
        },
        'currentScene': 'tavern'
    })

@app.route('/api/init_ai', methods=['POST'])
def init_ai():
    """初始化AI客户端"""
    data = request.json
    api_key = data.get('api_key')
    
    try:
        if not api_key:
            return jsonify({
                'success': False,
                'error': '请提供API密钥'
            })
        
        print(f"收到AI初始化请求，密钥长度: {len(api_key)}")
        
        from ai_integration import init_ai_client
        ai_client = init_ai_client(api_key)
        
        # 测试连接
        print("开始测试API连接...")
        if ai_client.test_connection():
            print("API连接测试成功")
            return jsonify({
                'success': True,
                'message': 'AI客户端初始化成功'
            })
        else:
            print("API连接测试失败")
            return jsonify({
                'success': False,
                'error': 'API连接测试失败，请检查API密钥是否正确'
            })
            
    except Exception as e:
        print(f"AI初始化失败: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'初始化失败: {str(e)}'
        })

@app.route('/api/auto_init_ai', methods=['GET'])
def auto_init_ai():
    """自动从环境变量初始化AI客户端"""
    try:
        api_key = os.getenv('SILICONFLOW_API_KEY')
        
        if not api_key:
            return jsonify({
                'success': False,
                'error': '未找到环境变量SILICONFLOW_API_KEY'
            })
        
        print(f"从环境变量获取API密钥，密钥长度: {len(api_key)}")
        
        from ai_integration import init_ai_client
        ai_client = init_ai_client(api_key)
        
        # 测试连接
        print("开始测试API连接...")
        if ai_client.test_connection():
            print("API连接测试成功")
            return jsonify({
                'success': True,
                'message': 'AI客户端自动初始化成功'
            })
        else:
            print("API连接测试失败")
            return jsonify({
                'success': False,
                'error': 'API连接测试失败，请检查环境变量中的API密钥是否正确'
            })
            
    except Exception as e:
        print(f"AI自动初始化失败: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'success': False,
            'error': f'自动初始化失败: {str(e)}'
        })

if __name__ == '__main__':
    # 确保templates和static目录存在
    for dir_name in ['templates', 'static']:
        dir_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), dir_name)
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
    app.run(debug=True, port=5000)