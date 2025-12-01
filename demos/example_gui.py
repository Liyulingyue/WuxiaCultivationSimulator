"""
GUI模式使用示例

展示如何使用图形界面模式运行游戏
"""

import sys
from pathlib import Path

# 添加src到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from wuxia_creator import Game, Character, GUIGameRunner
from wuxia_creator.core.game import GameConfig
from wuxia_creator.models.attributes import Attributes
from wuxia_creator.models.dialogue import Dialogue, DialogueChoice


def create_demo_game():
    """创建演示游戏"""
    
    # 创建游戏
    config = GameConfig(
        title="武侠养成记",
        version="1.0.0",
        description="一个简单的武侠养成游戏 - GUI演示版"
    )
    game = Game(config)
    
    # 创建玩家
    player = Character(
        id="player",
        name="云中鹤",
        description="一个初入江湖的少年剑客",
        attributes=Attributes(
            constitution=12,
            spirit=14,
            comprehension=16,
            charm=10,
            fortune=12
        )
    )
    player.add_skill("基础剑法")
    player.add_skill("轻功入门")
    player.add_item("长剑")
    player.add_item("布衣")
    player.add_item("疗伤药")
    
    game.set_player(player)
    
    # 创建NPC
    master = Character(
        id="master",
        name="剑圣",
        description="隐居山林的剑道宗师",
        attributes=Attributes(
            constitution=40,
            spirit=50,
            level=30
        )
    )
    game.add_character(master)
    
    # 创建对话
    dialogue1 = Dialogue(
        id="meet_master",
        speaker="剑圣",
        text="年轻人，我观你骨骼清奇，是个练剑的好苗子。愿意跟我学剑吗？",
        choices=[
            DialogueChoice(
                text="弟子愿意！请师父收我为徒！",
                next_dialogue_id="accept_1"
            ),
            DialogueChoice(
                text="前辈过誉了，晚辈还需考虑考虑...",
                next_dialogue_id="refuse_1"
            ),
            DialogueChoice(
                text="学剑太辛苦，我还是算了吧。",
                next_dialogue_id="refuse_2"
            )
        ]
    )
    game.add_dialogue(dialogue1)
    
    dialogue2 = Dialogue(
        id="accept_1",
        speaker="剑圣",
        text="好！从今天起你就是我的弟子了。这本《玄铁剑谱》你拿去好好研读。",
        auto_next=None
    )
    game.add_dialogue(dialogue2)
    
    dialogue3 = Dialogue(
        id="refuse_1",
        speaker="剑圣",
        text="也好，修炼一途，不可勉强。若你改变主意，随时可来找我。",
        auto_next=None
    )
    game.add_dialogue(dialogue3)
    
    dialogue4 = Dialogue(
        id="refuse_2",
        speaker="剑圣",
        text="哼！不思进取之辈，走吧！",
        auto_next=None
    )
    game.add_dialogue(dialogue4)
    
    return game


def main():
    """运行GUI游戏"""
    print("=" * 60)
    print(" " * 15 + "武侠养成游戏 - GUI模式")
    print("=" * 60)
    print("\n正在启动图形界面...\n")
    
    # 创建游戏
    game = create_demo_game()
    
    # 使用GUI运行器
    runner = GUIGameRunner(game)
    runner.run()
    
    print("\n游戏已退出。")


if __name__ == "__main__":
    main()
