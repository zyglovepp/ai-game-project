from flask import Flask, render_template, jsonify, request
import os
import sys
import random

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import FoggyTownGame, Character, Scene
from ai_integration import AIIntegration

app = Flask(__name__, template_folder='templates', static_folder='static')

# 初始化游戏
class WebGame:
    def __init__(self):
        self.game = FoggyTownGame()
        self.ai = AIIntegration()
        self.current_dialogue_character = None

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
            'Forest Beyond': 'Forest Beyond',
            'Abandoned Church': 'Abandoned Church',
            'Foggy Tavern': 'Foggy Tavern'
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
            # 使用游戏逻辑生成对话
            response = self.current_dialogue_character.respond(player_input, self.game.current_scene)
            
            # 更新角色情绪
            # self.current_dialogue_character._update_emotion(player_input)  # 已经在respond方法中调用
            
            return {
                'success': True,
                'message': response
            }
        return {'success': False, 'message': '没有正在进行的对话。'}

    def end_dialogue(self):
        self.current_dialogue_character = None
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

if __name__ == '__main__':
    # 确保templates和static目录存在
    for dir_name in ['templates', 'static']:
        dir_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), dir_name)
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
    app.run(debug=True, port=5000)