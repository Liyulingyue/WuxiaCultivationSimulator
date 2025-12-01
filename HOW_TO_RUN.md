# 🎮 运行GuYuexuan游戏

## 🚀 三种启动方式

### 方式1：快速启动（最简单）

**GUI模式（图形界面）：**
```powershell
python run_gui.py
```

**文字模式：**
```powershell
python run_text.py
```

---

### 方式2：使用CLI命令

激活虚拟环境后：

```powershell
# 激活环境
.\.venv\Scripts\Activate.ps1

# GUI模式
wuxia-creator run demos/specs/GuYuexuan --gui

# 文字模式
wuxia-creator run demos/specs/GuYuexuan
```

---

### 方式3：使用Python模块

```powershell
# GUI模式
python -m wuxia_creator.cli run demos/specs/GuYuexuan --gui

# 文字模式
python -m wuxia_creator.cli run demos/specs/GuYuexuan
```

---

## 💡 推荐

**第一次玩** → 使用 `python run_gui.py`（图形界面，体验更好）

**开发调试** → 使用文字模式或CLI命令

---

## 🎮 游戏操作

### GUI模式
- 点击按钮进行操作
- 左侧查看角色状态
- 右侧为游戏画面

### 文字模式  
- 输入数字选择菜单
- 按照提示操作

---

## 📖 更多信息

- **GUI详细说明**: 查看 [GUI_GUIDE.md](GUI_GUIDE.md)
- **完整文档**: 查看 [README.md](README.md)
- **快速入门**: 查看 [QUICKSTART.md](QUICKSTART.md)

---

**祝你游戏愉快！** ⚔️🐉
