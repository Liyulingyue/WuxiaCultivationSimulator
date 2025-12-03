"""时间系统

管理游戏中的时间流逝，包括日期、时辰和基于时间的事件触发
"""

from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Any
from enum import Enum


class TimePeriod(Enum):
    """时辰"""
    EARLY_MORNING = "寅时"  # 3-5点
    MORNING = "卯时"        # 5-7点
    FORENOON = "辰时"       # 7-9点
    NOON = "午时"           # 11-13点
    AFTERNOON = "未时"      # 13-15点
    EVENING = "酉时"        # 17-19点
    NIGHT = "戌时"          # 19-21点
    MIDNIGHT = "子时"       # 23-1点


@dataclass
class GameTime:
    """游戏时间"""
    year: int = 1
    month: int = 1
    day: int = 1
    period: TimePeriod = TimePeriod.MORNING
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "year": self.year,
            "month": self.month,
            "day": self.day,
            "period": self.period.value
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GameTime":
        period_value = data.pop("period", "卯时")
        # 找到匹配的枚举值
        period = TimePeriod.MORNING
        for p in TimePeriod:
            if p.value == period_value:
                period = p
                break
        return cls(period=period, **data)
    
    def advance_period(self):
        """推进一个时辰"""
        periods = list(TimePeriod)
        current_index = periods.index(self.period)
        
        if current_index < len(periods) - 1:
            self.period = periods[current_index + 1]
        else:
            # 新的一天
            self.period = periods[0]
            self.advance_day()
    
    def advance_day(self, days: int = 1):
        """推进天数"""
        self.day += days
        
        # 简化的月份处理（每月30天）
        while self.day > 30:
            self.day -= 30
            self.month += 1
            
            if self.month > 12:
                self.month = 1
                self.year += 1
    
    def get_day_count(self) -> int:
        """获取总天数（从游戏开始计算）"""
        return (self.year - 1) * 360 + (self.month - 1) * 30 + self.day
    
    def __str__(self) -> str:
        return f"第{self.year}年{self.month}月{self.day}日 {self.period.value}"


class TimeEventType(Enum):
    """时间事件类型"""
    DAILY = "daily"           # 每日事件
    WEEKLY = "weekly"         # 每周事件
    MONTHLY = "monthly"       # 每月事件
    SPECIFIC_DATE = "specific_date"  # 特定日期
    AFTER_DAYS = "after_days"        # N天后


@dataclass
class TimeEvent:
    """时间触发事件"""
    id: str
    name: str
    event_type: TimeEventType
    callback: Optional[Callable] = None
    trigger_day: Optional[int] = None  # 特定日期的天数
    days_after_start: Optional[int] = None  # 游戏开始后N天
    has_triggered: bool = False
    repeatable: bool = False  # 是否可重复触发
    
    def should_trigger(self, current_day: int) -> bool:
        """检查是否应该触发"""
        if self.has_triggered and not self.repeatable:
            return False
        
        if self.event_type == TimeEventType.SPECIFIC_DATE:
            return current_day == self.trigger_day
        elif self.event_type == TimeEventType.AFTER_DAYS:
            return current_day >= self.days_after_start
        elif self.event_type == TimeEventType.DAILY:
            return True
        
        return False


class TimeSystem:
    """时间管理系统"""
    
    def __init__(self):
        self.current_time = GameTime()
        self.time_events: List[TimeEvent] = []
        self.activity_time_costs: Dict[str, int] = {
            # 活动名称: 消耗的时间（时辰数）
            "修炼武功": 4,  # 半天
            "读书习字": 2,  # 2时辰
            "下棋弈棋": 2,
            "拜访师父": 1,
            "与师弟交流": 1,
            "闲逛休息": 2,
            "外出历练": 8,  # 一整天
        }
    
    def get_current_time(self) -> GameTime:
        """获取当前时间"""
        return self.current_time
    
    def advance_time(self, activity: str) -> int:
        """
        执行活动，推进时间
        
        Args:
            activity: 活动名称
            
        Returns:
            推进的天数
        """
        cost = self.activity_time_costs.get(activity, 1)
        days_passed = 0
        
        for _ in range(cost):
            old_day = self.current_time.day
            self.current_time.advance_period()
            
            # 检查是否过了一天
            if self.current_time.day != old_day or \
               self.current_time.month != (old_day + cost - 1) // 30 + 1:
                days_passed += 1
        
        # 触发时间事件
        self._check_time_events()
        
        return days_passed
    
    def _check_time_events(self):
        """检查并触发时间事件"""
        current_day_count = self.current_time.get_day_count()
        
        for event in self.time_events:
            if event.should_trigger(current_day_count):
                if event.callback:
                    event.callback()
                event.has_triggered = True
    
    def register_time_event(self, event: TimeEvent):
        """注册时间事件"""
        self.time_events.append(event)
    
    def register_specific_date_event(self, name: str, target_day: int, 
                                     callback: Callable, repeatable: bool = False):
        """注册特定日期事件"""
        event = TimeEvent(
            id=f"date_{target_day}_{name}",
            name=name,
            event_type=TimeEventType.SPECIFIC_DATE,
            trigger_day=target_day,
            callback=callback,
            repeatable=repeatable
        )
        self.register_time_event(event)
    
    def register_days_after_event(self, name: str, days_after: int, 
                                   callback: Callable):
        """注册N天后事件"""
        start_day = self.current_time.get_day_count()
        event = TimeEvent(
            id=f"after_{days_after}_{name}",
            name=name,
            event_type=TimeEventType.AFTER_DAYS,
            days_after_start=start_day + days_after,
            callback=callback,
            repeatable=False
        )
        self.register_time_event(event)
    
    def set_activity_time_cost(self, activity: str, time_cost: int):
        """设置活动时间消耗"""
        self.activity_time_costs[activity] = time_cost
    
    def to_dict(self) -> Dict[str, Any]:
        """序列化"""
        return {
            "current_time": self.current_time.to_dict(),
            "activity_time_costs": self.activity_time_costs
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TimeSystem":
        """反序列化"""
        system = cls()
        system.current_time = GameTime.from_dict(data.get("current_time", {}))
        system.activity_time_costs = data.get("activity_time_costs", system.activity_time_costs)
        return system
