"""事件系统"""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Callable, Optional
from enum import Enum


class EventType(Enum):
    """事件类型"""
    RANDOM = "random"           # 随机事件
    DIALOGUE = "dialogue"       # 对话事件
    BATTLE = "battle"           # 战斗事件
    QUEST = "quest"             # 任务事件
    TRAINING = "training"       # 修炼事件
    EXPLORATION = "exploration" # 探索事件
    CUSTOM = "custom"           # 自定义事件


@dataclass
class Event:
    """游戏事件
    
    表示游戏中发生的各种事件
    """
    
    id: str                              # 事件ID
    name: str                            # 事件名称
    description: str                     # 事件描述
    event_type: EventType = EventType.CUSTOM
    
    # 触发条件
    conditions: Dict[str, Any] = field(default_factory=dict)
    
    # 事件效果
    effects: Dict[str, Any] = field(default_factory=dict)
    
    # 关联数据
    dialogue_id: Optional[str] = None    # 关联的对话ID
    quest_id: Optional[str] = None       # 关联的任务ID
    
    # 额外数据
    custom_data: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "event_type": self.event_type.value,
            "conditions": self.conditions,
            "effects": self.effects,
            "dialogue_id": self.dialogue_id,
            "quest_id": self.quest_id,
            "custom_data": self.custom_data,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Event":
        event_type_str = data.pop("event_type", "custom")
        event = cls(**data)
        event.event_type = EventType(event_type_str)
        return event


class EventManager:
    """事件管理器
    
    管理游戏中的所有事件，处理事件触发和执行
    """
    
    def __init__(self):
        self.events: Dict[str, Event] = {}
        self.event_handlers: Dict[str, Callable] = {}
    
    def register_event(self, event: Event):
        """注册事件"""
        self.events[event.id] = event
    
    def register_handler(self, event_type: EventType, handler: Callable):
        """注册事件处理器"""
        self.event_handlers[event_type.value] = handler
    
    def get_event(self, event_id: str) -> Optional[Event]:
        """获取事件"""
        return self.events.get(event_id)
    
    def trigger_event(self, event_id: str, context: Dict[str, Any]) -> Any:
        """触发事件"""
        event = self.get_event(event_id)
        if not event:
            raise ValueError(f"Event not found: {event_id}")
        
        # 检查触发条件
        if not self._check_conditions(event.conditions, context):
            return None
        
        # 执行事件处理器
        handler = self.event_handlers.get(event.event_type.value)
        if handler:
            return handler(event, context)
        
        return event
    
    def _check_conditions(self, conditions: Dict[str, Any], context: Dict[str, Any]) -> bool:
        """检查条件是否满足"""
        # 简单实现：检查所有条件键是否在上下文中且值匹配
        for key, value in conditions.items():
            if key not in context or context[key] != value:
                return False
        return True
    
    def get_available_events(self, context: Dict[str, Any]) -> List[Event]:
        """获取所有可触发的事件"""
        available = []
        for event in self.events.values():
            if self._check_conditions(event.conditions, context):
                available.append(event)
        return available
