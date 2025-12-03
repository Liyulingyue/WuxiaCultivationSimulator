"""角色类"""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
from ..models.attributes import Attributes


@dataclass
class Character:
    """游戏角色
    
    代表游戏中的角色（玩家角色或NPC）
    """
    
    id: str                              # 角色ID
    name: str                            # 角色名称
    description: str = ""                # 角色描述
    attributes: Optional[Attributes] = None  # 角色属性（从配置加载）
    
    # 当前状态
    current_hp: Optional[int] = None     # 当前生命值
    current_mp: Optional[int] = None     # 当前内力值
    
    # 技能、物品等
    skills: List[str] = field(default_factory=list)        # 技能列表
    inventory: List[str] = field(default_factory=list)     # 背包物品
    
    # 关系网络
    relationships: Dict[str, int] = field(default_factory=dict)  # 与其他角色的关系值
    
    # 额外数据
    custom_data: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        """初始化后处理"""
        # 如果没有提供attributes，抛出错误
        if self.attributes is None:
            raise ValueError(f"Character '{self.name}' must have attributes defined in configuration")
        
        if self.current_hp is None:
            self.current_hp = self.attributes.max_hp
        if self.current_mp is None:
            self.current_mp = self.attributes.max_mp
    
    def heal(self, amount: int):
        """恢复生命值"""
        self.current_hp = min(self.current_hp + amount, self.attributes.max_hp)
    
    def restore_mp(self, amount: int):
        """恢复内力值"""
        self.current_mp = min(self.current_mp + amount, self.attributes.max_mp)
    
    def take_damage(self, damage: int) -> int:
        """受到伤害，返回实际伤害值"""
        actual_damage = max(1, damage - self.attributes.defense)
        self.current_hp = max(0, self.current_hp - actual_damage)
        return actual_damage
    
    def gain_exp(self, exp: int):
        """获得经验"""
        self.attributes.exp += exp
        # 简单升级逻辑：每100经验升1级
        while self.attributes.exp >= 100 * self.attributes.level:
            self.level_up()
    
    def level_up(self):
        """升级"""
        self.attributes.level += 1
        # 升级时属性提升
        self.attributes.constitution += 2
        self.attributes.spirit += 2
        self.attributes.comprehension += 1
        # 恢复生命和内力
        self.current_hp = self.attributes.max_hp
        self.current_mp = self.attributes.max_mp
    
    def add_skill(self, skill_id: str):
        """学习技能"""
        if skill_id not in self.skills:
            self.skills.append(skill_id)
    
    def add_item(self, item_id: str):
        """获得物品"""
        self.inventory.append(item_id)
    
    def remove_item(self, item_id: str) -> bool:
        """移除物品"""
        if item_id in self.inventory:
            self.inventory.remove(item_id)
            return True
        return False
    
    def modify_relationship(self, character_id: str, delta: int):
        """修改与其他角色的关系"""
        current = self.relationships.get(character_id, 0)
        self.relationships[character_id] = max(-100, min(100, current + delta))
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "attributes": self.attributes.to_dict(),
            "current_hp": self.current_hp,
            "current_mp": self.current_mp,
            "skills": self.skills,
            "inventory": self.inventory,
            "relationships": self.relationships,
            "custom_data": self.custom_data,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Character":
        """从字典创建"""
        # 先处理attributes，因为它是必需的
        attrs_data = data.pop("attributes", None)
        if attrs_data is None:
            raise ValueError(f"Character configuration must include 'attributes' field")
        
        # 创建Attributes对象
        attributes = Attributes.from_dict(attrs_data)
        
        # 创建Character对象，传入attributes
        character = cls(attributes=attributes, **data)
        return character
    
    def __str__(self) -> str:
        return (
            f"=== {self.name} ===\n"
            f"{self.description}\n"
            f"HP: {self.current_hp}/{self.attributes.max_hp} | "
            f"MP: {self.current_mp}/{self.attributes.max_mp}\n"
            f"{self.attributes}"
        )
