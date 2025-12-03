# 图片展示系统使用指南

## 概述

本系统提供了完整的图片资源管理功能，支持在游戏中展示角色立绘、背景图片等视觉元素。如果图片文件不存在，系统会自动生成占位图片，避免程序崩溃。

## 核心组件

### AssetManager 资源管理器

位置: `src/wuxia_creator/gui/asset_manager.py`

主要功能:
- 加载和缓存图片资源
- 自动调整图片尺寸
- 图片不存在时生成占位图
- 支持相对路径和绝对路径

## 配置方式

### 1. 全局资源配置 (config.json)

在游戏配置文件中添加 `assets` 字段:

```json
{
  "title": "游戏名称",
  "version": "1.0.0",
  "assets": {
    "base_path": "assets",
    "backgrounds": {
      "main_menu": "backgrounds/main_menu.png",
      "dialogue": "backgrounds/dialogue_bg.png",
      "cultivation": "backgrounds/cultivation_bg.png"
    }
  }
}
```

### 2. 角色立绘配置

#### 方式A: 在角色配置文件中指定

`characters/player.json`:
```json
{
  "id": "player",
  "name": "谷月轩",
  "portrait": "assets/characters/player.png",
  "attributes": {
    ...
  }
}
```

#### 方式B: 在对话配置中指定

`dialogues/chapters/opening_chapter.json`:
```json
{
  "dialogues": [
    {
      "id": "greeting",
      "speaker": "逍遥子",
      "text": "你好，徒儿。",
      "portrait": "assets/characters/master.png",
      "background": "assets/backgrounds/training_ground.png"
    }
  ]
}
```

## 资源路径规则

### 相对路径
相对于游戏规格目录 (spec_dir)，通常是 `demos/specs/[游戏名]/`

示例:
- `"assets/characters/player.png"` → `demos/specs/GuYuexuan/assets/characters/player.png`

### 绝对路径
直接使用完整的文件系统路径

示例:
- `"F:/Images/character.png"`

## 图片格式建议

### 支持的格式
- PNG (推荐，支持透明)
- JPG/JPEG
- BMP
- GIF (静态)

### 推荐尺寸

| 资源类型 | 推荐尺寸 | 说明 |
|---------|---------|------|
| 角色立绘 | 200x280 | 对话场景中显示 |
| 背景图片 | 1280x720 | 全屏背景 |
| UI图标 | 64x64 | 按钮、物品图标 |

## 占位图片

当指定的图片文件不存在时，系统会自动生成占位图片:

- 灰色背景 (RGB: 100, 100, 120)
- 对角线交叉图案
- "No Image" 文字提示
- 保持指定的尺寸

**注意**: 背景图片不存在时不会生成占位图，会使用默认渐变背景。

## API 使用

### 在场景中加载图片

```python
# 加载角色立绘
portrait = self.game_app.asset_manager.load_image(
    "assets/characters/player.png",
    size=(200, 280),
    create_placeholder=True
)

# 加载背景图片 (不存在时返回None)
background = self.game_app.asset_manager.load_image(
    "assets/backgrounds/scene.png",
    size=(1280, 720),
    create_placeholder=False
)

# 在render方法中显示
if background:
    screen.blit(background, (0, 0))

if portrait:
    screen.blit(portrait, (150, 100))
```

### 使用便捷方法

```python
# 加载角色立绘 (自动处理配置)
portrait = self.game_app.asset_manager.load_character_portrait(
    character_id="master",
    character_config=character_dict,
    size=(200, 280)
)

# 加载背景图片 (自动处理配置)
background = self.game_app.asset_manager.load_background(
    background_id="dialogue",
    background_config=bg_config,
    size=(1280, 720)
)
```

## 性能优化

### 图片缓存

AssetManager 自动缓存已加载的图片，相同路径和尺寸的图片只会加载一次。

缓存键格式: `"{路径}_{尺寸}"`

### 清除缓存

```python
# 清除所有缓存的图片
self.game_app.asset_manager.clear_cache()
```

### 预加载资源

```python
# 预加载一组资源
asset_list = [
    "assets/characters/player.png",
    "assets/characters/master.png",
    "assets/backgrounds/main.png"
]
self.game_app.asset_manager.preload_assets(asset_list)
```

## 文件组织建议

推荐的资源目录结构:

```
demos/specs/[游戏名]/
├── config.json
├── assets/
│   ├── characters/        # 角色立绘
│   │   ├── player.png
│   │   ├── master.png
│   │   └── npc_*.png
│   ├── backgrounds/       # 背景图片
│   │   ├── main_menu.png
│   │   ├── dialogue_bg.png
│   │   ├── cultivation_bg.png
│   │   └── scene_*.png
│   └── ui/               # UI素材
│       ├── button_*.png
│       └── icon_*.png
├── characters/           # 角色数据
└── dialogues/           # 对话数据
```

## 示例: 完整的对话场景配置

```json
{
  "chapter_id": "meeting",
  "dialogues": [
    {
      "id": "master_greet",
      "speaker": "逍遥子",
      "text": "徒儿，今日修炼如何？",
      "portrait": "assets/characters/master.png",
      "background": "assets/backgrounds/training_ground.png",
      "choices": [
        {
          "text": "回禀师父，略有所得。",
          "next_dialogue_id": "master_pleased"
        }
      ]
    },
    {
      "id": "master_pleased",
      "speaker": "逍遥子",
      "text": "很好，继续努力！",
      "portrait": "assets/characters/master.png",
      "auto_next": null
    }
  ]
}
```

## 常见问题

### Q: 图片不显示怎么办？

1. 检查路径是否正确 (相对于spec_dir)
2. 检查文件是否存在
3. 查看控制台是否有错误消息
4. 确认图片格式是否支持

### Q: 图片变形怎么办？

使用 `load_image` 时不指定 `size` 参数，保持原始尺寸:
```python
image = asset_manager.load_image("path/to/image.png")
```

或者手动调整到合适的尺寸。

### Q: 如何优化大量图片的加载速度？

1. 使用 `preload_assets()` 在场景初始化时预加载
2. 适当降低图片分辨率
3. 使用更高效的图片格式 (PNG-8 而非 PNG-24)

## 更新日志

- **v0.4.0**: 初始版本，实现基础图片加载和占位图生成功能
