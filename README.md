# Wuxia Cultivation Creator

武侠养成游戏制作工具是为养成游戏提供便利的制作工具，旨在帮助开发者轻松创建和管理武侠题材的养成游戏内容。

## 启发

该项目的灵感来源于大模型编程的成功，以及《侠客风云传》。我们希望构造一个能够完全支持 Vibe Coding 构建的游戏制作框架。

从而整个游戏开发过程可以完全通过大模型辅助完成，极大降低开发门槛。

我们的初步愿景：
- 使用大模型生成《侠客风云传》角色大师兄的养成游戏。
- 使用大模型生成《侠客风云传》角色古实的养成游戏。

从游戏脚本、角色设定、剧情对话、任务设计、数值平衡等各个方面，完全由大模型辅助生成和优化。

## 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/Liyulingyue/WuxiaCultivationCreator.git
cd WuxiaCultivationCreator

# 安装（开发模式）
pip install -e .
```

### 🎮 两种运行模式

框架支持**文字模式**和**GUI图形界面模式**，可自由切换！

#### 🖥️ GUI模式（推荐玩家）

```bash
# GUI模式运行
wuxia-creator run demos/specs/daxiong_game --gui

# 或使用Python
python demos/example_gui.py
```

#### 📝 文字模式（推荐开发）

```bash
# 文字模式运行（默认）
wuxia-creator run demos/specs/daxiong_game
```

> 📖 详细GUI使用说明请查看 [GUI_GUIDE.md](GUI_GUIDE.md)

### 方式1: 使用CLI命令行工具

#### 创建新游戏项目

```bash
wuxia-creator init my_wuxia_game
cd my_wuxia_game
```

#### 运行游戏

```bash
# 文字模式运行
wuxia-creator run .

# GUI模式运行
wuxia-creator run . --gui

# 运行示例游戏
### 方式2: 使用Python代码

```python
from wuxia_creator import Game, Character, GUIGameRunner
from wuxia_creator.core.game import GameConfig
from wuxia_creator.models.attributes import Attributes

# 创建游戏配置
config = GameConfig(
    title="我的武侠游戏",
    version="1.0.0",
    description="一个简单的武侠养成游戏"
)

# 创建游戏实例
game = Game(config)

# 创建玩家角色
player = Character(
    id="player",
    name="小侠客",
    description="初入江湖的少年",
    attributes=Attributes(
        constitution=12,
        spirit=10,
        comprehension=15
    )
)
game.set_player(player)

# 运行游戏（GUI模式）
runner = GUIGameRunner(game)
runner.run()

# 或使用文字模式
# from wuxia_creator import GameRunner
# runner = GameRunner(game)
# runner.run()
### 方式3: 运行示例代码

```bash
cd demos
python example_gui.py      # GUI图形界面示例
python example_usage.py 2  # 保存和加载示例
python example_usage.py 3  # 角色系统示例
python example_usage.py 1  # 文字模式完整游戏
```bash
## 核心功能

### ✅ 已实现

- **🎮 双模式运行**: 文字模式 + GUI图形界面，完全兼容可切换
- **👤 角色系统**: 五维属性（体质、灵力、悟性、魅力、福缘）+ 等级/经验系统
- **💬 对话系统**: 支持分支对话、条件判断、效果触发
- **📜 任务系统**: 任务状态管理、目标追踪、奖励系统
- **⚡ 事件系统**: 可扩展的事件管理器，支持多种事件类型
- **🎯 游戏引擎**: 文本/图形双界面，支持修炼、探索等玩法
- **💾 数据持久化**: JSON格式的游戏数据保存/加载
- **⌨️ CLI工具**: 命令行工具支持项目创建、运行、验证
- **🐍 Python API**: 完整的编程接口，支持代码方式创建游戏
- **🖼️ 图片展示**: 支持角色立绘、背景图片等视觉元素
- **🎨 AI图片生成**: 通过AI自动生成游戏资源（需API Key）

### 🎨 AI图片生成功能

使用百度AI Studio API生成游戏所需的图片资源：

#### 配置（推荐使用 .env）

```bash
# 1. 复制配置文件
cp .env.example .env

# 2. 编辑 .env，填入你的 API Key
# AI_STUDIO_API_KEY=your_api_key_here
```

#### 简化使用

```bash
# 生成角色立绘
wuxia-creator generate_image \
  --prompt "年轻男性武者，白色武服，全身立绘" \
  --output player.png

# 生成背景图片
wuxia-creator generate_image \
  --prompt "古代山门，云雾缭绕，横版游戏背景" \
  --output background.png
```

> 📖 详细文档：
> - [AI图片生成使用指南](docs/AI_IMAGE_GENERATION.md)
> - [.env配置指南](docs/ENV_CONFIG_GUIDE.md)
> - [图片展示系统](docs/IMAGE_SYSTEM.md)

### 🚧 计划中

- 战斗系统（回合制/实时）
- 物品/装备系统
- 技能学习和升级系统
- 更丰富的随机事件
- 关系/好感度系统深度整合
- 图形界面支持
- 存档管理
- 数据验证工具

## 项目结构

```
WuxiaCultivationCreator/
├── src/wuxia_creator/          # 核心框架代码
│   ├── core/                   # 核心模块
│   │   ├── game.py            # 游戏主类
│   │   ├── character.py       # 角色类
│   │   └── event.py           # 事件系统
│   ├── models/                 # 数据模型
│   │   ├── attributes.py      # 属性系统
│   │   ├── dialogue.py        # 对话系统
│   │   └── quest.py           # 任务系统
│   ├── engine/                 # 游戏引擎
│   │   └── runner.py          # 游戏运行器
│   └── cli.py                  # 命令行工具
├── demos/                      # 示例和演示
│   ├── specs/                  # 游戏规格示例
│   │   └── daxiong_game/      # 大师兄游戏示例
│   └── example_usage.py        # Python API使用示例
├── tests/                      # 测试文件
├── README.md                   # 项目文档
├── LICENSE                     # 开源协议（AGPL-3.0）
├── requirements.txt            # 依赖列表
├── pyproject.toml             # 项目配置
└── setup.py                    # 安装脚本
```

## 数据格式

### 角色数据 (JSON)

```json
{
  "id": "player",
  "name": "大师兄",
  "description": "逍遥谷的大弟子",
  "attributes": {
    "constitution": 15,
    "spirit": 12,
    "comprehension": 8,
    "charm": 6,
    "fortune": 10,
    "level": 1,
    "exp": 0
  },
  "skills": ["基础内功", "基础剑法"],
  "inventory": ["木剑", "布衣"],
  "relationships": {
    "master": 80
  }
}
```

### 对话数据 (JSON)

```json
{
  "id": "morning_greeting",
  "speaker": "逍遥子",
  "text": "大师兄，今日修炼如何？",
  "choices": [
    {
      "text": "弟子愚钝，还需继续努力。",
      "next_dialogue_id": "master_encourage",
      "effects": {
        "relationship_master": 5
      }
    }
  ]
}
```

## 为AI优化的设计

本框架专为AI辅助开发设计：

1. **清晰的数据结构**: 使用JSON格式，易于AI理解和生成
2. **模块化设计**: 各系统独立，便于增量开发
3. **丰富的示例**: 提供完整的游戏示例供AI参考
4. **文档完善**: 代码注释详细，类型提示清晰
5. **灵活扩展**: 支持自定义数据字段和事件处理器

## 开发指南

### 添加新角色

```python
npc = Character(
    id="merchant",
    name="王老板",
    description="镇上的杂货铺老板",
    attributes=Attributes(charm=20)
)
game.add_character(npc)
```

### 添加新对话

```python
from wuxia_creator.models.dialogue import Dialogue, DialogueChoice

dialogue = Dialogue(
    id="buy_sword",
    speaker="王老板",
    text="这把剑要100两银子，买不买？",
    choices=[
        DialogueChoice(text="买了", effects={"money": -100, "item": "iron_sword"}),
        DialogueChoice(text="太贵了", next_dialogue_id="haggle")
    ]
)
game.add_dialogue(dialogue)
```

### 添加新事件

```python
from wuxia_creator.core.event import Event, EventType

event = Event(
    id="mountain_encounter",
    name="山中奇遇",
    description="在山中遇到了神秘人",
    event_type=EventType.RANDOM,
    conditions={"location": "mountain"},
    effects={"exp": 50}
)
game.add_event(event)
```

## 贡献

欢迎贡献代码、报告问题或提出建议！

## 许可证

本项目使用 GNU AGPL v3 许可证。详见 [LICENSE](LICENSE) 文件。