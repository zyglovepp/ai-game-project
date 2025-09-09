# 游戏图片资源说明

这个文件夹用于存放AI跑团游戏中的图片资源。您可以按照以下说明添加相应的图片文件：

## 背景图片
请为每个游戏场景添加对应的背景图片，命名格式如下：

- 迷雾酒吧背景图片：`foggy_tavern_background.jpg`（或.png格式）
- 废弃教堂背景图片：`abandoned_church_background.jpg`（或.png格式）
- 镇外森林背景图片：`forest_beyond_background.jpg`（或.png格式）

## 角色图片
游戏会根据角色的情绪生成对应的图片。您可以为每个角色的不同情绪添加预设图片，命名格式如下：

- Alicia的不同情绪图片：`alicia_happy.jpg`, `alicia_sad.jpg`, `alicia_angry.jpg`, `alicia_fearful.jpg`, `alicia_surprised.jpg`, `alicia_neutral.jpg`
- Old Tom的不同情绪图片：`old_tom_happy.jpg`, `old_tom_sad.jpg`, ...
- 神秘少女的不同情绪图片：`mystery_girl_happy.jpg`, `mystery_girl_sad.jpg`, ...

## 图片格式要求
- 推荐使用JPG或PNG格式
- 背景图片尺寸推荐：1000x500像素
- 角色图片尺寸推荐：300x400像素

## 注意事项
- 添加图片后，需要修改`gui_game.py`中的相关代码来加载和显示这些图片
- 如果没有提供图片，游戏将使用文字描述代替