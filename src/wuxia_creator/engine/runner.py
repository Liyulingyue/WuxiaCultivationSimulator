"""游戏运行器"""

from typing import Optional, Callable, Dict, Any
from ..core.game import Game
from ..core.event import EventType
from ..models.dialogue import Dialogue


class GameRunner:
    """游戏运行器
    
    提供文本交互式的游戏运行环境
    """
    
    def __init__(self, game: Game):
        self.game = game
        self.running = False
        self.output_handler: Optional[Callable[[str], None]] = None
        self.input_handler: Optional[Callable[[str], str]] = None
    
    def set_output_handler(self, handler: Callable[[str], None]):
        """设置输出处理器（用于自定义输出）"""
        self.output_handler = handler
    
    def set_input_handler(self, handler: Callable[[str], str]):
        """设置输入处理器（用于自定义输入）"""
        self.input_handler = handler
    
    def output(self, text: str):
        """输出文本"""
        if self.output_handler:
            self.output_handler(text)
        else:
            print(text)
    
    def input_text(self, prompt: str = "") -> str:
        """获取输入"""
        if self.input_handler:
            return self.input_handler(prompt)
        else:
            return input(prompt)
    
    def show_title(self):
        """显示游戏标题"""
        self.output("\n" + "=" * 50)
        self.output(f"  {self.game.config.title}")
        self.output(f"  版本: {self.game.config.version}")
        if self.game.config.author:
            self.output(f"  作者: {self.game.config.author}")
        self.output("=" * 50 + "\n")
        if self.game.config.description:
            self.output(self.game.config.description + "\n")
    
    def show_player_status(self):
        """显示玩家状态"""
        if not self.game.player:
            return
        
        self.output("\n" + "-" * 50)
        self.output(f"【{self.game.player.name}】 第{self.game.current_day}天")
        self.output(f"HP: {self.game.player.current_hp}/{self.game.player.attributes.max_hp} | "
                   f"MP: {self.game.player.current_mp}/{self.game.player.attributes.max_mp}")
        self.output(f"等级: {self.game.player.attributes.level} | "
                   f"经验: {self.game.player.attributes.exp}")
        self.output("-" * 50 + "\n")
    
    def show_dialogue(self, dialogue: Dialogue) -> Optional[str]:
        """显示对话并处理选择
        
        Returns:
            下一个对话ID或None
        """
        self.output(f"\n【{dialogue.speaker}】")
        self.output(dialogue.text)
        
        if not dialogue.has_choices():
            self.input_text("\n[按回车继续]")
            return dialogue.auto_next
        
        # 显示选项
        self.output("\n请选择:")
        for i, choice in enumerate(dialogue.choices, 1):
            self.output(f"{i}. {choice.text}")
        
        # 获取选择
        while True:
            try:
                choice_input = self.input_text("\n你的选择 (输入数字): ").strip()
                choice_idx = int(choice_input) - 1
                
                if 0 <= choice_idx < len(dialogue.choices):
                    selected = dialogue.choices[choice_idx]
                    # TODO: 应用选择的效果
                    return selected.next_dialogue_id
                else:
                    self.output("无效的选择，请重新输入。")
            except ValueError:
                self.output("请输入有效的数字。")
    
    def run_dialogue_sequence(self, start_dialogue_id: str):
        """运行对话序列"""
        current_id = start_dialogue_id
        
        while current_id:
            dialogue = self.game.get_dialogue(current_id)
            if not dialogue:
                self.output(f"错误: 找不到对话 {current_id}")
                break
            
            current_id = self.show_dialogue(dialogue)
    
    def show_main_menu(self) -> str:
        """显示主菜单并获取选择"""
        self.output("\n=== 主菜单 ===")
        self.output("1. 查看状态")
        self.output("2. 查看背包")
        self.output("3. 查看任务")
        self.output("4. 修炼")
        self.output("5. 探索")
        self.output("6. 保存游戏")
        self.output("7. 退出游戏")
        
        return self.input_text("\n请选择: ").strip()
    
    def handle_training(self):
        """处理修炼"""
        self.output("\n你开始修炼...")
        # 简单的修炼系统：获得经验
        exp_gain = 10 + self.game.player.attributes.comprehension
        self.game.player.gain_exp(exp_gain)
        self.output(f"修炼完成！获得 {exp_gain} 点经验。")
        self.game.advance_day()
    
    def handle_exploration(self):
        """处理探索"""
        self.output("\n你开始探索...")
        # TODO: 实现探索逻辑，触发随机事件
        self.output("你在山林中游荡，但没有发现什么特别的东西。")
        self.game.advance_day()
    
    def show_inventory(self):
        """显示背包"""
        self.output("\n=== 背包 ===")
        if not self.game.player.inventory:
            self.output("背包是空的。")
        else:
            for i, item_id in enumerate(self.game.player.inventory, 1):
                self.output(f"{i}. {item_id}")
    
    def show_quests(self):
        """显示任务"""
        self.output("\n=== 任务列表 ===")
        active_quests = [q for q in self.game.quests.values() 
                        if q.status.value == "in_progress"]
        
        if not active_quests:
            self.output("当前没有进行中的任务。")
        else:
            for quest in active_quests:
                self.output(f"\n【{quest.name}】")
                self.output(f"  {quest.description}")
                if quest.objectives:
                    self.output("  目标:")
                    for obj in quest.objectives:
                        self.output(f"    - {obj}")
    
    def run(self):
        """运行游戏主循环"""
        if not self.game.player:
            self.output("错误: 未设置玩家角色！")
            return
        
        self.running = True
        self.show_title()
        
        # 如果有开始事件，触发它
        if self.game.config.start_event_id:
            self.output("游戏开始...\n")
            # TODO: 处理开始事件
        
        # 主循环
        while self.running:
            self.show_player_status()
            
            choice = self.show_main_menu()
            
            if choice == "1":
                # 查看状态
                self.output("\n" + str(self.game.player))
            elif choice == "2":
                # 查看背包
                self.show_inventory()
            elif choice == "3":
                # 查看任务
                self.show_quests()
            elif choice == "4":
                # 修炼
                self.handle_training()
            elif choice == "5":
                # 探索
                self.handle_exploration()
            elif choice == "6":
                # 保存游戏
                filename = f"save_{self.game.config.title}.json"
                self.game.save_to_file(filename)
                self.output(f"\n游戏已保存到 {filename}")
            elif choice == "7":
                # 退出
                self.output("\n感谢游玩！")
                self.running = False
            else:
                self.output("\n无效的选择，请重新选择。")
            
            if self.running and choice in ["4", "5"]:
                self.input_text("\n[按回车继续]")
        
        self.game.is_running = False
    
    def quick_start(self):
        """快速开始（用于测试和演示）"""
        self.run()
