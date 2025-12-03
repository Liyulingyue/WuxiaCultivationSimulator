# AI图片生成功能使用指南

## 功能说明

这是一个独立的CLI功能，用于通过百度AI Studio的API生成图片。此功能与游戏运行功能完全独立，可以让大模型控制生成游戏所需的图片资源。

## 安装依赖

```bash
pip install openai
```

## 使用方法

### 基本用法

```bash
wuxia-creator generate_image --prompt "图片描述" --key YOUR_API_KEY
```

### 完整参数

```bash
wuxia-creator generate_image \
  --prompt "一只白猫, 红帽子" \
  --output cat.png \
  --key YOUR_API_KEY \
  --model Stable-Diffusion-XL \
  --url https://aistudio.baidu.com/llm/lmapi/v3
```

## 参数说明

| 参数 | 必需 | 默认值 | 说明 |
|------|------|--------|------|
| `--prompt` | ✅ | - | 图片描述提示词 |
| `--output` | ❌ | `generated_image.png` | 输出文件名 |
| `--key` | ⚠️ | 环境变量 | AI Studio API Key |
| `--model` | ❌ | `Stable-Diffusion-XL` | 使用的模型 |
| `--url` | ❌ | `https://aistudio.baidu.com/llm/lmapi/v3` | API服务地址 |

⚠️ `--key` 参数可以通过环境变量 `AI_STUDIO_API_KEY` 提供

## 获取API Key

1. 访问 [AI Studio](https://aistudio.baidu.com/account/accessToken)
2. 登录账号
3. 获取访问令牌（Access Token）

## 使用示例

### 示例1: 生成角色立绘

```bash
# 生成武侠角色立绘
wuxia-creator generate_image \
  --prompt "古风男性角色，白色长袍，黑色长发，持剑，英姿飒爽，高清写实" \
  --output player_portrait.png \
  --key YOUR_API_KEY
```

### 示例2: 生成背景图片

```bash
# 生成武侠场景背景
wuxia-creator generate_image \
  --prompt "中国古代山水，竹林，小溪，古典建筑，仙境，高清" \
  --output background_training.png \
  --key YOUR_API_KEY
```

### 示例3: 使用环境变量

```bash
# 设置环境变量
export AI_STUDIO_API_KEY="your_api_key_here"

# 无需指定 --key 参数
wuxia-creator generate_image \
  --prompt "一只黑猫，蓝帽子" \
  --output black_cat.png
```

### 示例4: 批量生成（如果返回多张）

如果API返回多张图片，系统会自动保存所有图片：
- 第一张：`output.png`
- 第二张：`output_1.png`
- 第三张：`output_2.png`
- ...

## 为游戏生成资源

### 1. 生成角色立绘

```bash
# 生成主角立绘
wuxia-creator generate_image \
  --prompt "年轻男性武者，白色武服，黑发束起，英俊，坚毅的眼神，全身立绘" \
  --output demos/specs/GuYuexuan/assets/characters/player.png \
  --key YOUR_API_KEY

# 生成师父立绘
wuxia-creator generate_image \
  --prompt "中年男性，仙风道骨，白色长袍，长髯，慈祥，全身立绘" \
  --output demos/specs/GuYuexuan/assets/characters/master.png \
  --key YOUR_API_KEY
```

### 2. 生成场景背景

```bash
# 主菜单背景
wuxia-creator generate_image \
  --prompt "古代山门，气势恢宏，云雾缭绕，夕阳，横版游戏背景" \
  --output demos/specs/GuYuexuan/assets/backgrounds/main_menu.png \
  --key YOUR_API_KEY

# 对话背景
wuxia-creator generate_image \
  --prompt "竹林小径，清晨阳光，古典庭院，横版游戏背景" \
  --output demos/specs/GuYuexuan/assets/backgrounds/dialogue_bg.png \
  --key YOUR_API_KEY

# 修炼场景背景
wuxia-creator generate_image \
  --prompt "练武场，古典建筑，青石地板，武器架，横版游戏背景" \
  --output demos/specs/GuYuexuan/assets/backgrounds/cultivation_bg.png \
  --key YOUR_API_KEY
```

## 提示词技巧

### 角色立绘提示词模板

```
[角色特征], [服装描述], [姿态动作], [风格要求], 全身立绘, 高清
```

示例：
- "年轻女性，红色武服，持剑姿态，英姿飒爽，全身立绘，高清写实"
- "老者，灰色长袍，手持拂尘，仙风道骨，全身立绘，中国风"

### 背景图片提示词模板

```
[场景类型], [环境细节], [光影效果], [氛围], 横版游戏背景, 高清
```

示例：
- "古代宫殿，金碧辉煌，阳光洒落，庄严肃穆，横版游戏背景，高清"
- "山林秘境，瀑布流水，雾气缭绕，神秘幽静，横版游戏背景，高清"

## 与游戏集成

生成的图片会自动保存到指定位置，游戏的图片展示系统会自动加载这些图片。

### 工作流程

1. **生成图片**
   ```bash
   wuxia-creator generate_image --prompt "..." --output path/to/image.png --key KEY
   ```

2. **配置路径**（已在配置文件中设置）
   ```json
   {
     "custom_data": {
       "portrait": "assets/characters/player.png"
     }
   }
   ```

3. **运行游戏**
   ```bash
   wuxia-creator run demos/specs/GuYuexuan --gui
   ```

图片会自动在游戏中显示！

## 错误处理

### 常见错误

1. **缺少依赖库**
   ```
   错误: 缺少依赖库。请安装: pip install openai
   ```
   解决：安装openai库

2. **缺少API Key**
   ```
   错误: 必须提供 --key 参数或设置 AI_STUDIO_API_KEY 环境变量
   ```
   解决：提供API Key或设置环境变量

3. **API调用失败**
   ```
   错误: 生成图片失败
   ```
   解决：检查网络连接、API Key是否有效、配额是否充足

## 高级用法

### 使用不同的模型

```bash
wuxia-creator generate_image \
  --prompt "..." \
  --model "另一个模型名称" \
  --key YOUR_API_KEY
```

### 使用自定义API地址

```bash
wuxia-creator generate_image \
  --prompt "..." \
  --url "https://custom-api.example.com/v1" \
  --key YOUR_API_KEY
```

## 注意事项

1. **API调用有配额限制**，请合理使用
2. **生成的图片质量**取决于提示词的准确性
3. **图片尺寸**由模型决定，建议生成后手动调整到推荐尺寸
4. **版权问题**：生成的图片请遵守相关服务条款

## 完整示例脚本

创建一个bash脚本快速生成所有游戏资源：

```bash
#!/bin/bash
# generate_all_assets.sh

API_KEY="YOUR_API_KEY"
BASE_PATH="demos/specs/GuYuexuan/assets"

# 生成角色立绘
wuxia-creator generate_image \
  --prompt "年轻男性武者，白色武服，黑发束起，英俊，坚毅的眼神，全身立绘，高清" \
  --output "$BASE_PATH/characters/player.png" \
  --key "$API_KEY"

wuxia-creator generate_image \
  --prompt "中年男性，仙风道骨，白色长袍，长髯，慈祥，全身立绘，高清" \
  --output "$BASE_PATH/characters/master.png" \
  --key "$API_KEY"

# 生成背景图片
wuxia-creator generate_image \
  --prompt "古代山门，气势恢宏，云雾缭绕，夕阳，横版游戏背景，1280x720" \
  --output "$BASE_PATH/backgrounds/main_menu.png" \
  --key "$API_KEY"

wuxia-creator generate_image \
  --prompt "竹林小径，清晨阳光，古典庭院，横版游戏背景，1280x720" \
  --output "$BASE_PATH/backgrounds/dialogue_bg.png" \
  --key "$API_KEY"

wuxia-creator generate_image \
  --prompt "练武场，古典建筑，青石地板，武器架，横版游戏背景，1280x720" \
  --output "$BASE_PATH/backgrounds/cultivation_bg.png" \
  --key "$API_KEY"

echo "所有资源生成完成！"
```

运行脚本：
```bash
chmod +x generate_all_assets.sh
./generate_all_assets.sh
```

## 总结

这个功能提供了便捷的AI图片生成接口，可以快速为游戏创建所需的视觉资源，且完全独立于游戏运行系统。
