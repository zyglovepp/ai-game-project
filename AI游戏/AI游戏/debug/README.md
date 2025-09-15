# 调试文件目录

这个目录包含所有调试脚本，用于开发和调试过程中定位问题。

## 调试文件说明

- **debug_actual_error.py** - 模拟实际错误场景
- **debug_ai_integration.py** - 调试AI集成功能
- **debug_character_mapping.py** - 调试角色映射关系
- **debug_chat.py** - 调试聊天功能
- **debug_final.py** - 最终调试验证
- **debug_frontend_mapping.py** - 调试前端映射
- **debug_scene_switch.py** - 调试场景切换
- **debug_simple.py** - 简单调试测试

## 使用场景

这些调试文件用于：
1. 开发过程中定位bug
2. 验证功能实现
3. 检查数据映射关系
4. 测试API接口
5. 分析错误原因

## 使用方法

```bash
# 运行调试脚本
python debug/debug_scene_switch.py

# 查看调试输出
python debug/debug_character_mapping.py
```

注意：这些文件主要用于开发调试，生产环境中可以忽略。