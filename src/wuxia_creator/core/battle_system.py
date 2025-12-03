"""战斗事件系统

处理游戏中的战斗逻辑，包括回合制战斗、敌人AI等
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any
from enum import Enum
import random


class BattleAction(Enum):
    """战斗行动"""
    ATTACK = "attack"         # 普通攻击
    SKILL = "skill"           # 使用技能
    DEFEND = "defend"         # 防御
    ITEM = "item"             # 使用物品
    FLEE = "flee"             # 逃跑


@dataclass
class BattleSkill:
    """战斗技能"""
    id: str
    name: str
    damage_multiplier: float = 1.0  # 伤害倍率
    mp_cost: int = 0
    hit_rate: float = 1.0  # 命中率
    description: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "damage_multiplier": self.damage_multiplier,
            "mp_cost": self.mp_cost,
            "hit_rate": self.hit_rate,
            "description": self.description
        }


@dataclass
class BattleUnit:
    """战斗单位（玩家或敌人）"""
    id: str
    name: str
    hp: int
    max_hp: int
    mp: int = 0
    max_mp: int = 0
    attack: int = 10
    defense: int = 5
    speed: int = 10
    skills: List[BattleSkill] = field(default_factory=list)
    is_player: bool = False
    is_defending: bool = False
    
    def take_damage(self, damage: int) -> int:
        """受到伤害"""
        actual_damage = max(0, damage - (self.defense if not self.is_defending else self.defense * 2))
        self.hp = max(0, self.hp - actual_damage)
        self.is_defending = False
        return actual_damage
    
    def heal(self, amount: int):
        """恢复HP"""
        self.hp = min(self.max_hp, self.hp + amount)
    
    def is_alive(self) -> bool:
        """是否存活"""
        return self.hp > 0
    
    def defend(self):
        """防御"""
        self.is_defending = True
    
    def calculate_damage(self, skill: Optional[BattleSkill] = None) -> int:
        """计算伤害"""
        base_damage = self.attack
        if skill:
            base_damage = int(base_damage * skill.damage_multiplier)
        
        # 添加随机波动（90%-110%）
        variation = random.uniform(0.9, 1.1)
        return int(base_damage * variation)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "hp": self.hp,
            "max_hp": self.max_hp,
            "mp": self.mp,
            "max_mp": self.max_mp,
            "attack": self.attack,
            "defense": self.defense,
            "speed": self.speed,
            "skills": [s.to_dict() for s in self.skills],
            "is_player": self.is_player
        }


class BattleResult(Enum):
    """战斗结果"""
    ONGOING = "ongoing"      # 进行中
    VICTORY = "victory"      # 胜利
    DEFEAT = "defeat"        # 失败
    FLED = "fled"            # 逃跑成功


@dataclass
class BattleLog:
    """战斗日志"""
    round_number: int
    actor: str
    action: str
    target: Optional[str] = None
    damage: int = 0
    message: str = ""


class Battle:
    """战斗管理器"""
    
    def __init__(self, player_units: List[BattleUnit], enemy_units: List[BattleUnit]):
        self.player_units = player_units
        self.enemy_units = enemy_units
        self.round_number = 0
        self.battle_log: List[BattleLog] = []
        self.result = BattleResult.ONGOING
        
    def start_round(self) -> List[BattleLog]:
        """开始新回合"""
        self.round_number += 1
        round_logs = []
        
        # 获取所有存活单位并按速度排序
        all_units = []
        for unit in self.player_units:
            if unit.is_alive():
                all_units.append(unit)
        for unit in self.enemy_units:
            if unit.is_alive():
                all_units.append(unit)
        
        all_units.sort(key=lambda u: u.speed, reverse=True)
        
        # 执行所有单位的行动
        for unit in all_units:
            if not unit.is_alive():
                continue
                
            if unit.is_player:
                # 玩家行动由外部控制
                pass
            else:
                # 敌人AI自动行动
                log = self._enemy_ai_action(unit)
                if log:
                    round_logs.append(log)
                    self.battle_log.append(log)
        
        # 检查战斗是否结束
        self._check_battle_end()
        
        return round_logs
    
    def player_attack(self, attacker: BattleUnit, target: BattleUnit, 
                     skill: Optional[BattleSkill] = None) -> BattleLog:
        """玩家执行攻击"""
        damage = attacker.calculate_damage(skill)
        actual_damage = target.take_damage(damage)
        
        skill_name = skill.name if skill else "普通攻击"
        log = BattleLog(
            round_number=self.round_number,
            actor=attacker.name,
            action=f"使用{skill_name}",
            target=target.name,
            damage=actual_damage,
            message=f"{attacker.name}对{target.name}使用{skill_name}，造成{actual_damage}点伤害！"
        )
        
        self.battle_log.append(log)
        self._check_battle_end()
        
        return log
    
    def player_defend(self, unit: BattleUnit) -> BattleLog:
        """玩家防御"""
        unit.defend()
        log = BattleLog(
            round_number=self.round_number,
            actor=unit.name,
            action="防御",
            message=f"{unit.name}摆出防御姿态！"
        )
        self.battle_log.append(log)
        return log
    
    def _enemy_ai_action(self, enemy: BattleUnit) -> Optional[BattleLog]:
        """敌人AI行动"""
        # 简单AI：随机选择存活的玩家单位攻击
        alive_players = [u for u in self.player_units if u.is_alive()]
        if not alive_players:
            return None
        
        target = random.choice(alive_players)
        
        # 有30%概率使用技能（如果有MP且有技能）
        skill = None
        if enemy.skills and enemy.mp > 0 and random.random() < 0.3:
            available_skills = [s for s in enemy.skills if s.mp_cost <= enemy.mp]
            if available_skills:
                skill = random.choice(available_skills)
                enemy.mp -= skill.mp_cost
        
        damage = enemy.calculate_damage(skill)
        actual_damage = target.take_damage(damage)
        
        skill_name = skill.name if skill else "普通攻击"
        return BattleLog(
            round_number=self.round_number,
            actor=enemy.name,
            action=f"使用{skill_name}",
            target=target.name,
            damage=actual_damage,
            message=f"{enemy.name}对{target.name}使用{skill_name}，造成{actual_damage}点伤害！"
        )
    
    def _check_battle_end(self):
        """检查战斗是否结束"""
        player_alive = any(u.is_alive() for u in self.player_units)
        enemy_alive = any(u.is_alive() for u in self.enemy_units)
        
        if not player_alive:
            self.result = BattleResult.DEFEAT
        elif not enemy_alive:
            self.result = BattleResult.VICTORY
    
    def attempt_flee(self) -> bool:
        """尝试逃跑"""
        # 简单逃跑机制：50%成功率
        success = random.random() < 0.5
        if success:
            self.result = BattleResult.FLED
        return success
    
    def is_battle_over(self) -> bool:
        """战斗是否结束"""
        return self.result != BattleResult.ONGOING
    
    def get_result(self) -> BattleResult:
        """获取战斗结果"""
        return self.result
    
    def to_dict(self) -> Dict[str, Any]:
        """序列化战斗状态"""
        return {
            "player_units": [u.to_dict() for u in self.player_units],
            "enemy_units": [u.to_dict() for u in self.enemy_units],
            "round_number": self.round_number,
            "result": self.result.value
        }


def create_enemy_from_config(config: Dict[str, Any]) -> BattleUnit:
    """从配置创建敌人"""
    skills = []
    for skill_name in config.get("skills", []):
        # 简单的技能创建
        skills.append(BattleSkill(
            id=skill_name.lower().replace(" ", "_"),
            name=skill_name,
            damage_multiplier=1.2,
            mp_cost=10
        ))
    
    return BattleUnit(
        id=config.get("id", "enemy"),
        name=config.get("name", "敌人"),
        hp=config.get("hp", 100),
        max_hp=config.get("hp", 100),
        mp=config.get("mp", 50),
        max_mp=config.get("mp", 50),
        attack=config.get("attack", 20),
        defense=config.get("defense", 10),
        speed=config.get("speed", 10),
        skills=skills,
        is_player=False
    )
