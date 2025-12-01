"""
快速启动GuYuexuan - 文字模式

命令行文字版本，适合调试和AI交互
"""

import sys
from pathlib import Path

# 添加src到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / "src"))

try:
    from wuxia_creator import Game, Character, GameRunner
    from wuxia_creator.core.game import GameConfig
    from wuxia_creator.models.attributes import Attributes
    import json
    
    print("=" * 70)
    print(" " * 20 + "武侠养成游戏启动器 - 文字模式")
    print("=" * 70)
    print("\n正在加载游戏数据...\n")
    
    # 加载GuYuexuan游戏
    game_path = project_root / "demos" / "specs" / "GuYuexuan"
    config_file = game_path / "config.json"
    
    if not config_file.exists():
        print(f"错误: 找不到游戏配置文件 {config_file}")
        print("\n请确保GuYuexuan游戏数据存在。")
        sys.exit(1)
    
    # 加载配置
    with open(config_file, 'r', encoding='utf-8') as f:
        config_data = json.load(f)
    
    config = GameConfig(**config_data)
    game = Game(config)
    
    # 加载角色
    char_dir = game_path / "characters"
    if char_dir.exists():
        for char_file in char_dir.glob("*.json"):
            with open(char_file, 'r', encoding='utf-8') as f:
                char_data = json.load(f)
            character = Character.from_dict(char_data)
            game.add_character(character)
            
            if character.id == "player":
                game.set_player(character)
        
        print(f"✓ 已加载 {len(game.characters)} 个角色")
    
    # 加载对话
    dlg_dir = game_path / "dialogues"
    if dlg_dir.exists():
        from wuxia_creator.models.dialogue import Dialogue
        for dlg_file in dlg_dir.glob("*.json"):
            with open(dlg_file, 'r', encoding='utf-8') as f:
                dlg_data = json.load(f)
            dialogue = Dialogue.from_dict(dlg_data)
            game.add_dialogue(dialogue)
        
        print(f"✓ 已加载 {len(game.dialogues)} 个对话")
    
    if not game.player:
        print("警告: 未找到玩家角色，创建默认角色")
        player = Character(
            id="player",
            name="大师兄",
            description="逍遥谷的大弟子",
            attributes=Attributes(
                constitution=15,
                spirit=12,
                comprehension=8
            )
        )
        game.set_player(player)
    
    print(f"\n✓ 游戏加载完成: {game.config.title}")
    print("   启动文字模式...\n")
    
    # 启动文字模式
    runner = GameRunner(game)
    runner.run()
    
    print("\n感谢游玩！")

except Exception as e:
    print(f"启动失败: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
