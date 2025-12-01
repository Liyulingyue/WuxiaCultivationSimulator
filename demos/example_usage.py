"""
示例：通过Python代码创建和运行游戏
"""

from wuxia_creator import Game, Character, GameRunner
from wuxia_creator.core.game import GameConfig
from wuxia_creator.models.attributes import Attributes
from wuxia_creator.models.dialogue import Dialogue, DialogueChoice


def create_simple_game():
    """创建一个简单的游戏示例"""
    
    # 1. 创建游戏配置
    config = GameConfig(
        title="简单武侠游戏",
        version="1.0.0",
        author="AI助手",
        description="这是一个通过代码创建的简单武侠游戏示例"
    )
    
    # 2. 创建游戏实例
    game = Game(config)
    
    # 3. 创建玩家角色
    player = Character(
        id="player",
        name="小虾米",
        description="一个初入江湖的少年，梦想成为武林高手",
        attributes=Attributes(
            constitution=12,
            spirit=10,
            comprehension=15,
            charm=8,
            fortune=10
        )
    )
    game.set_player(player)
    
    # 4. 创建NPC
    master = Character(
        id="master",
        name="老剑客",
        description="一位隐居的剑术高手",
        attributes=Attributes(
            constitution=30,
            spirit=25,
            comprehension=20,
            charm=15,
            fortune=20,
            level=20
        )
    )
    game.add_character(master)
    
    # 5. 创建对话
    dialogue1 = Dialogue(
        id="meet_master",
        speaker="老剑客",
        text="年轻人，我看你骨骼清奇，是个练武的好苗子。愿意拜我为师吗？",
        choices=[
            DialogueChoice(
                text="弟子愿意！",
                next_dialogue_id="accept_disciple",
                effects={"relationship_master": 20}
            ),
            DialogueChoice(
                text="让我考虑考虑...",
                next_dialogue_id=None,
                effects={"relationship_master": -5}
            )
        ]
    )
    game.add_dialogue(dialogue1)
    
    dialogue2 = Dialogue(
        id="accept_disciple",
        speaker="老剑客",
        text="好！从今天起你就是我的弟子了。这本《基础剑谱》你拿去好好研读。",
        auto_next=None
    )
    game.add_dialogue(dialogue2)
    
    return game


def run_game_example():
    """运行游戏示例"""
    print("=" * 60)
    print("示例1: 创建并运行游戏")
    print("=" * 60)
    
    game = create_simple_game()
    runner = GameRunner(game)
    runner.run()


def save_and_load_example():
    """保存和加载游戏示例"""
    print("\n" + "=" * 60)
    print("示例2: 保存和加载游戏")
    print("=" * 60)
    
    # 创建游戏
    game = create_simple_game()
    
    # 保存游戏
    save_file = "example_save.json"
    game.save_to_file(save_file)
    print(f"✓ 游戏已保存到 {save_file}")
    
    # 加载游戏
    loaded_game = Game.load_from_file(save_file)
    print(f"✓ 游戏已从 {save_file} 加载")
    print(f"  游戏标题: {loaded_game.config.title}")
    print(f"  玩家角色: {loaded_game.player.name}")
    print(f"  角色数量: {len(loaded_game.characters)}")
    print(f"  对话数量: {len(loaded_game.dialogues)}")


def character_example():
    """角色系统示例"""
    print("\n" + "=" * 60)
    print("示例3: 角色系统演示")
    print("=" * 60)
    
    # 创建角色
    hero = Character(
        id="hero",
        name="张三丰",
        description="武当派创始人",
        attributes=Attributes(
            constitution=20,
            spirit=25,
            comprehension=30,
            charm=20,
            fortune=15
        )
    )
    
    print(f"\n初始状态:")
    print(hero)
    
    # 修炼获得经验
    print(f"\n--- 修炼100次，每次获得10点经验 ---")
    for _ in range(100):
        hero.gain_exp(10)
    
    print(f"\n修炼后状态:")
    print(hero)
    
    # 学习技能
    hero.add_skill("太极拳")
    hero.add_skill("太极剑")
    print(f"\n学会的技能: {', '.join(hero.skills)}")
    
    # 获得物品
    hero.add_item("真武剑")
    hero.add_item("道袍")
    print(f"获得的物品: {', '.join(hero.inventory)}")


if __name__ == "__main__":
    import sys
    
    print("Wuxia Cultivation Creator - Python API 示例")
    print()
    
    if len(sys.argv) > 1:
        example = sys.argv[1]
        if example == "1":
            run_game_example()
        elif example == "2":
            save_and_load_example()
        elif example == "3":
            character_example()
        else:
            print(f"未知示例: {example}")
    else:
        print("使用方法:")
        print("  python example_usage.py 1  # 运行游戏示例")
        print("  python example_usage.py 2  # 保存和加载示例")
        print("  python example_usage.py 3  # 角色系统示例")
        print()
        print("或者运行全部示例:")
        
        # character_example()
        save_and_load_example()
        # run_game_example()  # 这个会进入交互模式，放在最后
