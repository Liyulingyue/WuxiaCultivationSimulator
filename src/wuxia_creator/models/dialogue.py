"""对话系统"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any, Callable


@dataclass
class DialogueChoice:
    """对话选项"""
    text: str                              # 选项文本
    next_dialogue_id: Optional[str] = None # 下一个对话ID
    conditions: Dict[str, Any] = field(default_factory=dict)  # 显示条件
    effects: Dict[str, Any] = field(default_factory=dict)     # 选择后的效果
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "text": self.text,
            "next_dialogue_id": self.next_dialogue_id,
            "conditions": self.conditions,
            "effects": self.effects,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DialogueChoice":
        return cls(**data)


@dataclass
class Dialogue:
    """对话节点"""
    id: str                                      # 对话唯一ID
    speaker: str                                 # 说话者
    text: str                                    # 对话内容
    choices: List[DialogueChoice] = field(default_factory=list)  # 选项列表
    auto_next: Optional[str] = None              # 自动跳转的下一个对话ID（无选项时）
    conditions: Dict[str, Any] = field(default_factory=dict)     # 触发条件
    effects: Dict[str, Any] = field(default_factory=dict)        # 对话触发的效果
    portrait: Optional[str] = None               # 角色立绘路径
    background: Optional[str] = None             # 背景图片路径
    show_portrait: Optional[bool] = None         # 是否显示立绘（None表示自动）
    trigger_battle: Optional[Dict[str, Any]] = None  # 战斗触发配置
    game_over: Optional[bool] = None             # 是否游戏结束
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "speaker": self.speaker,
            "text": self.text,
            "choices": [c.to_dict() for c in self.choices],
            "auto_next": self.auto_next,
            "conditions": self.conditions,
            "effects": self.effects,
            "portrait": self.portrait,
            "background": self.background,
            "show_portrait": self.show_portrait,
            "trigger_battle": self.trigger_battle,
            "game_over": self.game_over,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Dialogue":
        choices_data = data.pop("choices", [])
        dialogue = cls(**data)
        dialogue.choices = [DialogueChoice.from_dict(c) for c in choices_data]
        return dialogue
    
    def has_choices(self) -> bool:
        """是否有选项"""
        return len(self.choices) > 0
