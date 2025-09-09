$(document).ready(function() {
    // 页面加载完成后初始化游戏
    initGame();
    
    // 绑定事件监听器
    bindEventListeners();
});

// 初始化游戏
function initGame() {
    console.log('游戏初始化中...');
    
    // 获取初始场景信息
    fetchSceneInfo();
    
    // 显示欢迎消息
    addDialogueMessage('system', '欢迎来到迷雾镇！', '系统');
}

// 绑定事件监听器
function bindEventListeners() {
    // UI控制按钮
    $('#toggle-ui').click(function() {
        toggleFullscreenUI();
    });
    
    $('#toggle-info').click(function() {
        toggleInfoPanel();
    });
    
    $('#toggle-dialogue').click(function() {
        toggleDialogueArea();
    });
    
    // 移动场景按钮
    $('#move-scene').click(function() {
        showMoveSceneModal();
    });
    
    // 调查物品按钮
    $('#examine-items').click(function() {
        showExamineItemsModal();
    });
    
    // 查看物品按钮
    $('#show-inventory').click(function() {
        showInventoryModal();
    });
    
    // 退出游戏按钮
    $('#quit-game').click(function() {
        if (confirm('确定要退出游戏吗？')) {
            window.close();
        }
    });
    
    // 发送对话按钮
    $('#send-dialogue').click(function() {
        sendPlayerDialogue();
    });
    
    // 结束对话按钮
    $('#end-dialogue').click(function() {
        endDialogue();
    });
    
    // 玩家输入框回车发送
    $('#player-input').keypress(function(e) {
        if (e.which === 13) {
            sendPlayerDialogue();
        }
    });
    
    // 模态框关闭按钮
    $('#close-modal').click(function() {
        hideModal();
    });
    
    // 模态框取消按钮
    $('#modal-cancel').click(function() {
        hideModal();
    });
    
    // 模态框确认按钮 - 动态绑定
    $(document).on('click', '#modal-confirm', function() {
        handleModalConfirm();
    });
    
    // 点击角色卡片开始对话
    $(document).on('click', '.character-card', function() {
        const characterName = $(this).data('name');
        startDialogueWithCharacter(characterName);
    });
    
    // 点击物品卡片调查物品
    $(document).on('click', '.item-card', function() {
        const itemName = $(this).data('name');
        examineItem(itemName);
    });
}

// 获取场景信息
function fetchSceneInfo() {
    $.ajax({
        url: '/api/scene',
        type: 'GET',
        dataType: 'json',
        success: function(response) {
            updateSceneInfo(response);
            updateBackgroundImage(response.background_image);
        },
        error: function(xhr, status, error) {
            console.error('获取场景信息失败:', error);
            addDialogueMessage('system', '获取场景信息失败，请稍后再试。', '系统');
        }
    });
}

// 更新场景信息
function updateSceneInfo(sceneData) {
    // 更新场景名称和描述
    $('#scene-name').text(sceneData.name);
    $('#scene-description').text(sceneData.description);
    
    // 更新场景物品
    const itemsList = $('#scene-items .items-list');
    itemsList.empty();
    
    if (sceneData.items && sceneData.items.length > 0) {
        sceneData.items.forEach(item => {
            const itemCard = $('<div>', {
                class: 'item-card',
                'data-name': item
            }).text(item);
            itemsList.append(itemCard);
        });
    } else {
        itemsList.append($('<p>').text('当前场景没有可调查的物品。'));
    }
    
    // 更新场景人物
    const charactersList = $('#scene-characters .characters-list');
    charactersList.empty();
    
    if (sceneData.characters && sceneData.characters.length > 0) {
        sceneData.characters.forEach(character => {
            const characterCard = $('<div>', {
                class: 'character-card',
                'data-name': character
            }).text(character);
            charactersList.append(characterCard);
        });
    } else {
        charactersList.append($('<p>').text('当前场景没有其他人物。'));
    }
}

// 更新背景图片
function updateBackgroundImage(backgroundImage) {
    if (backgroundImage) {
        $('.background-container').css('background-image', `url('/static/images/${backgroundImage}')`);
    } else {
        $('.background-container').css('background-image', `url('/static/images/foggy_tavern_background.png')`);
    }
}

// 添加对话消息
function addDialogueMessage(type, content, speaker) {
    const dialogueHistory = $('#dialogue-history');
    const messageElement = $('<div>', {
        class: `dialogue-message ${type} fade-in`,
        html: `<div class="speaker">${speaker}</div><div class="content">${content}</div>`
    });
    
    dialogueHistory.append(messageElement);
    
    // 滚动到底部
    dialogueHistory.scrollTop(dialogueHistory[0].scrollHeight);
}

// 显示移动场景模态框
function showMoveSceneModal() {
    $.ajax({
        url: '/api/scenes',
        type: 'GET',
        dataType: 'json',
        success: function(response) {
            if (response.scenes && response.scenes.length > 0) {
                let modalContent = '<h3>可移动到的场景：</h3><div class="scenes-list">';
                
                response.scenes.forEach(scene => {
                    modalContent += `<div class="scene-option" data-scene="${scene}">${scene}</div>`;
                });
                
                modalContent += '</div>';
                
                // 存储当前模态框类型
                $('#modal').data('type', 'move-scene');
                
                showModal('移动场景', modalContent);
                
                // 绑定场景选项点击事件
                $('.scene-option').click(function() {
                    $('.scene-option').removeClass('selected');
                    $(this).addClass('selected');
                });
            } else {
                addDialogueMessage('system', '当前场景无法移动到其他地方。', '系统');
            }
        },
        error: function(xhr, status, error) {
            console.error('获取场景列表失败:', error);
            addDialogueMessage('system', '获取场景列表失败，请稍后再试。', '系统');
        }
    });
}

// 显示调查物品模态框
function showExamineItemsModal() {
    $.ajax({
        url: '/api/scene',
        type: 'GET',
        dataType: 'json',
        success: function(response) {
            if (response.items && response.items.length > 0) {
                let modalContent = '<h3>可调查的物品：</h3><div class="items-list">';
                
                response.items.forEach(item => {
                    modalContent += `<div class="item-option" data-item="${item}">${item}</div>`;
                });
                
                modalContent += '</div>';
                
                // 存储当前模态框类型
                $('#modal').data('type', 'examine-item');
                
                showModal('调查物品', modalContent);
                
                // 绑定物品选项点击事件
                $('.item-option').click(function() {
                    $('.item-option').removeClass('selected');
                    $(this).addClass('selected');
                });
            } else {
                addDialogueMessage('system', '当前场景没有可调查的物品。', '系统');
            }
        },
        error: function(xhr, status, error) {
            console.error('获取物品列表失败:', error);
            addDialogueMessage('system', '获取物品列表失败，请稍后再试。', '系统');
        }
    });
}

// 显示物品栏模态框
function showInventoryModal() {
    $.ajax({
        url: '/api/inventory',
        type: 'GET',
        dataType: 'json',
        success: function(response) {
            if (response.items && response.items.length > 0) {
                let modalContent = '<h3>你的物品：</h3><div class="inventory-items">';
                
                response.items.forEach(item => {
                    modalContent += `<div class="inventory-item">${item}</div>`;
                });
                
                modalContent += '</div>';
                
                showModal('物品栏', modalContent);
            } else {
                addDialogueMessage('system', '你的物品栏是空的。', '系统');
            }
        },
        error: function(xhr, status, error) {
            console.error('获取物品栏失败:', error);
            addDialogueMessage('system', '获取物品栏失败，请稍后再试。', '系统');
        }
    });
}

// 显示模态框
function showModal(title, content) {
    $('#modal-title').text(title);
    $('#modal-body').html(content);
    $('#modal').addClass('visible');
}

// 隐藏模态框
function hideModal() {
    $('#modal').removeClass('visible');
    // 清除模态框数据
    $('#modal').data('type', '');
}

// 处理模态框确认按钮点击
function handleModalConfirm() {
    const modalType = $('#modal').data('type');
    
    if (modalType === 'move-scene') {
        const selectedScene = $('.scene-option.selected').data('scene');
        if (selectedScene) {
            moveToScene(selectedScene);
        }
    } else if (modalType === 'examine-item') {
        const selectedItem = $('.item-option.selected').data('item');
        if (selectedItem) {
            examineItem(selectedItem);
        }
    }
    
    hideModal();
}

// 移动到指定场景
function moveToScene(sceneName) {
    $.ajax({
        url: '/api/move_scene',
        type: 'POST',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ scene_name: sceneName }),
        success: function(response) {
            if (response.success) {
                addDialogueMessage('system', `你移动到了${sceneName}。`, '系统');
                fetchSceneInfo();
            } else {
                addDialogueMessage('system', response.message || '移动失败。', '系统');
            }
        },
        error: function(xhr, status, error) {
            console.error('移动场景失败:', error);
            addDialogueMessage('system', '移动场景失败，请稍后再试。', '系统');
        }
    });
}

// 调查物品
function examineItem(itemName) {
    $.ajax({
        url: '/api/examine_item',
        type: 'POST',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ item_name: itemName }),
        success: function(response) {
            if (response.success) {
                addDialogueMessage('system', response.description, '系统');
                // 如果获得了物品，更新物品栏显示
                if (response.obtained) {
                    addDialogueMessage('system', `你获得了${itemName}。`, '系统');
                }
            } else {
                addDialogueMessage('system', response.message || '调查失败。', '系统');
            }
        },
        error: function(xhr, status, error) {
            console.error('调查物品失败:', error);
            addDialogueMessage('system', '调查物品失败，请稍后再试。', '系统');
        }
    });
}

// 与角色开始对话
function startDialogueWithCharacter(characterName) {
    $.ajax({
        url: '/api/start_dialogue',
        type: 'POST',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ character_name: characterName }),
        success: function(response) {
            if (response.success) {
                // 存储当前对话的角色
                $('#dialogue-input').data('character', characterName);
                // 显示对话输入区域
                $('#dialogue-input').removeClass('hidden');
                // 添加角色的开场白
                addDialogueMessage('character', response.message, characterName);
                // 聚焦输入框
                $('#player-input').focus();
            } else {
                addDialogueMessage('system', response.message || '无法与该角色对话。', '系统');
            }
        },
        error: function(xhr, status, error) {
            console.error('开始对话失败:', error);
            addDialogueMessage('system', '开始对话失败，请稍后再试。', '系统');
        }
    });
}

// 发送玩家对话
function sendPlayerDialogue() {
    const playerInput = $('#player-input');
    const message = playerInput.val().trim();
    const characterName = $('#dialogue-input').data('character');
    
    if (message && characterName) {
        // 清空输入框
        playerInput.val('');
        
        // 添加玩家消息
        addDialogueMessage('player', message, '你');
        
        // 发送到服务器
        $.ajax({
            url: '/api/send_dialogue',
            type: 'POST',
            dataType: 'json',
            contentType: 'application/json',
            data: JSON.stringify({ 
                character_name: characterName, 
                message: message 
            }),
            success: function(response) {
                if (response.success) {
                    // 添加角色的回应
                    addDialogueMessage('character', response.message, characterName);
                } else {
                    addDialogueMessage('system', response.message || '对话失败。', '系统');
                }
            },
            error: function(xhr, status, error) {
                console.error('发送对话失败:', error);
                addDialogueMessage('system', '发送对话失败，请稍后再试。', '系统');
            }
        });
    }
}

// 结束对话
function endDialogue() {
    // 隐藏对话输入区域
    $('#dialogue-input').addClass('hidden');
    // 清除对话角色数据
    $('#dialogue-input').data('character', '');
    // 添加系统消息
    addDialogueMessage('system', '对话结束。', '系统');
}

// 错误处理
function handleError(message) {
    console.error(message);
    addDialogueMessage('system', message, '系统');
}

// UI控制功能实现

// 切换全屏UI模式
function toggleFullscreenUI() {
    const gameContainer = $('.game-container');
    const toggleButton = $('#toggle-ui');
    
    if (gameContainer.hasClass('fullscreen')) {
        // 退出全屏模式
        gameContainer.removeClass('fullscreen');
        toggleButton.text('隐藏UI');
        
        // 确保其他面板状态正确
        if (window.wasInfoHidden) {
            gameContainer.addClass('hide-info');
            $('#toggle-info').text('显示信息');
        }
        
        if (window.wasDialogueHidden) {
            gameContainer.addClass('hide-dialogue');
            $('#toggle-dialogue').text('显示对话');
        }
    } else {
        // 进入全屏模式
        gameContainer.addClass('fullscreen');
        toggleButton.text('显示UI');
        
        // 记录当前面板状态
        window.wasInfoHidden = gameContainer.hasClass('hide-info');
        window.wasDialogueHidden = gameContainer.hasClass('hide-dialogue');
        
        // 移除其他面板状态类，以便全屏生效
        gameContainer.removeClass('hide-info hide-dialogue');
    }
}

// 切换信息面板显示/隐藏
function toggleInfoPanel() {
    const gameContainer = $('.game-container');
    const toggleButton = $('#toggle-info');
    
    // 如果在全屏模式下，先退出全屏
    if (gameContainer.hasClass('fullscreen')) {
        toggleFullscreenUI();
    }
    
    if (gameContainer.hasClass('hide-info')) {
        gameContainer.removeClass('hide-info');
        toggleButton.text('隐藏信息');
    } else {
        gameContainer.addClass('hide-info');
        toggleButton.text('显示信息');
    }
}

// 切换对话区域显示/隐藏
function toggleDialogueArea() {
    const gameContainer = $('.game-container');
    const toggleButton = $('#toggle-dialogue');
    
    // 如果在全屏模式下，先退出全屏
    if (gameContainer.hasClass('fullscreen')) {
        toggleFullscreenUI();
    }
    
    if (gameContainer.hasClass('hide-dialogue')) {
        gameContainer.removeClass('hide-dialogue');
        toggleButton.text('隐藏对话');
    } else {
        gameContainer.addClass('hide-dialogue');
        toggleButton.text('显示对话');
    }
}