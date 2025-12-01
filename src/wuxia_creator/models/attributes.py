"""角色属性系统"""

from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class Attributes:
    """角色属性类
    
    武侠养成游戏中的基础属性，包括五维（体质、灵力、悟性、魅力、福缘）
    以及二级属性（生命值、内力值等）
    """
    
    # 五维基础属性
    constitution: int = 10  # 体质 - 影响生命值和防御
    spirit: int = 10        # 灵力 - 影响内力和法术攻击
    comprehension: int = 10 # 悟性 - 影响学习速度和技能效果
    charm: int = 10         # 魅力 - 影响NPC好感度
    fortune: int = 10       # 福缘 - 影响随机事件和掉落
    
    # 二级属性（自动计算）
    level: int = 1
    exp: int = 0
    
    # 战斗属性（可变）
    hp: int = -1  # 当前生命值，-1表示未初始化
    mp: int = -1  # 当前内力值，-1表示未初始化
    
    # 额外属性存储
    custom_attrs: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        """初始化后处理，设置初始HP/MP"""
        if self.hp == -1:
            self.hp = self.max_hp
        if self.mp == -1:
            self.mp = self.max_mp
    
    @property
    def max_hp(self) -> int:
        """最大生命值 = 体质 * 10 + 等级 * 5"""
        return self.constitution * 10 + self.level * 5
    
    @property
    def max_mp(self) -> int:
        """最大内力值 = 灵力 * 8 + 等级 * 3"""
        return self.spirit * 8 + self.level * 3
    
    @property
    def attack(self) -> int:
        """攻击力基础值"""
        return (self.spirit + self.constitution) // 2 + self.level
    
    @property
    def defense(self) -> int:
        """防御力"""
        return self.constitution // 2 + self.level // 2
    
    # 保持向后兼容
    @property
    def attack_power(self) -> int:
        """攻击力（兼容旧API）"""
        return self.attack
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "constitution": self.constitution,
            "spirit": self.spirit,
            "comprehension": self.comprehension,
            "charm": self.charm,
            "fortune": self.fortune,
            "level": self.level,
            "exp": self.exp,
            "hp": self.hp,
            "mp": self.mp,
            "max_hp": self.max_hp,
            "max_mp": self.max_mp,
            "attack": self.attack,
            "attack_power": self.attack_power,
            "defense": self.defense,
            "custom_attrs": self.custom_attrs,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Attributes":
        """从字典创建"""
        custom_attrs = data.pop("custom_attrs", {})
        # 移除计算属性
        for key in ["max_hp", "max_mp", "attack", "attack_power", "defense"]:
            data.pop(key, None)
        
        attrs = cls(**data)
        attrs.custom_attrs = custom_attrs
        return attrs
    
    def __str__(self) -> str:
        return (
            f"等级: {self.level} | 经验: {self.exp}\n"
            f"体质: {self.constitution} | 灵力: {self.spirit} | 悟性: {self.comprehension}\n"
            f"魅力: {self.charm} | 福缘: {self.fortune}\n"
            f"生命: {self.max_hp} | 内力: {self.max_mp} | 攻击: {self.attack_power} | 防御: {self.defense}"
        )
