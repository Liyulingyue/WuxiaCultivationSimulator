"""角色属性系统"""

from dataclasses import dataclass, field
from typing import Dict, Any


@dataclass
class Attributes:
    """角色属性类
    
    武侠养成游戏中的基础属性，包括五维（体质、灵力、悟性、魅力、福缘）
    以及二级属性（生命值、内力值等）
    
    所有属性值必须由配置文件提供，不使用默认值
    """
    
    # 五维基础属性 - 必须在配置中指定
    constitution: int  # 体质 - 影响生命值和防御
    spirit: int        # 灵力 - 影响内力和法术攻击
    comprehension: int # 悟性 - 影响学习速度和技能效果
    charm: int         # 魅力 - 影响NPC好感度
    fortune: int       # 福缘 - 影响随机事件和掉落
    
    # 二级属性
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
    
    def get_attr(self, key: str, default: Any = None) -> Any:
        """
        获取属性值，支持核心属性和自定义属性
        
        Args:
            key: 属性名
            default: 默认值
            
        Returns:
            属性值，如果不存在则返回default
        """
        # 特殊处理计算属性，避免递归
        if key == 'max_hp':
            return self.constitution * 10 + self.level * 5
        elif key == 'max_mp':
            return self.spirit * 8 + self.level * 3
        elif key in ['attack', 'defense', 'attack_power']:
            # 这些是存储在custom_attrs中的值
            return self.custom_attrs.get(key, default)
        
        # 先检查是否是类的直接属性（排除custom_attrs和计算属性）
        if hasattr(self, key) and key not in ['custom_attrs', 'max_hp', 'max_mp', 'attack', 'defense', 'attack_power']:
            return getattr(self, key)
        # 再检查custom_attrs
        return self.custom_attrs.get(key, default)
    
    def set_attr(self, key: str, value: Any):
        """
        设置属性值
        
        Args:
            key: 属性名
            value: 属性值
        """
        # 如果是已定义的字段（非custom_attrs），直接设置
        if hasattr(self, key) and key not in ['custom_attrs', 'max_hp', 'max_mp', 'attack', 'defense', 'attack_power']:
            setattr(self, key, value)
        else:
            # 否则存入custom_attrs
            self.custom_attrs[key] = value
    
    @property
    def max_hp(self) -> int:
        """最大生命值 = 体质 * 10 + 等级 * 5"""
        return self.constitution * 10 + self.level * 5
    
    @property
    def max_mp(self) -> int:
        """最大内力值 = 灵力 * 8 + 等级 * 3"""
        return self.spirit * 8 + self.level * 3
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Attributes":
        """从字典创建"""
        # 移除计算属性
        for key in ["max_hp", "max_mp", "attack", "attack_power", "defense"]:
            data.pop(key, None)
        
        # 分离核心属性和自定义属性
        core_fields = {'constitution', 'spirit', 'comprehension', 'charm', 'fortune', 
                      'level', 'exp', 'hp', 'mp'}
        
        core_data = {}
        custom_data = {}
        
        for key, value in data.items():
            if key in core_fields:
                core_data[key] = value
            elif key != 'custom_attrs':  # 跳过custom_attrs本身
                custom_data[key] = value
        
        # 如果有custom_attrs字段，合并进去
        if 'custom_attrs' in data:
            custom_data.update(data['custom_attrs'])
        
        attrs = cls(**core_data)
        attrs.custom_attrs = custom_data
        return attrs
    
    @property
    def attack_power(self) -> int:
        """攻击力（兼容旧API）"""
        return self.custom_attrs.get('attack', 0)
    
    @property
    def attack(self) -> int:
        """攻击力"""
        return self.custom_attrs.get('attack', 0)
    
    @property
    def defense(self) -> int:
        """防御力"""
        return self.custom_attrs.get('defense', 0)
    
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
    
    def __str__(self) -> str:
        return (
            f"等级: {self.level} | 经验: {self.exp}\n"
            f"体质: {self.constitution} | 灵力: {self.spirit} | 悟性: {self.comprehension}\n"
            f"魅力: {self.charm} | 福缘: {self.fortune}\n"
            f"生命: {self.max_hp} | 内力: {self.max_mp} | 攻击: {self.attack_power} | 防御: {self.defense}"
        )
