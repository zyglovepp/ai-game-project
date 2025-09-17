// 完整的AI游戏交互逻辑
class AIGame {
    constructor() {
        this.currentScene = 'tavern';
        this.playerState = {
            health: 100,
            maxHealth: 100,
            inventory: [],
            location: '迷雾酒馆',
            progress: 0
        };
        this.gameState = {
            scenes: {},
            characters: {},
            items: {},
            quests: {}
        };
        this.dialogueHistory = [];
        this.apiEndpoint = '/api';
        this.aiInitialized = false;
        this.init();
    }

    init() {
        this.setupGameData();
        this.setupEventListeners();
        this.loadGameState();
        this.updateUI();
        this.startGameLoop();
    }

    setupGameData() {
        // 游戏场景数据
        this.gameState.scenes = {
            'tavern': {
                id: 'tavern',
                name: '迷雾酒馆',
                description: '古老的酒馆笼罩在迷雾中，烛光摇曳，空气中弥漫着神秘的气息。酒馆的角落里坐着几个看起来很有故事的人。',
                background: '/static/images/foggy_tavern_background.png',
                items: [
                    { id: 'ancient-key', name: '古老钥匙', description: '一把锈迹斑斑的古老钥匙，似乎能开启某扇门', icon: '🔑', found: false },
                    { id: 'mysterious-letter', name: '神秘信件', description: '一封用古老文字书写的信件，内容似乎很重要', icon: '📜', found: false },
                    { id: 'wine-bottle', name: '红酒', description: '一瓶陈年的红酒，散发着诱人的香气', icon: '🍷', found: false }
                ],
                characters: [
                    { id: 'old-bartender', name: '老酒保', description: '看起来很有故事的老人', icon: '🧔', dialogue: '欢迎来到迷雾酒馆，年轻人。这里可不是普通的地方...' },
                    { id: 'mysterious-stranger', name: '神秘人', description: '戴着面具的陌生人', icon: '🎭', dialogue: '你在寻找什么？真相？还是只是另一个谎言？' }
                ],
                exits: ['forest', 'castle', 'market', 'harbor']
            },
            'forest': {
                id: 'forest',
                name: '幽暗森林',
                description: '茂密的森林深处，月光透过枝叶洒下斑驳的光影。远处传来奇怪的声音，让人不寒而栗。',
                background: '/static/images/forest_beyond_background.png',
                items: [
                    { id: 'magic-herb', name: '魔法草药', description: '散发着微光的神奇草药，具有治愈效果', icon: '🌿', found: false },
                    { id: 'old-compass', name: '古老罗盘', description: '指针永远指向北方的罗盘，看起来很古老', icon: '🧭', found: false },
                    { id: 'forest-map', name: '森林地图', description: '标记着秘密路径的地图，可能指引重要地点', icon: '🗺️', found: false }
                ],
                characters: [
                    { id: 'mystery-girl', name: '神秘少女', description: '一个神秘的女孩，似乎在等待着什么', icon: '👧', dialogue: '你终于来了...我一直在等你。' },
                    { id: 'forest-witch', name: '森林女巫', description: '居住在森林深处的女巫，据说能实现愿望', icon: '🧙‍♀️', dialogue: '森林在诉说着古老的秘密，你听到了吗？' },
                    { id: 'lost-traveler', name: '迷路的旅人', description: '看起来需要帮助的人，也许知道一些信息', icon: '🚶', dialogue: '我在这里迷路了三天...这片森林有古怪。' }
                ],
                exits: ['tavern', 'castle', 'cave', 'ruins']
            },
            'castle': {
                id: 'castle',
                name: '古老城堡',
                description: '废弃的城堡矗立在山巅，石墙上爬满了青苔。城堡内部传来诡异的声音，似乎有什么在等待着。',
                background: '/static/images/abandoned_church_background.png',
                items: [
                    { id: 'castle-key', name: '城堡钥匙', description: '开启古老城堡深处的钥匙', icon: '🗝️', found: false },
                    { id: 'ancient-book', name: '古籍', description: '记载着古老秘密的书籍，封面有奇怪的符号', icon: '📚', found: false },
                    { id: 'royal-crown', name: '王冠', description: '象征权力的古老王冠，散发着神秘光芒', icon: '👑', found: false }
                ],
                characters: [
                    { id: 'castle-ghost', name: '城堡幽灵', description: '古老的城堡守护者，似乎有未完成的心愿', icon: '👻', dialogue: '我已经在这里等待了三百年...等待着那个能解开诅咒的人。' },
                    { id: 'old-guard', name: '老守卫', description: '忠诚的城堡守卫，虽然已经变成了幽灵', icon: '⚔️', dialogue: '想要通过这里？先回答我的问题。' }
                ],
                exits: ['tavern', 'forest', 'tower', 'dungeon']
            },
            'market': {
                id: 'market',
                name: '迷雾集市',
                description: '古老的集市隐藏在迷雾中，各种奇异的商贩在这里出售着神秘的商品。空气中弥漫着香料和魔法的气息。',
                background: '/static/images/market_background.png',
                items: [
                    { id: 'magic-potion', name: '魔法药水', description: '一瓶闪烁着蓝光的药水，据说能恢复魔力', icon: '🧪', found: false },
                    { id: 'crystal-ball', name: '水晶球', description: '能看到过去和未来的神秘球体', icon: '🔮', found: false },
                    { id: 'merchant-map', name: '商人地图', description: '标记着秘密商路的古老地图', icon: '🗺️', found: false }
                ],
                characters: [
                    { id: 'mystery-merchant', name: '神秘商人', description: '出售各种奇异商品的商人', icon: '🧙‍♂️', dialogue: '年轻人，我这有你需要的东西，就看你付不付得起代价...' },
                    { id: 'fortune-teller', name: '占卜师', description: '能预知未来的神秘女子', icon: '👳‍♀️', dialogue: '你的命运充满了迷雾，但我看到了一丝光明...' }
                ],
                exits: ['tavern', 'harbor', 'blacksmith']
            },
            'harbor': {
                id: 'harbor',
                name: '迷雾港口',
                description: '古老的港口被浓雾笼罩，破旧的船只停靠在岸边。远处传来海浪的声音，仿佛在诉说一个古老的故事。',
                background: '/static/images/harbor_background.png',
                items: [
                    { id: 'captain-log', name: '船长日志', description: '记载着航海秘密的古老日志', icon: '📔', found: false },
                    { id: 'golden-compass', name: '黄金罗盘', description: '指向宝藏方向的神奇罗盘', icon: '🧭', found: false },
                    { id: 'pearl-necklace', name: '珍珠项链', description: '来自深海的珍贵项链，散发着微光', icon: '📿', found: false }
                ],
                characters: [
                    { id: 'old-sailor', name: '老水手', description: '经历过无数风浪的老船长', icon: '⚓', dialogue: '这片海域隐藏着无数的秘密，年轻人，你想知道什么？' },
                    { id: 'mermaid-statue', name: '美人鱼雕像', description: '会说话的神秘雕像', icon: '🗿', dialogue: '曾经有位水手在这里听到了美人鱼的歌声，然后他就消失了...' }
                ],
                exits: ['tavern', 'market', 'lighthouse']
            },
            'cave': {
                id: 'cave',
                name: '神秘洞穴',
                description: '幽深的洞穴中闪烁着奇异的光芒，墙壁上刻满了古老的符文。深处传来奇怪的声音，让人不寒而栗。',
                background: '/static/images/cave_background.png',
                items: [
                    { id: 'dragon-scale', name: '龙鳞', description: '传说中的龙留下的鳞片，坚不可摧', icon: '🐉', found: false },
                    { id: 'crystal-shard', name: '水晶碎片', description: '蕴含着强大魔力的水晶碎片', icon: '💎', found: false },
                    { id: 'ancient-scroll', name: '古老卷轴', description: '记载着失传魔法的卷轴', icon: '📜', found: false }
                ],
                characters: [
                    { id: 'cave-hermit', name: '洞穴隐士', description: '独居在洞穴中的神秘老人', icon: '🧙‍♂️', dialogue: '我在这里生活了七十年，见过常人无法想象的事情...' },
                    { id: 'shadow-figure', name: '暗影人', description: '居住在黑暗中的神秘存在', icon: '👤', dialogue: '光明会让人盲目，只有黑暗中才能看清真相...' }
                ],
                exits: ['forest', 'ruins', 'underground']
            },
            'ruins': {
                id: 'ruins',
                name: '古代遗迹',
                description: '被时间遗忘的古老遗迹，断壁残垣间隐约可见昔日的辉煌。石柱上刻满了神秘的符文，仿佛在诉说一个古老的秘密。',
                background: '/static/images/ruins_background.png',
                items: [
                    { id: 'ancient-amulet', name: '古老护身符', description: '能保护佩戴者免受邪恶侵害的护身符', icon: '📿', found: false },
                    { id: 'stone-tablet', name: '石碑', description: '记载着远古文明秘密的石碑', icon: '🗿', found: false },
                    { id: 'golden-idol', name: '黄金神像', description: '古老文明崇拜的神像，蕴含着神秘力量', icon: '🏺', found: false }
                ],
                characters: [
                    { id: 'ruin-keeper', name: '遗迹守护者', description: '守护着古老秘密的幽灵', icon: '👻', dialogue: '这里埋藏着过去的秘密，只有真正的勇者才能揭开真相...' },
                    { id: 'archaeologist', name: '考古学家', description: '研究古代文明的学者', icon: '👨‍🔬', dialogue: '这些遗迹的历史比我们想象的还要久远...' }
                ],
                exits: ['forest', 'cave', 'temple']
            }
        };
    }

    setupEventListeners() {
        // AI初始化按钮
        const initAiBtn = document.getElementById('init-ai-btn');
        if (initAiBtn) {
            initAiBtn.addEventListener('click', () => this.initAI());
        }

        // 场景切换按钮
        document.querySelectorAll('.scene-option').forEach(option => {
            option.addEventListener('click', (e) => {
                const sceneId = e.currentTarget.getAttribute('data-scene');
                this.changeScene(sceneId);
            });
        });

        // 物品点击
        document.addEventListener('click', (e) => {
            if (e.target.closest('.item-card')) {
                const itemCard = e.target.closest('.item-card');
                const itemId = itemCard.getAttribute('data-item');
                this.collectItem(itemId);
            }
            
            if (e.target.closest('.character-card')) {
                const charCard = e.target.closest('.character-card');
                const charId = charCard.getAttribute('data-character');
                this.startDialogue(charId);
            }
        });

        // 对话发送 - 修复选择器
        const sendButton = document.getElementById('send-dialogue');
        const messageInput = document.getElementById('player-input');
        
        if (sendButton) {
            sendButton.addEventListener('click', () => this.sendMessage());
        }
        
        if (messageInput) {
            messageInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') this.sendMessage();
            });
        }

        // 清空对话按钮
        const clearButton = document.getElementById('clear-dialogue-btn');
        if (clearButton) {
            clearButton.addEventListener('click', () => {
                const messagesContainer = document.querySelector('.dialogue-messages');
                if (messagesContainer) {
                    messagesContainer.innerHTML = '';
                }
            });
        }

        // 模态框控制
        document.querySelectorAll('[data-modal]').forEach(button => {
            button.addEventListener('click', (e) => {
                const modalId = e.target.getAttribute('data-modal');
                this.openModal(modalId);
            });
        });

        document.querySelectorAll('.close-modal').forEach(button => {
            button.addEventListener('click', (e) => {
                const modal = e.target.closest('.modal');
                this.closeModal(modal.id);
            });
        });

        // 动作按钮
        document.querySelectorAll('.action-btn').forEach(button => {
            button.addEventListener('click', (e) => {
                const action = e.target.getAttribute('data-action');
                this.performAction(action);
            });
        });

        // 底部操作按钮
        const moveSceneBtn = document.getElementById('move-scene');
        if (moveSceneBtn) {
            moveSceneBtn.addEventListener('click', () => this.showMoveSceneModal());
        }

        const examineItemsBtn = document.getElementById('examine-items');
        if (examineItemsBtn) {
            examineItemsBtn.addEventListener('click', () => this.showExamineItemsModal());
        }

        const journalBtn = document.getElementById('journal-btn');
        if (journalBtn) {
            journalBtn.addEventListener('click', () => this.openModal('journal-modal'));
        }
    }

    async sendMessage() {
        const input = document.getElementById('player-input');
        const message = input.value.trim();
        
        if (!message) return;

        // 添加玩家消息到对话
        this.addDialogueMessage('你', message, 'player');
        input.value = '';

        try {
            // 发送到AI API
            const response = await fetch(`${this.apiEndpoint}/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: message,
                    context: {
                        scene: this.currentScene,
                        playerState: this.playerState,
                        history: this.dialogueHistory
                    }
                })
            });

            if (!response.ok) {
                // HTTP错误状态
                const errorData = await response.json();
                throw new Error(errorData.message || `HTTP ${response.status}`);
            }

            const data = await response.json();
            
            if (!data.response) {
                // 数据格式错误
                throw new Error('API返回数据格式错误');
            }
            
            // 添加AI响应，传递图像数据（如果有）
            this.addDialogueMessage(data.character || '系统', data.response, 'character', data.image);
            
            // 更新游戏状态
            if (data.gameUpdate) {
                this.applyGameUpdate(data.gameUpdate);
            }
            
            this.dialogueHistory.push({
                player: message,
                ai: data.response,
                timestamp: Date.now()
            });

        } catch (error) {
            console.error('AI响应失败:', error);
            
            // 更精确的错误处理
            let errorMessage = '抱歉，暂时无法获得AI回应。';
            
            if (error.message.includes('Failed to fetch')) {
                errorMessage = '网络连接失败，请检查网络连接后重试。';
            } else if (error.message.includes('timeout')) {
                errorMessage = 'AI响应超时，请稍后重试。';
            } else if (error.message) {
                errorMessage = error.message;
            }
            
            this.addDialogueMessage('系统', errorMessage, 'system');
        }
    }

    addDialogueMessage(speaker, message, type, image = null) {
        const messagesContainer = document.querySelector('.dialogue-messages');
        if (!messagesContainer) return;

        const messageEl = document.createElement('div');
        messageEl.className = `dialogue-message ${type}`;
        
        // 基本消息内容
        let messageHtml = `
            <div class="speaker">${speaker}</div>
            <div class="message-text">${message}</div>
        `;
        
        // 如果有图像数据且是角色消息，添加图像
        if (image && type === 'character') {
            messageHtml += `
                <div class="message-image">
                    <img src="data:image/png;base64,${image}" alt="${speaker}的表情" class="character-emotion-image">
                </div>
            `;
        }
        
        messageEl.innerHTML = messageHtml;
        messagesContainer.appendChild(messageEl);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    async changeScene(sceneId) {
        if (!this.gameState.scenes[sceneId]) return;

        try {
            // 获取后端场景名称映射
            const sceneNameMap = {
                'tavern': 'Foggy Tavern',
                'forest': 'Forest Beyond',
                'castle': 'Old Castle',
                'market': 'Mysterious Market',
                'harbor': 'Foggy Harbor',
                'cave': 'Dark Cave',
                'ruins': 'Ancient Ruins'
            };
            
            const backendSceneName = sceneNameMap[sceneId] || sceneId;
            
            // 调用后端API同步场景
            const response = await fetch(`${this.apiEndpoint}/move_scene`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    scene_name: backendSceneName
                })
            });

            const data = await response.json();
            
            if (data.success) {
                // 同步更新前端状态
                this.currentScene = sceneId;
                this.playerState.location = this.gameState.scenes[sceneId].name;
                
                // 更新场景显示
                this.updateSceneDisplay();
                this.updateBackground();
                this.closeModal('scene-selector');
                
                // 添加场景切换消息
                this.addDialogueMessage('系统', data.message, 'system');
            } else {
                this.addDialogueMessage('系统', data.message || '场景切换失败', 'system');
            }
        } catch (error) {
            console.error('场景切换失败:', error);
            this.addDialogueMessage('系统', '场景切换失败，请稍后重试。', 'system');
        }
    }

    updateSceneDisplay() {
        const scene = this.gameState.scenes[this.currentScene];
        if (!scene) return;

        // 更新场景信息
        const sceneNameEl = document.querySelector('.scene-name');
        const sceneDescEl = document.querySelector('.scene-description');
        
        if (sceneNameEl) sceneNameEl.textContent = scene.name;
        if (sceneDescEl) sceneDescEl.textContent = scene.description;

        // 更新物品列表
        this.updateItemsList(scene);
        
        // 更新人物列表
        this.updateCharactersList(scene);
        
        // 更新场景角色卡牌展示
        this.updateSceneCharactersCards();
    }

    // 更新场景角色卡牌展示
    updateSceneCharactersCards() {
        const scene = this.gameState.scenes[this.currentScene];
        const container = document.getElementById('scene-characters-cards');
        
        if (!container || !scene || !scene.characters) return;
        
        container.innerHTML = '';
        
        scene.characters.forEach(character => {
            const card = this.createCharacterFloatCard(character);
            container.appendChild(card);
        });
    }

    // 创建角色悬浮卡牌
    createCharacterFloatCard(character) {
        const card = document.createElement('div');
        card.className = 'character-float-card';
        card.dataset.characterId = character.id;
        
        card.innerHTML = `
            <div class="character-avatar">
                <i class="${character.icon}"></i>
            </div>
            <div class="character-info">
                <h4 class="character-name">${character.name}</h4>
                <p class="character-description">${character.description}</p>
                <div class="character-interact">
                    <span class="interact-btn">开始对话</span>
                </div>
            </div>
        `;
        
        // 添加点击事件
        card.addEventListener('click', () => {
            this.startDialogue(character.id);
        });
        
        return card;
    }

    updateItemsList(scene) {
        const itemsGrid = document.querySelector('.items-grid');
        if (!itemsGrid) return;

        itemsGrid.innerHTML = '';
        scene.items.forEach(item => {
            if (!item.found) {
                const itemCard = document.createElement('div');
                itemCard.className = 'item-card';
                itemCard.setAttribute('data-item', item.id);
                itemCard.innerHTML = `
                    <div class="item-icon">${item.icon}</div>
                    <div class="item-name">${item.name}</div>
                    <div class="item-desc">${item.description}</div>
                `;
                itemsGrid.appendChild(itemCard);
            }
        });
    }

    updateCharactersList(scene) {
        const charactersList = document.querySelector('#scene-characters');
        if (!charactersList) return;

        charactersList.innerHTML = '';
        scene.characters.forEach(character => {
            const charCard = document.createElement('div');
            charCard.className = 'character-card';
            charCard.setAttribute('data-character', character.id);
            charCard.innerHTML = `
                <div class="character-icon">${character.icon}</div>
                <div class="character-name">${character.name}</div>
                <div class="character-desc">${character.description}</div>
            `;
            charactersList.appendChild(charCard);
        });
    }

    collectItem(itemId) {
        const scene = this.gameState.scenes[this.currentScene];
        const item = scene.items.find(i => i.id === itemId);
        
        if (!item || item.found) return;

        item.found = true;
        this.playerState.inventory.push(item);
        
        // 更新UI
        this.updatePlayerInventory();
        this.updateSceneDisplay();
        
        // 显示通知
        this.showNotification(`获得了 ${item.name}!`);
        
        // 添加对话消息
        this.addDialogueMessage('系统', `你发现了 ${item.name}: ${item.description}`, 'system');
    }

    showMoveSceneModal() {
        const modalContent = this.createSceneSelector();
        this.openModal('scene-modal');
        
        // 更新场景选择器内容
        const sceneOptions = document.getElementById('scene-options');
        if (sceneOptions) {
            sceneOptions.innerHTML = modalContent;
            
            // 重新绑定事件
            sceneOptions.querySelectorAll('.scene-option-card').forEach(card => {
                card.addEventListener('click', (e) => {
                    const sceneId = e.currentTarget.getAttribute('data-scene');
                    this.changeScene(sceneId);
                    this.closeModal('scene-modal');
                });
            });
        }
    }

    showExamineItemsModal() {
        const modalContent = this.createItemsList();
        this.openModal('item-modal');
        
        // 更新物品详情内容
        const itemDescription = document.querySelector('#item-description');
        if (itemDescription) {
            itemDescription.innerHTML = modalContent;
            
            // 重新绑定事件
            itemDescription.querySelectorAll('.item-card').forEach(card => {
                card.addEventListener('click', (e) => {
                    const itemId = e.currentTarget.getAttribute('data-item');
                    this.collectItem(itemId);
                    this.closeModal('item-modal');
                });
            });
        }
    }

    showJournalModal() {
        const journalContent = this.createJournalContent();
        this.openModal('journal-modal');
        
        // 更新日志内容
        const journalContentEl = document.querySelector('#journal-modal .journal-content');
        if (journalContentEl) {
            journalContentEl.innerHTML = journalContent;
        }
    }

    createSceneSelector() {
        let html = '<div class="scene-options-grid">';
        const currentScene = this.gameState.scenes[this.currentScene];
        
        if (currentScene && currentScene.exits) {
            currentScene.exits.forEach(sceneId => {
                const scene = this.gameState.scenes[sceneId];
                if (scene) {
                    html += `
                        <div class="scene-option-card" data-scene="${sceneId}">
                            <div class="scene-image">
                                <i class="fas fa-map-marker-alt"></i>
                            </div>
                            <div class="scene-info">
                                <h3>${scene.name}</h3>
                                <p>${scene.description.substring(0, 80)}...</p>
                                <div class="scene-tags">
                                    <span class="tag">${scene.items.length} 物品</span>
                                    <span class="tag">${scene.characters.length} 人物</span>
                                </div>
                            </div>
                        </div>
                    `;
                }
            });
        }
        html += '</div>';
        
        // 添加当前场景信息
        if (currentScene) {
            html += `
                <div class="current-scene-info">
                    <h4>当前位置：${currentScene.name}</h4>
                    <p>${currentScene.description}</p>
                </div>
            `;
        }
        
        return html || '<p class="no-destinations">当前没有可前往的场景</p>';
    }

    createItemsList() {
        const scene = this.gameState.scenes[this.currentScene];
        if (!scene || !scene.items) return '<p>当前场景没有物品</p>';

        let html = '<div class="items-list">';
        scene.items.forEach(item => {
            if (!item.found) {
                html += `
                    <div class="item-card" data-item="${item.id}">
                        <div class="item-icon">${item.icon}</div>
                        <h4>${item.name}</h4>
                        <p>${item.description}</p>
                    </div>
                `;
            }
        });
        html += '</div>';
        return html || '<p>当前场景没有可收集的物品</p>';
    }

    createJournalContent() {
        const scene = this.gameState.scenes[this.currentScene];
        return `
            <div class="journal-content">
                <h2>冒险日志</h2>
                <div class="journal-section">
                    <h3>当前位置</h3>
                    <p>${scene ? scene.name : '未知'}</p>
                </div>
                <div class="journal-section">
                    <h3>收集物品</h3>
                    <p>${this.playerState.inventory.length} 件物品</p>
                    <ul>
                        ${this.playerState.inventory.map(item => `
                            <li>${item.icon} ${item.name}</li>
                        `).join('')}
                    </ul>
                </div>
                <div class="journal-section">
                    <h3>对话记录</h3>
                    <p>共 ${this.dialogueHistory.length} 条对话</p>
                </div>
            </div>
        `;
    }

    updatePlayerInventory() {
        const inventoryGrid = document.querySelector('.inventory-grid');
        if (!inventoryGrid) return;

        inventoryGrid.innerHTML = '';
        this.playerState.inventory.forEach(item => {
            const itemEl = document.createElement('div');
            itemEl.className = 'inventory-item';
            itemEl.setAttribute('data-item', item.id);
            itemEl.innerHTML = `
                <div class="item-icon-small">${item.icon}</div>
                <div class="item-tooltip">${item.name}</div>
            `;
            inventoryGrid.appendChild(itemEl);
        });
    }

    async startDialogue(characterId) {
        if (!this.aiInitialized) {
            this.addDialogueMessage('系统', 'AI功能尚未激活，请先激活AI对话功能。', 'system');
            return;
        }

        try {
            const scene = this.gameState.scenes[this.currentScene];
            const character = scene.characters.find(c => c.id === characterId);
            
            if (!character) {
                this.addDialogueMessage('系统', '找不到该角色', 'system');
                return;
            }

            // 清空之前的对话历史，确保角色切换时不会混淆
            this.dialogueHistory = [];
            
            this.showLoading();
            
            // 将前端角色ID映射到后端角色名称 - 每个角色独立映射
            const characterNameMap = {
                'old-bartender': 'Alicia',
                'mysterious-stranger': 'Old Tom',
                'mystery-girl': 'Mystery Girl',
                'forest-witch': 'Forest Witch',
                'lost-traveler': 'Lost Traveler',
                'castle-ghost': 'Castle Ghost',
                'old-guard': 'Old Guard',
                'mystery-merchant': 'Mystery Merchant',
                'fortune-teller': 'Fortune Teller',
                'old-sailor': 'Old Sailor',
                'mermaid-statue': 'Mermaid Statue',
                'cave-hermit': 'Cave Hermit',
                'shadow-figure': 'Shadow Figure',
                'ruin-keeper': 'Ruin Keeper',
                'archaeologist': 'Archaeologist'
            };
            
            const backendCharacterName = characterNameMap[characterId] || character.name;

            const response = await fetch(`${this.apiEndpoint}/start_dialogue`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    character_name: backendCharacterName
                })
            });

            const data = await response.json();
            
            if (data.success) {
                // 显示系统提示，明确告知正在与谁对话
                this.addDialogueMessage('系统', `开始与 ${data.character.name} 对话`, 'system');
                // 显示NPC的初始对话
                this.addDialogueMessage(data.character.name, data.message, 'character');
            } else {
                this.addDialogueMessage('系统', data.message || '无法开始对话', 'system');
            }
        } catch (error) {
            console.error('开始对话失败:', error);
            this.addDialogueMessage('系统', '无法开始对话，请稍后重试。', 'system');
        }
    }

    performAction(action) {
        switch(action) {
            case 'explore':
                this.exploreArea();
                break;
            case 'rest':
                this.restPlayer();
                break;
            case 'save':
                this.saveGame();
                break;
            case 'load':
                this.loadGame();
                break;
        }
    }

    exploreArea() {
        const messages = [
            '你仔细探索了周围的环境...',
            '发现了一些有趣的线索。',
            '空气中弥漫着神秘的气息。',
            '你感觉到有什么东西在注视着你。'
        ];
        
        const randomMessage = messages[Math.floor(Math.random() * messages.length)];
        this.addDialogueMessage('系统', randomMessage, 'system');
    }

    restPlayer() {
        const healAmount = Math.min(20, this.playerState.maxHealth - this.playerState.health);
        this.playerState.health += healAmount;
        
        this.updatePlayerStatus();
        this.addDialogueMessage('系统', `你休息了一会儿，恢复了 ${healAmount} 点生命值。`, 'system');
    }

    updatePlayerStatus() {
        const healthFill = document.querySelector('.health-fill');
        if (healthFill) {
            const percentage = (this.playerState.health / this.playerState.maxHealth) * 100;
            healthFill.style.width = `${percentage}%`;
        }

        const locationEl = document.querySelector('.player-location');
        if (locationEl) {
            locationEl.textContent = this.playerState.location;
        }
    }

    applyGameUpdate(gameUpdate) {
        if (!gameUpdate) return;
        
        // 更新生命值
        if (gameUpdate.healthChange !== undefined && gameUpdate.healthChange !== 0) {
            this.playerState.health += gameUpdate.healthChange;
            this.playerState.health = Math.max(0, Math.min(this.playerState.maxHealth, this.playerState.health));
            this.showNotification(`生命值 ${gameUpdate.healthChange > 0 ? '+' : ''}${gameUpdate.healthChange}`);
        }
        
        // 更新物品
        if (gameUpdate.newItem) {
            this.playerState.inventory.push(gameUpdate.newItem);
            this.showNotification(`获得物品: ${gameUpdate.newItem}`);
        }
        
        // 更新场景
        if (gameUpdate.sceneChange) {
            this.changeScene(gameUpdate.sceneChange);
        }
        
        // 更新UI
        this.updatePlayerStatus();
        this.updatePlayerInventory();
    }

    updateBackground() {
        const scene = this.gameState.scenes[this.currentScene];
        const sceneBg = document.querySelector('.scene-background');
        if (sceneBg && scene.background) {
            sceneBg.style.backgroundImage = `url(${scene.background})`;
        }
    }

    showLoading() {
        const loading = document.getElementById('loading-screen');
        if (loading) loading.classList.remove('hidden');
    }

    hideLoading() {
        const loading = document.getElementById('loading-screen');
        if (loading) loading.classList.add('hidden');
    }

    showNotification(message) {
        const notification = document.createElement('div');
        notification.className = 'notification show';
        notification.innerHTML = `
            <div class="notification-content">
                <i class="fas fa-bell"></i>
                <span>${message}</span>
            </div>
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.classList.remove('show');
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }, 3000);
    }

    openModal(modalId) {
        const modal = document.getElementById(modalId);
        if (modal) {
            modal.classList.add('visible');
            document.body.style.overflow = 'hidden';
        }
    }

    closeModal(modalId) {
        const modal = document.getElementById(modalId);
        if (modal) {
            modal.classList.remove('visible');
            document.body.style.overflow = '';
        }
    }

    saveGame() {
        const saveData = {
            playerState: this.playerState,
            currentScene: this.currentScene,
            dialogueHistory: this.dialogueHistory,
            timestamp: Date.now()
        };
        
        localStorage.setItem('aiGameSave', JSON.stringify(saveData));
        this.showNotification('游戏已保存！');
    }

    loadGame() {
        const saveData = localStorage.getItem('aiGameSave');
        if (saveData) {
            const data = JSON.parse(saveData);
            this.playerState = data.playerState;
            this.currentScene = data.currentScene;
            this.dialogueHistory = data.dialogueHistory;
            
            this.updateUI();
            this.showNotification('游戏已加载！');
        } else {
            this.showNotification('没有找到存档！');
        }
    }

    loadGameState() {
        // 从localStorage加载或初始化
        const saved = localStorage.getItem('aiGameSave');
        if (saved) {
            this.loadGame();
        } else {
            this.updateUI();
        }
    }

    updateUI() {
        this.updateSceneDisplay();
        this.updateBackground();
        this.updatePlayerStatus();
        this.updatePlayerInventory();
    }

    startGameLoop() {
        // 游戏主循环
        setInterval(() => {
            // 可以在这里添加定时事件
        }, 5000);
    }

    // AI初始化方法
    async initAI() {
        // 先检查环境变量
        const autoResult = await this.autoInitAI();
        if (autoResult) return;

        // 如果环境变量未配置，再提示用户输入
        const apiKey = prompt('请输入您的硅基流动API密钥：');
        if (!apiKey) return;

        const initBtn = document.getElementById('init-ai-btn');
        const originalText = initBtn ? initBtn.textContent : '';
        
        if (initBtn) {
            initBtn.textContent = '初始化中...';
            initBtn.disabled = true;
        }

        try {
            const response = await fetch(`${this.apiEndpoint}/init_ai`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ api_key: apiKey })
            });

            const data = await response.json();

            if (data.success) {
                this.aiInitialized = true;
                this.showNotification('AI功能已激活！现在可以与NPC进行智能对话。', 'success');
                
                // 更新按钮状态
                if (initBtn) {
                    initBtn.textContent = 'AI已激活';
                    initBtn.classList.add('btn-success');
                    initBtn.classList.remove('btn-primary');
                }
                
                // 隐藏API输入区域
                const apiSection = document.querySelector('.api-setup');
                if (apiSection) {
                    apiSection.style.display = 'none';
                }
                
            } else {
                this.showNotification(`初始化失败: ${data.error}`, 'error');
                if (initBtn) {
                    initBtn.textContent = originalText;
                    initBtn.disabled = false;
                }
            }
        } catch (error) {
            console.error('AI初始化失败:', error);
            this.showNotification('连接失败，请检查网络或API密钥', 'error');
            if (initBtn) {
                initBtn.textContent = originalText;
                initBtn.disabled = false;
            }
        }
    }

    // 自动初始化AI方法
    async autoInitAI() {
        const initBtn = document.getElementById('init-ai-btn');
        
        // 如果AI已经初始化，直接返回成功
        if (this.aiInitialized) {
            return true;
        }

        // 显示加载状态
        if (initBtn) {
            initBtn.textContent = '正在检查AI配置...';
            initBtn.disabled = true;
        }

        try {
            const response = await fetch(`${this.apiEndpoint}/auto_init_ai`);
            const data = await response.json();

            if (data.success) {
                this.aiInitialized = true;
                this.showNotification('AI功能已自动激活！', 'success');
                
                // 更新按钮状态
                if (initBtn) {
                    initBtn.textContent = 'AI已激活';
                    initBtn.classList.add('btn-success');
                    initBtn.classList.remove('btn-primary');
                }
                
                // 隐藏API输入区域
                const apiSection = document.querySelector('.api-setup');
                if (apiSection) {
                    apiSection.style.display = 'none';
                }
                
                return true;
                
            } else {
                console.log('自动初始化失败:', data.error);
                // 不显示错误通知，保持手动激活按钮可用
                if (initBtn) {
                    initBtn.textContent = '激活AI对话功能';
                    initBtn.disabled = false;
                }
                return false;
            }
        } catch (error) {
            console.error('自动初始化请求失败:', error);
            // 网络错误，保持手动激活按钮可用
            if (initBtn) {
                initBtn.textContent = '激活AI对话功能';
                initBtn.disabled = false;
            }
            return false;
        }
    }

    // 显示通知
    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.textContent = message;
        
        // 添加样式
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 20px;
            border-radius: 5px;
            color: white;
            font-weight: bold;
            z-index: 10000;
            max-width: 300px;
            word-wrap: break-word;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
        `;
        
        if (type === 'success') {
            notification.style.backgroundColor = '#28a745';
        } else if (type === 'error') {
            notification.style.backgroundColor = '#dc3545';
        } else {
            notification.style.backgroundColor = '#007bff';
        }
        
        document.body.appendChild(notification);
        
        // 3秒后自动移除
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 3000);
    }
}

// 初始化游戏
    document.addEventListener('DOMContentLoaded', () => {
        window.game = new AIGame();
        
        // 页面加载后自动尝试从环境变量初始化AI
        game.autoInitAI();
        
        // 添加全局函数供HTML调用
        window.sendMessage = () => game.sendMessage();
        window.changeScene = (sceneId) => game.changeScene(sceneId);
        window.saveGame = () => game.saveGame();
        window.loadGame = () => game.loadGame();
    });

// 键盘快捷键
document.addEventListener('keydown', (e) => {
    if (!window.game) return;
    
    switch(e.key) {
        case 'Escape':
            document.querySelectorAll('.modal.visible').forEach(modal => {
                game.closeModal(modal.id);
            });
            break;
        case 'Enter':
            if (e.target.classList.contains('message-input')) {
                e.preventDefault();
                game.sendMessage();
            }
            break;
    }
});