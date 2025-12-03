"""游戏主类"""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
import json
from pathlib import Path

from .character import Character
from .event import Event, EventManager
from .time_system import TimeSystem, GameTime
from ..models.dialogue import Dialogue
from ..models.quest import Quest, QuestStatus


@dataclass
class GameConfig:
    """游戏配置"""
    title: str = "无名武侠游戏"
    version: str = "1.0.0"
    author: str = ""
    description: str = ""
    start_event_id: Optional[str] = None  # 游戏开始时的事件ID
    opening_dialogue_id: Optional[str] = None  # 开场剧情对话ID
    main_scene: str = "main"  # 主场景ID (cultivation/main/etc)
    spec_dir: Optional[str] = None  # 游戏规格目录
    assets: Dict[str, Any] = field(default_factory=dict)  # 资源配置
    attribute_schema: Optional[Dict[str, Any]] = None  # 属性系统配置


class Game:
    """游戏主类
    
    管理游戏的整体状态、角色、事件、对话等
    """
    
    def __init__(self, config: Optional[GameConfig] = None):
        self.config = config or GameConfig()
        
        # 游戏数据
        self.characters: Dict[str, Character] = {}
        self.dialogues: Dict[str, Dialogue] = {}
        self.quests: Dict[str, Quest] = {}
        
        # 事件管理
        self.event_manager = EventManager()
        
        # 时间系统
        self.time_system = TimeSystem()
        
        # 游戏状态
        self.player: Optional[Character] = None
        self.current_day: int = 1
        self.game_state: Dict[str, Any] = {}
        
        # 养成模式状态
        self.game_year: int = 1
        self.game_month: int = 1
        self.game_day: int = 1
        self.time_period: str = "清晨"
        self.stamina: int = 100
        self.energy: int = 100
        
        # 游戏统计
        self.stats: Dict[str, int] = {
            "cultivation_count": 0,  # 修炼次数
            "reading_count": 0,      # 读书次数
            "battles_won": 0,        # 战斗胜利次数
        }
        
        # 游戏是否运行中
        self.is_running = False
    
    def set_player(self, character: Character):
        """设置玩家角色"""
        self.player = character
        if character.id not in self.characters:
            self.characters[character.id] = character
    
    def add_character(self, character: Character):
        """添加角色"""
        self.characters[character.id] = character
    
    def get_character(self, character_id: str) -> Optional[Character]:
        """获取角色"""
        return self.characters.get(character_id)
    
    def add_dialogue(self, dialogue: Dialogue):
        """添加对话"""
        self.dialogues[dialogue.id] = dialogue
    
    def get_dialogue(self, dialogue_id: str) -> Optional[Dialogue]:
        """获取对话"""
        return self.dialogues.get(dialogue_id)
    
    def add_quest(self, quest: Quest):
        """添加任务"""
        self.quests[quest.id] = quest
    
    def get_quest(self, quest_id: str) -> Optional[Quest]:
        """获取任务"""
        return self.quests.get(quest_id)
    
    def start_quest(self, quest_id: str):
        """开始任务"""
        quest = self.get_quest(quest_id)
        if quest:
            quest.start()
            print(f"[任务开始] {quest.name}")
    
    def complete_quest(self, quest_id: str):
        """完成任务"""
        quest = self.get_quest(quest_id)
        if quest:
            quest.complete()
            # 发放奖励
            if self.player and quest.rewards:
                for key, value in quest.rewards.items():
                    if key in self.player.attributes:
                        self.player.attributes[key] += value
            print(f"[任务完成] {quest.name}")
    
    def check_quest_trigger_conditions(self) -> List[str]:
        """检查哪些任务满足触发条件"""
        triggered_quests = []
        current_time = self.time_system.get_current_time()
        current_day = current_time.get_day_count()
        
        for quest_id, quest in self.quests.items():
            if quest.status != QuestStatus.NOT_STARTED:
                continue
            
            # 检查触发条件（这里需要根据任务配置动态检查）
            # 简化实现：检查一些基本条件
            trigger_conds = getattr(quest, 'trigger_conditions', {})
            if not trigger_conds:
                continue
            
            should_trigger = True
            
            # 检查最小天数
            if 'min_day' in trigger_conds:
                if current_day < trigger_conds['min_day']:
                    should_trigger = False
            
            # 检查修炼次数
            if 'cultivation_count' in trigger_conds:
                if self.stats.get('cultivation_count', 0) < trigger_conds['cultivation_count']:
                    should_trigger = False
            
            # 检查师父关系
            if 'relationship_master' in trigger_conds and self.player:
                master = self.get_character('master')
                if master:
                    master_rel = self.player.relationships.get('master', 0)
                    if master_rel < trigger_conds['relationship_master']:
                        should_trigger = False
            
            if should_trigger:
                triggered_quests.append(quest_id)
        
        return triggered_quests
    
    def add_event(self, event: Event):
        """添加事件"""
        self.event_manager.register_event(event)
    
    def trigger_event(self, event_id: str) -> Any:
        """触发事件"""
        context = {
            "game": self,
            "player": self.player,
            "day": self.current_day,
            "state": self.game_state,
        }
        return self.event_manager.trigger_event(event_id, context)
    
    def advance_day(self):
        """推进一天"""
        self.current_day += 1
    
    def perform_activity(self, activity_name: str) -> Dict[str, Any]:
        """执行活动并推进时间"""
        # 推进时间
        days_passed = self.time_system.advance_time(activity_name)
        
        # 更新统计
        if "修炼" in activity_name or "修练" in activity_name:
            self.stats["cultivation_count"] += 1
        elif "读书" in activity_name:
            self.stats["reading_count"] += 1
        
        # 检查任务触发
        triggered_quests = self.check_quest_trigger_conditions()
        
        result = {
            "activity": activity_name,
            "days_passed": days_passed,
            "current_time": str(self.time_system.get_current_time()),
            "triggered_quests": triggered_quests
        }
        
        return result
    
    def save_to_file(self, filepath: str):
        """保存游戏到文件"""
        data = {
            "config": {
                "title": self.config.title,
                "version": self.config.version,
                "author": self.config.author,
                "description": self.config.description,
                "start_event_id": self.config.start_event_id,
            },
            "characters": {cid: char.to_dict() for cid, char in self.characters.items()},
            "dialogues": {did: dlg.to_dict() for did, dlg in self.dialogues.items()},
            "quests": {qid: q.to_dict() for qid, q in self.quests.items()},
            "events": {eid: e.to_dict() for eid, e in self.event_manager.events.items()},
            "player_id": self.player.id if self.player else None,
            "current_day": self.current_day,
            "game_state": self.game_state,
            "stats": self.stats,
            "time_system": self.time_system.to_dict(),
            # 养成模式状态
            "game_year": self.game_year,
            "game_month": self.game_month,
            "game_day": self.game_day,
            "time_period": self.time_period,
            "stamina": self.stamina,
            "energy": self.energy,
        }
        
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    @classmethod
    def load_from_file(cls, filepath: str) -> "Game":
        """从文件加载游戏"""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # 创建游戏配置
        config_data = data.get("config", {})
        config = GameConfig(**config_data)
        
        # 创建游戏实例
        game = cls(config)
        
        # 加载角色
        for char_data in data.get("characters", {}).values():
            character = Character.from_dict(char_data)
            game.add_character(character)
        
        # 加载对话
        from ..models.dialogue import Dialogue
        for dlg_data in data.get("dialogues", {}).values():
            dialogue = Dialogue.from_dict(dlg_data)
            game.add_dialogue(dialogue)
        
        # 加载任务
        for quest_data in data.get("quests", {}).values():
            quest = Quest.from_dict(quest_data)
            game.add_quest(quest)
        
        # 加载事件
        for event_data in data.get("events", {}).values():
            event = Event.from_dict(event_data)
            game.add_event(event)
        
        # 设置玩家
        player_id = data.get("player_id")
        if player_id:
            game.player = game.get_character(player_id)
        
        # 恢复游戏状态
        game.current_day = data.get("current_day", 1)
        game.game_state = data.get("game_state", {})
        game.stats = data.get("stats", {"cultivation_count": 0, "reading_count": 0, "battles_won": 0})
        
        # 恢复养成模式状态
        game.game_year = data.get("game_year", 1)
        game.game_month = data.get("game_month", 1)
        game.game_day = data.get("game_day", 1)
        game.time_period = data.get("time_period", "清晨")
        game.stamina = data.get("stamina", 100)
        game.energy = data.get("energy", 100)
        
        # 恢复时间系统
        if "time_system" in data:
            game.time_system = TimeSystem.from_dict(data["time_system"])
        
        return game
    
    def __str__(self) -> str:
        return (
            f"=== {self.config.title} ===\n"
            f"版本: {self.config.version}\n"
            f"作者: {self.config.author}\n"
            f"{self.config.description}\n"
            f"第 {self.current_day} 天"
        )
