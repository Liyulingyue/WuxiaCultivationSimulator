"""任务系统"""

from dataclasses import dataclass, field
from typing import Dict, Any, List
from enum import Enum


class QuestStatus(Enum):
    """任务状态"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Quest:
    """任务"""
    id: str                          # 任务ID
    name: str                        # 任务名称
    description: str                 # 任务描述
    objectives: List[str] = field(default_factory=list)  # 任务目标
    rewards: Dict[str, Any] = field(default_factory=dict)  # 任务奖励
    status: QuestStatus = QuestStatus.NOT_STARTED
    progress: Dict[str, Any] = field(default_factory=dict)  # 任务进度
    trigger_conditions: Dict[str, Any] = field(default_factory=dict)  # 触发条件
    completion_conditions: Dict[str, Any] = field(default_factory=dict)  # 完成条件
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "objectives": self.objectives,
            "rewards": self.rewards,
            "status": self.status.value,
            "progress": self.progress,
            "trigger_conditions": self.trigger_conditions,
            "completion_conditions": self.completion_conditions,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Quest":
        status_str = data.pop("status", "not_started")
        quest = cls(**data)
        quest.status = QuestStatus(status_str)
        return quest
    
    def start(self):
        """开始任务"""
        self.status = QuestStatus.IN_PROGRESS
    
    def complete(self):
        """完成任务"""
        self.status = QuestStatus.COMPLETED
    
    def fail(self):
        """任务失败"""
        self.status = QuestStatus.FAILED
    
    def is_completed(self) -> bool:
        return self.status == QuestStatus.COMPLETED
