# 测试文件目录

这个目录包含所有测试脚本，用于验证游戏功能是否正常。

## 测试文件说明

- **test_actual_issue.py** - 模拟用户实际遇到的问题场景
- **test_api_format.py** - 测试API接口格式和响应
- **test_chat_direct.py** - 直接测试聊天功能
- **test_cross_scene.py** - 测试跨场景对话功能
- **test_scene_switch.py** - 测试场景切换功能

## 使用方法

```bash
# 运行单个测试
python tests/test_scene_switch.py

# 运行所有测试（需要时）
python -m pytest tests/
```

## 测试目的

这些测试脚本主要用于：
1. 验证游戏核心功能
2. 调试和定位问题
3. 确认修复效果
4. 回归测试

注意：这些文件是开发调试用的，不影响游戏核心功能。