"""GUI游戏运行器 - 图形界面版本

使用tkinter实现的图形界面游戏运行器，与文字版本完全兼容。
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from typing import Optional, List
from ..core.game import Game
from ..models.dialogue import Dialogue


class GameGUI:
    """游戏图形界面
    
    提供图形化的游戏交互界面，完全兼容Game和GameRunner的API
    """
    
    def __init__(self, game: Game, title: str = "武侠养成游戏"):
        self.game = game
        self.running = False
        
        # 创建主窗口
        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # 设置样式
        self.setup_styles()
        
        # 创建界面
        self.create_widgets()
        
        # 初始化状态
        self.update_all()
    
    def setup_styles(self):
        """设置界面样式"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # 自定义按钮样式
        style.configure('Action.TButton', font=('微软雅黑', 10), padding=10)
        style.configure('Choice.TButton', font=('微软雅黑', 9), padding=5)
    
    def create_widgets(self):
        """创建所有界面组件"""
        # 主容器
        main_container = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # 左侧：状态栏
        left_frame = ttk.Frame(main_container, width=250)
        main_container.add(left_frame, weight=1)
        self.create_status_panel(left_frame)
        
        # 右侧：主游戏区域
        right_frame = ttk.Frame(main_container)
        main_container.add(right_frame, weight=3)
        self.create_game_area(right_frame)
    
    def create_status_panel(self, parent):
        """创建角色状态面板"""
        # 标题
        title_label = ttk.Label(parent, text="角色状态", font=('微软雅黑', 12, 'bold'))
        title_label.pack(pady=10)
        
        # 状态信息框架
        status_frame = ttk.LabelFrame(parent, text="基本信息", padding=10)
        status_frame.pack(fill=tk.BOTH, padx=10, pady=5)
        
        # 角色名称
        self.name_label = ttk.Label(status_frame, text="", font=('微软雅黑', 11, 'bold'))
        self.name_label.pack(anchor=tk.W)
        
        # 等级和经验
        self.level_label = ttk.Label(status_frame, text="")
        self.level_label.pack(anchor=tk.W, pady=2)
        
        # HP/MP进度条
        hp_frame = ttk.Frame(status_frame)
        hp_frame.pack(fill=tk.X, pady=5)
        ttk.Label(hp_frame, text="生命值:", width=8).pack(side=tk.LEFT)
        self.hp_bar = ttk.Progressbar(hp_frame, mode='determinate', length=150)
        self.hp_bar.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.hp_label = ttk.Label(hp_frame, text="")
        self.hp_label.pack(side=tk.LEFT, padx=5)
        
        mp_frame = ttk.Frame(status_frame)
        mp_frame.pack(fill=tk.X, pady=5)
        ttk.Label(mp_frame, text="内力值:", width=8).pack(side=tk.LEFT)
        self.mp_bar = ttk.Progressbar(mp_frame, mode='determinate', length=150)
        self.mp_bar.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.mp_label = ttk.Label(mp_frame, text="")
        self.mp_label.pack(side=tk.LEFT, padx=5)
        
        # 属性面板
        attr_frame = ttk.LabelFrame(parent, text="五维属性", padding=10)
        attr_frame.pack(fill=tk.BOTH, padx=10, pady=5)
        
        self.attr_labels = {}
        attrs = [
            ("体质", "constitution"),
            ("灵力", "spirit"),
            ("悟性", "comprehension"),
            ("魅力", "charm"),
            ("福缘", "fortune")
        ]
        
        for display_name, attr_name in attrs:
            frame = ttk.Frame(attr_frame)
            frame.pack(fill=tk.X, pady=2)
            ttk.Label(frame, text=f"{display_name}:", width=6).pack(side=tk.LEFT)
            label = ttk.Label(frame, text="0")
            label.pack(side=tk.LEFT)
            self.attr_labels[attr_name] = label
        
        # 技能列表
        skill_frame = ttk.LabelFrame(parent, text="已学技能", padding=10)
        skill_frame.pack(fill=tk.BOTH, padx=10, pady=5)
        
        self.skill_listbox = tk.Listbox(skill_frame, height=5)
        self.skill_listbox.pack(fill=tk.BOTH, expand=True)
        
        # 物品列表
        item_frame = ttk.LabelFrame(parent, text="背包物品", padding=10)
        item_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.item_listbox = tk.Listbox(item_frame, height=5)
        self.item_listbox.pack(fill=tk.BOTH, expand=True)
    
    def create_game_area(self, parent):
        """创建主游戏区域"""
        # 顶部：游戏标题和天数
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.title_label = ttk.Label(
            header_frame, 
            text=self.game.config.title,
            font=('微软雅黑', 16, 'bold')
        )
        self.title_label.pack(side=tk.LEFT)
        
        self.day_label = ttk.Label(
            header_frame,
            text=f"第 {self.game.current_day} 天",
            font=('微软雅黑', 12)
        )
        self.day_label.pack(side=tk.RIGHT)
        
        # 中部：游戏文本显示区
        text_frame = ttk.LabelFrame(parent, text="游戏画面", padding=10)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.game_text = scrolledtext.ScrolledText(
            text_frame,
            wrap=tk.WORD,
            font=('微软雅黑', 11),
            height=15,
            state=tk.DISABLED
        )
        self.game_text.pack(fill=tk.BOTH, expand=True)
        
        # 配置文本标签
        self.game_text.tag_config('speaker', foreground='#0066CC', font=('微软雅黑', 11, 'bold'))
        self.game_text.tag_config('system', foreground='#006600', font=('微软雅黑', 10))
        self.game_text.tag_config('important', foreground='#CC0000', font=('微软雅黑', 11, 'bold'))
        
        # 底部：操作按钮区
        action_frame = ttk.LabelFrame(parent, text="行动选择", padding=10)
        action_frame.pack(fill=tk.BOTH, padx=10, pady=5)
        
        # 动作按钮
        button_container = ttk.Frame(action_frame)
        button_container.pack(fill=tk.BOTH, expand=True)
        
        # 第一行按钮
        row1 = ttk.Frame(button_container)
        row1.pack(fill=tk.X, pady=2)
        
        ttk.Button(
            row1, text="📊 查看状态", style='Action.TButton',
            command=self.show_detailed_status
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        ttk.Button(
            row1, text="🎒 查看背包", style='Action.TButton',
            command=self.show_inventory
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        ttk.Button(
            row1, text="📜 查看任务", style='Action.TButton',
            command=self.show_quests
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        # 第二行按钮
        row2 = ttk.Frame(button_container)
        row2.pack(fill=tk.X, pady=2)
        
        ttk.Button(
            row2, text="⚔️ 修炼", style='Action.TButton',
            command=self.handle_training
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        ttk.Button(
            row2, text="🗺️ 探索", style='Action.TButton',
            command=self.handle_exploration
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        ttk.Button(
            row2, text="💬 对话", style='Action.TButton',
            command=self.show_dialogue_test
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        # 第三行按钮
        row3 = ttk.Frame(button_container)
        row3.pack(fill=tk.X, pady=2)
        
        ttk.Button(
            row3, text="💾 保存游戏", style='Action.TButton',
            command=self.save_game
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        ttk.Button(
            row3, text="❌ 退出", style='Action.TButton',
            command=self.quit_game
        ).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
    
    def append_text(self, text: str, tag: Optional[str] = None):
        """添加文本到游戏显示区"""
        self.game_text.config(state=tk.NORMAL)
        if tag:
            self.game_text.insert(tk.END, text, tag)
        else:
            self.game_text.insert(tk.END, text)
        self.game_text.see(tk.END)
        self.game_text.config(state=tk.DISABLED)
    
    def clear_text(self):
        """清空游戏文本"""
        self.game_text.config(state=tk.NORMAL)
        self.game_text.delete(1.0, tk.END)
        self.game_text.config(state=tk.DISABLED)
    
    def update_all(self):
        """更新所有界面元素"""
        if not self.game.player:
            return
        
        player = self.game.player
        attrs = player.attributes
        
        # 更新基本信息
        self.name_label.config(text=f"【{player.name}】")
        self.level_label.config(text=f"等级 {attrs.level}  |  经验 {attrs.exp}")
        
        # 更新HP/MP
        hp_percent = (player.current_hp / attrs.max_hp) * 100 if attrs.max_hp > 0 else 0
        self.hp_bar['value'] = hp_percent
        self.hp_label.config(text=f"{player.current_hp}/{attrs.max_hp}")
        
        mp_percent = (player.current_mp / attrs.max_mp) * 100 if attrs.max_mp > 0 else 0
        self.mp_bar['value'] = mp_percent
        self.mp_label.config(text=f"{player.current_mp}/{attrs.max_mp}")
        
        # 更新五维属性
        for attr_name, label in self.attr_labels.items():
            value = getattr(attrs, attr_name, 0)
            label.config(text=str(value))
        
        # 更新技能列表
        self.skill_listbox.delete(0, tk.END)
        for skill in player.skills:
            self.skill_listbox.insert(tk.END, f"• {skill}")
        
        # 更新物品列表
        self.item_listbox.delete(0, tk.END)
        for item in player.inventory:
            self.item_listbox.insert(tk.END, f"• {item}")
        
        # 更新天数
        self.day_label.config(text=f"第 {self.game.current_day} 天")
    
    def show_detailed_status(self):
        """显示详细状态"""
        self.clear_text()
        self.append_text("=" * 50 + "\n", "system")
        self.append_text("角色详细状态\n", "important")
        self.append_text("=" * 50 + "\n\n", "system")
        self.append_text(str(self.game.player) + "\n")
    
    def show_inventory(self):
        """显示背包"""
        self.clear_text()
        self.append_text("=" * 50 + "\n", "system")
        self.append_text("背包物品\n", "important")
        self.append_text("=" * 50 + "\n\n", "system")
        
        if not self.game.player.inventory:
            self.append_text("背包是空的。\n")
        else:
            for i, item in enumerate(self.game.player.inventory, 1):
                self.append_text(f"{i}. {item}\n")
    
    def show_quests(self):
        """显示任务列表"""
        self.clear_text()
        self.append_text("=" * 50 + "\n", "system")
        self.append_text("任务列表\n", "important")
        self.append_text("=" * 50 + "\n\n", "system")
        
        active_quests = [q for q in self.game.quests.values() 
                        if q.status.value == "in_progress"]
        
        if not active_quests:
            self.append_text("当前没有进行中的任务。\n")
        else:
            for quest in active_quests:
                self.append_text(f"【{quest.name}】\n", "speaker")
                self.append_text(f"  {quest.description}\n")
                if quest.objectives:
                    self.append_text("  目标:\n", "system")
                    for obj in quest.objectives:
                        self.append_text(f"    - {obj}\n")
                self.append_text("\n")
    
    def handle_training(self):
        """处理修炼"""
        self.clear_text()
        self.append_text("你开始修炼...\n\n", "system")
        
        # 修炼逻辑
        exp_gain = 10 + self.game.player.attributes.comprehension
        self.game.player.gain_exp(exp_gain)
        
        self.append_text(f"修炼完成！\n", "important")
        self.append_text(f"获得 {exp_gain} 点经验。\n\n")
        
        self.game.advance_day()
        self.update_all()
    
    def handle_exploration(self):
        """处理探索"""
        self.clear_text()
        self.append_text("你开始探索...\n\n", "system")
        
        # TODO: 实现探索逻辑
        self.append_text("你在山林中游荡，但没有发现什么特别的东西。\n")
        
        self.game.advance_day()
        self.update_all()
    
    def show_dialogue_test(self):
        """显示测试对话（可替换为实际对话系统）"""
        # 检查是否有对话数据
        if not self.game.dialogues:
            messagebox.showinfo("提示", "当前没有可用的对话。")
            return
        
        # 获取第一个对话作为示例
        first_dialogue = next(iter(self.game.dialogues.values()))
        self.show_dialogue(first_dialogue)
    
    def show_dialogue(self, dialogue: Dialogue):
        """显示对话"""
        self.clear_text()
        
        # 显示说话者和内容
        self.append_text(f"【{dialogue.speaker}】\n", "speaker")
        self.append_text(f"{dialogue.text}\n\n")
        
        # 如果有选项，创建选择按钮
        if dialogue.has_choices():
            self.append_text("请选择:\n", "system")
            for i, choice in enumerate(dialogue.choices, 1):
                self.append_text(f"{i}. {choice.text}\n")
            
            # 创建选择按钮（临时实现）
            # TODO: 实现完整的对话选择系统
        else:
            self.append_text("\n[对话结束]\n", "system")
    
    def save_game(self):
        """保存游戏"""
        filename = f"save_{self.game.config.title}.json"
        try:
            self.game.save_to_file(filename)
            messagebox.showinfo("保存成功", f"游戏已保存到 {filename}")
            self.clear_text()
            self.append_text(f"游戏已保存到 {filename}\n", "system")
        except Exception as e:
            messagebox.showerror("保存失败", f"保存游戏时出错: {e}")
    
    def quit_game(self):
        """退出游戏"""
        if messagebox.askyesno("确认退出", "确定要退出游戏吗？"):
            self.running = False
            self.root.quit()
    
    def run(self):
        """运行GUI"""
        self.running = True
        
        # 显示欢迎信息
        self.append_text("=" * 50 + "\n", "system")
        self.append_text(f"{self.game.config.title}\n", "important")
        self.append_text("=" * 50 + "\n", "system")
        if self.game.config.description:
            self.append_text(f"\n{self.game.config.description}\n\n")
        self.append_text("欢迎来到武侠世界！选择你的行动开始游戏。\n", "system")
        
        # 启动主循环
        self.root.mainloop()


class GUIGameRunner:
    """GUI游戏运行器包装类
    
    提供与TextGameRunner相同的接口，便于切换
    """
    
    def __init__(self, game: Game):
        self.game = game
        self.gui = None
    
    def run(self):
        """运行GUI游戏"""
        if not self.game.player:
            # 如果没有GUI环境，使用messagebox会失败，所以这里用print
            print("错误: 未设置玩家角色！")
            return
        
        self.gui = GameGUI(self.game, title=self.game.config.title)
        self.gui.run()
    
    def quick_start(self):
        """快速开始"""
        self.run()
