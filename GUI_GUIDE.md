# 🎮 GUI模式使用指南

## ✨ 新功能：图形界面支持

现在框架同时支持**文字模式**和**GUI图形界面模式**，两种模式完全兼容，可以自由切换！

---

## 🚀 快速开始

### 方式1：使用CLI命令（推荐）

```powershell
# GUI模式运行
wuxia-creator run demos/specs/GuYuexuan --gui

# 或文字模式（默认）
wuxia-creator run demos/specs/GuYuexuan
wuxia-creator run demos/specs/GuYuexuan --text
```

### 方式2：Python代码

```python
from wuxia_creator import Game, GUIGameRunner
from wuxia_creator.core.game import GameConfig

# 创建游戏
game = Game.load_from_file("your_game.json")
# 或 game = Game(GameConfig(...))

# 使用GUI运行
runner = GUIGameRunner(game)
runner.run()
```

### 方式3：运行GUI示例

```powershell
python demos/example_gui.py
```

---

## 🎨 GUI界面功能

### 左侧状态栏
- **角色信息**
  - 角色名称和等级
  - HP/MP进度条（实时显示）
  - 五维属性（体质、灵力、悟性、魅力、福缘）
  
- **已学技能**
  - 技能列表显示
  
- **背包物品**
  - 物品列表显示

### 右侧游戏区
- **游戏标题和天数**
  - 显示在顶部
  
- **游戏画面**
  - 滚动文本显示区
  - 彩色文本支持（说话者、系统消息、重要提示）
  
- **操作按钮**
  - 📊 查看状态 - 显示详细角色属性
  - 🎒 查看背包 - 查看所有物品
  - 📜 查看任务 - 显示当前任务
  - ⚔️ 修炼 - 获得经验值
  - 🗺️ 探索 - 触发随机事件
  - 💬 对话 - 与NPC对话
  - 💾 保存游戏 - 保存当前进度
  - ❌ 退出 - 退出游戏

---

## 💡 两种模式对比

| 特性 | 文字模式 | GUI模式 |
|------|---------|---------|
| **用户体验** | 命令行交互 | 图形界面 |
| **适合场景** | AI调试、服务器 | 玩家游戏 |
| **属性显示** | 文字输出 | 实时面板+进度条 |
| **操作方式** | 输入数字 | 点击按钮 |
| **对话系统** | 文字+选项 | 彩色文本+按钮 |
| **依赖** | 无 | tkinter（Python内置） |
| **性能** | 极低资源占用 | 稍高但仍很轻量 |

---

## 📝 完整示例

### 在GuYuexuan中运行

```powershell
# 激活虚拟环境
.\.venv\Scripts\Activate.ps1

# GUI模式
wuxia-creator run demos/specs/GuYuexuan --gui

# 文字模式
wuxia-creator run demos/specs/GuYuexuan --text
```

### Python代码示例

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / "src"))

from wuxia_creator import Game, Character, GUIGameRunner
from wuxia_creator.core.game import GameConfig
from wuxia_creator.models.attributes import Attributes

# 创建游戏
config = GameConfig(title="测试游戏")
game = Game(config)

# 创建角色
player = Character(
    id="player",
    name="大侠",
    attributes=Attributes(constitution=15, spirit=12)
)
player.add_skill("基础剑法")
player.add_item("长剑")
game.set_player(player)

# GUI模式运行
runner = GUIGameRunner(game)
runner.run()
```

---

## 🔧 技术细节

### GUI实现
- 使用Python内置的`tkinter`库
- 无需安装额外依赖
- 跨平台支持（Windows/macOS/Linux）

### 兼容性
- GUI和文字模式共享相同的`Game`核心
- 可以在文字模式保存，GUI模式加载
- 完全兼容所有现有功能

### 自动降级
如果GUI启动失败，会自动降级到文字模式：
```python
try:
    runner = GUIGameRunner(game)
    runner.run()
except:
    runner = GameRunner(game)  # 降级到文字模式
    runner.run()
```

---

## 🎯 推荐使用场景

**文字模式适合：**
- ✅ AI辅助开发和调试
- ✅ 服务器部署
- ✅ 自动化测试
- ✅ 快速原型验证

**GUI模式适合：**
- ✅ 玩家实际游玩
- ✅ 功能演示
- ✅ 美观的用户体验
- ✅ 直观的状态查看

---

## 📦 安装说明

GUI模式使用tkinter，这是Python的标准库，通常已经内置。

如果提示找不到tkinter：

**Windows:**
```powershell
# 重新安装Python时勾选tkinter选项
# 或使用
python -m pip install tk
```

**Linux:**
```bash
sudo apt-get install python3-tk
```

**macOS:**
```bash
# 通常已内置，如果没有：
brew install python-tk
```

---

## 🚀 立即体验

```powershell
# 1. 激活环境
.\.venv\Scripts\Activate.ps1

# 2. 运行GUI示例
python demos/example_gui.py

# 或运行GuYuexuan（GUI模式）
wuxia-creator run demos/specs/GuYuexuan --gui
```

---

**现在你可以享受图形界面带来的更好体验了！** 🎨✨

两种模式可以随时切换，选择最适合你当前需求的方式！
