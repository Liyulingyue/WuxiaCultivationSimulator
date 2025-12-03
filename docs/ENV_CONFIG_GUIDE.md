# 使用 .env 文件配置 AI 图片生成

## 快速开始

### 1. 配置 .env 文件

在项目根目录创建或编辑 `.env` 文件：

```bash
# 复制示例文件
cp .env.example .env

# 编辑 .env 文件，填入你的 API Key
```

`.env` 文件内容：

```env
# AI Studio API 配置
AI_STUDIO_API_KEY=your_actual_api_key_here
AI_STUDIO_API_URL=https://aistudio.baidu.com/llm/lmapi/v3
AI_STUDIO_MODEL=Stable-Diffusion-XL
```

### 2. 简化的使用方式

配置好 `.env` 后，使用命令变得非常简单：

```bash
# 只需要提示词和输出文件名！
wuxia-creator generate_image --prompt "一只白猫, 红帽子" --output cat.png
```

无需每次都指定 `--key`、`--url`、`--model` 参数！

## 配置参数说明

### .env 文件参数

| 参数 | 必需 | 说明 |
|------|------|------|
| `AI_STUDIO_API_KEY` | ✅ | AI Studio API密钥 |
| `AI_STUDIO_API_URL` | ❌ | API服务地址（默认：百度AI Studio） |
| `AI_STUDIO_MODEL` | ❌ | 使用的模型（默认：Stable-Diffusion-XL） |

### 参数优先级

当多处配置了相同参数时，按以下优先级：

1. **命令行参数** - 最高优先级
2. **系统环境变量** - 中等优先级  
3. **.env 文件** - 较低优先级
4. **默认值** - 最低优先级

示例：

```bash
# 使用 .env 中的配置
wuxia-creator generate_image --prompt "白猫"

# 临时覆盖模型（其他参数仍从 .env 读取）
wuxia-creator generate_image --prompt "白猫" --model "另一个模型"
```

## 使用示例

### 示例1: 基本使用（推荐）

```bash
# 配置好 .env 后，命令非常简洁
wuxia-creator generate_image \
  --prompt "年轻男性武者，白色武服，全身立绘" \
  --output player.png
```

### 示例2: 指定自定义 .env 文件

```bash
# 使用不同的配置文件
wuxia-creator generate_image \
  --prompt "一只黑猫" \
  --env /path/to/custom.env \
  --output cat.png
```

### 示例3: 批量生成

创建批处理脚本 `generate_assets.ps1`:

```powershell
# 无需在脚本中硬编码 API Key！
# 所有配置从 .env 读取

Write-Host "生成游戏资源..."

# 角色立绘
wuxia-creator generate_image `
  --prompt "年轻男性武者，白色武服，全身立绘，高清" `
  --output "assets/characters/player.png"

wuxia-creator generate_image `
  --prompt "中年男性，仙风道骨，全身立绘，高清" `
  --output "assets/characters/master.png"

# 背景图片
wuxia-creator generate_image `
  --prompt "古代山门，云雾缭绕，横版游戏背景" `
  --output "assets/backgrounds/main_menu.png"

Write-Host "完成！"
```

运行脚本：
```bash
.\generate_assets.ps1
```

### 示例4: 临时覆盖配置

```bash
# 使用不同的 API 地址（临时覆盖 .env 配置）
wuxia-creator generate_image \
  --prompt "白猫" \
  --url "https://custom-api.example.com" \
  --output cat.png
```

## 自动加载机制

### 默认行为

运行 `generate_image` 时，系统会自动：

1. 检查是否指定了 `--env` 参数
2. 如果没有，尝试加载当前目录的 `.env` 文件
3. 将 `.env` 中的配置加载到环境变量（不覆盖已存在的）

### 加载提示

成功加载时会显示：
```
[OK] 已加载默认配置: /path/to/.env
```

或（指定配置文件时）：
```
[OK] 已加载配置文件: /path/to/custom.env
```

## 安全注意事项

### .gitignore 配置

`.env` 文件已包含在 `.gitignore` 中，不会被提交到 Git 仓库。

### 分享配置

- ✅ **分享**: `.env.example` - 示例配置文件（不含真实密钥）
- ❌ **不要分享**: `.env` - 包含真实密钥的文件

### 团队协作

1. 提交 `.env.example` 到仓库
2. 团队成员复制并重命名：
   ```bash
   cp .env.example .env
   ```
3. 各自填入自己的 API Key

## 完整示例

### 项目结构

```
WuxiaCultivationCreator/
├── .env                    # 你的配置（不提交到 Git）
├── .env.example           # 示例配置（提交到 Git）
├── generate_assets.ps1    # 批处理脚本
└── demos/
    └── specs/
        └── GuYuexuan/
            └── assets/
                ├── characters/
                └── backgrounds/
```

### .env 内容

```env
AI_STUDIO_API_KEY=bce-v3-xxxxxxxxxxxxxx
AI_STUDIO_API_URL=https://aistudio.baidu.com/llm/lmapi/v3
AI_STUDIO_MODEL=Stable-Diffusion-XL
```

### 使用命令

```bash
# 简洁的命令 - 所有配置来自 .env
wuxia-creator generate_image \
  --prompt "年轻武者，白色武服，全身立绘" \
  --output demos/specs/GuYuexuan/assets/characters/player.png

wuxia-creator generate_image \
  --prompt "古代山门，云雾缭绕，横版背景" \
  --output demos/specs/GuYuexuan/assets/backgrounds/main_menu.png
```

## 常见问题

### Q: .env 文件不生效？

**A**: 检查以下几点：
1. `.env` 文件在当前工作目录
2. 文件格式正确（`KEY=VALUE`，每行一个）
3. 没有被系统环境变量覆盖

### Q: 如何查看当前使用的配置？

**A**: 运行命令时会显示：
```
[OK] 已加载默认配置: /path/to/.env
正在生成图片...
  提示词: ...
  模型: Stable-Diffusion-XL
  API: https://aistudio.baidu.com/llm/lmapi/v3
```

### Q: 可以不使用 .env 吗？

**A**: 可以！仍然支持命令行参数：
```bash
wuxia-creator generate_image \
  --prompt "白猫" \
  --key YOUR_KEY \
  --model Stable-Diffusion-XL \
  --url https://aistudio.baidu.com/llm/lmapi/v3
```

### Q: 如何为不同项目使用不同配置？

**A**: 使用 `--env` 参数指定配置文件：
```bash
wuxia-creator generate_image \
  --prompt "白猫" \
  --env ./project-a/.env
```

## 优势对比

### 使用 .env 之前

```bash
wuxia-creator generate_image \
  --prompt "一只白猫" \
  --output cat.png \
  --key "bce-v3-xxxxxxxxxxxxxx" \
  --model "Stable-Diffusion-XL" \
  --url "https://aistudio.baidu.com/llm/lmapi/v3"
```

### 使用 .env 之后

```bash
wuxia-creator generate_image \
  --prompt "一只白猫" \
  --output cat.png
```

**简洁了 70%！**

## 下一步

1. 配置 `.env` 文件
2. 测试生成图片
3. 创建批处理脚本自动化生成

配置一次，永久简化！🎉
