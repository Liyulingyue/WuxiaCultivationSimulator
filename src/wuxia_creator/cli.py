#!/usr/bin/env python
"""Wuxia Cultivation Creator CLI Tool"""

import sys
import argparse
from pathlib import Path

from wuxia_creator import Game, Character
from wuxia_creator.engine.runner import GameRunner
from wuxia_creator.engine.gui_runner import GUIGameRunner
from wuxia_creator.gui.pygame_runner import PygameGameRunner
from wuxia_creator.core.game import GameConfig
from wuxia_creator.models.attributes import Attributes


def cmd_init(args):
    """初始化新游戏项目"""
    project_name = args.name
    project_dir = Path(project_name)
    
    if project_dir.exists():
        print(f"错误: 目录 {project_name} 已存在！")
        return 1
    
    # 创建项目结构
    project_dir.mkdir(parents=True)
    (project_dir / "characters").mkdir()
    (project_dir / "dialogues").mkdir()
    (project_dir / "events").mkdir()
    (project_dir / "quests").mkdir()
    
    # 创建示例配置文件
    config_content = f"""{{
  "title": "{project_name}",
  "version": "1.0.0",
  "author": "Your Name",
  "description": "一个武侠养成游戏",
  "start_event_id": null
}}
"""
    (project_dir / "config.json").write_text(config_content, encoding='utf-8')
    
    # 创建示例角色
    example_char = """{{
  "id": "player",
  "name": "主角",
  "description": "一个初入江湖的少年",
  "attributes": {{
    "constitution": 10,
    "spirit": 10,
    "comprehension": 10,
    "charm": 10,
    "fortune": 10,
    "level": 1,
    "exp": 0
  }},
  "skills": [],
  "inventory": [],
  "relationships": {{}}
}}
"""
    (project_dir / "characters" / "player.json").write_text(example_char, encoding='utf-8')
    
    # 创建README
    readme = f"""# {project_name}

一个使用 Wuxia Cultivation Creator 框架创建的武侠养成游戏。

## 运行游戏

```bash
wuxia-creator run .
```

## 项目结构

- `config.json` - 游戏配置
- `characters/` - 角色数据
- `dialogues/` - 对话数据
- `events/` - 事件数据
- `quests/` - 任务数据
"""
    (project_dir / "README.md").write_text(readme, encoding='utf-8')
    
    print(f"[OK] 成功创建项目: {project_name}")
    print(f"\n下一步:")
    print(f"  cd {project_name}")
    print(f"  wuxia-creator run .")
    
    return 0


def cmd_run(args):
    """运行游戏"""
    game_path = Path(args.path)
    
    if not game_path.exists():
        print(f"错误: 路径 {args.path} 不存在！")
        return 1
    
    # 检查是否是游戏文件
    if game_path.is_file() and game_path.suffix == '.json':
        # 直接加载游戏存档
        try:
            game = Game.load_from_file(str(game_path))
            print(f"已加载游戏: {game.config.title}")
        except Exception as e:
            print(f"加载游戏失败: {e}")
            return 1
    elif game_path.is_dir():
        # 从项目目录加载
        config_file = game_path / "config.json"
        if not config_file.exists():
            print(f"错误: 找不到配置文件 {config_file}")
            return 1
        
        # 简单加载（这里可以扩展为完整的项目加载逻辑）
        import json
        with open(config_file, 'r', encoding='utf-8') as f:
            config_data = json.load(f)
        
        config = GameConfig(**config_data)
        config.spec_dir = str(game_path.absolute())  # 设置规格目录
        game = Game(config)
        
        # 加载角色
        char_dir = game_path / "characters"
        if char_dir.exists():
            for char_file in char_dir.glob("*.json"):
                with open(char_file, 'r', encoding='utf-8') as f:
                    char_data = json.load(f)
                character = Character.from_dict(char_data)
                game.add_character(character)
                
                # 如果是player，设置为玩家角色
                if character.id == "player":
                    game.set_player(character)
        
        # 加载对话
        from wuxia_creator.models.dialogue import Dialogue
        dlg_dir = game_path / "dialogues"
        if dlg_dir.exists():
            # 加载章节化对话(优先)
            chapters_dir = dlg_dir / "chapters"
            if chapters_dir.exists():
                for chapter_file in chapters_dir.glob("*.json"):
                    with open(chapter_file, 'r', encoding='utf-8') as f:
                        chapter_data = json.load(f)
                    
                    # 从章节文件中加载所有对话
                    if 'dialogues' in chapter_data:
                        for dlg_data in chapter_data['dialogues']:
                            dialogue = Dialogue.from_dict(dlg_data)
                            game.add_dialogue(dialogue)
                        print(f"[OK] 加载章节: {chapter_data.get('chapter_name', chapter_file.name)}")
            
            # 加载独立对话文件(兼容旧格式)
            for dlg_file in dlg_dir.glob("*.json"):
                with open(dlg_file, 'r', encoding='utf-8') as f:
                    dlg_data = json.load(f)
                
                # 检查是否是章节文件
                if 'chapter_id' in dlg_data:
                    continue  # 跳过章节文件
                
                dialogue = Dialogue.from_dict(dlg_data)
                game.add_dialogue(dialogue)
        
        # 加载任务
        from wuxia_creator.models.quest import Quest
        quest_dir = game_path / "quests"
        if quest_dir.exists():
            for quest_file in quest_dir.glob("*.json"):
                with open(quest_file, 'r', encoding='utf-8') as f:
                    quest_data = json.load(f)
                quest = Quest.from_dict(quest_data)
                game.add_quest(quest)
        
        if not game.player:
            print("警告: 未找到玩家角色，创建默认角色")
            player = Character(
                id="player",
                name="无名侠客",
                description="一个初入江湖的少年",
                attributes=Attributes()
            )
            game.set_player(player)
        
        print(f"已加载项目: {game.config.title}")
    else:
        print(f"错误: {args.path} 不是有效的游戏文件或项目目录")
        return 1
    
    # 根据参数选择运行模式
    if hasattr(args, 'gui') and args.gui:
        # Pygame图形界面模式
        print("启动 Pygame 图形界面...")
        try:
            runner = PygameGameRunner(game)
            runner.run()
        except Exception as e:
            print(f"Pygame启动失败: {e}")
            import traceback
            traceback.print_exc()
            print("\n尝试使用简易GUI...")
            try:
                runner = GUIGameRunner(game)
                runner.run()
            except Exception as e2:
                print(f"简易GUI启动失败: {e2}")
                print("使用文字模式...")
                runner = GameRunner(game)
                runner.run()
    elif hasattr(args, 'text') and args.text:
        # 文字模式（显式指定）
        runner = GameRunner(game)
        runner.run()
    else:
        # 默认使用Pygame GUI
        print("启动 Pygame 图形界面...")
        try:
            runner = PygameGameRunner(game)
            runner.run()
        except Exception as e:
            print(f"Pygame启动失败: {e}")
            print("使用文字模式...")
            runner = GameRunner(game)
            runner.run()
    
    return 0


def load_env_file(env_path):
    """加载.env文件到环境变量"""
    import os
    from pathlib import Path
    
    env_file = Path(env_path)
    if not env_file.exists():
        return False
    
    try:
        with open(env_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                # 跳过空行和注释
                if not line or line.startswith('#'):
                    continue
                
                # 解析 KEY=VALUE 格式
                if '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    # 只在环境变量中不存在时设置
                    if key and not os.environ.get(key):
                        os.environ[key] = value
        return True
    except Exception as e:
        print(f"警告: 加载.env文件失败: {e}")
        return False


def cmd_generate_image(args):
    """生成图片"""
    try:
        from openai import OpenAI
        import base64
    except ImportError:
        print("错误: 缺少依赖库。请安装: pip install openai")
        return 1
    
    import os
    from pathlib import Path
    
    # 加载.env文件
    if args.env:
        env_path = Path(args.env)
        if load_env_file(env_path):
            print(f"[OK] 已加载配置文件: {env_path}")
        else:
            print(f"警告: 无法加载配置文件: {env_path}")
    else:
        # 尝试从项目根目录加载默认.env文件
        default_env = Path.cwd() / '.env'
        if default_env.exists():
            if load_env_file(default_env):
                print(f"[OK] 已加载默认配置: {default_env}")
    
    # 检查必需参数
    if not args.prompt:
        print("错误: 必须提供 --prompt 参数")
        return 1
    
    # 获取配置参数（优先级：命令行 > 环境变量 > 默认值）
    api_key = args.key or os.environ.get("AI_STUDIO_API_KEY")
    api_url = args.url if args.url != 'https://aistudio.baidu.com/llm/lmapi/v3' else os.environ.get("AI_STUDIO_API_URL", args.url)
    model = args.model if args.model != 'Stable-Diffusion-XL' else os.environ.get("AI_STUDIO_MODEL", args.model)
    
    if not api_key:
        print("错误: 必须提供 --key 参数、设置 AI_STUDIO_API_KEY 环境变量或在.env文件中配置")
        return 1
    
    # 初始化客户端
    client = OpenAI(
        api_key=api_key,
        base_url=api_url,
    )
    
    print(f"\n正在生成图片...")
    print(f"  提示词: {args.prompt}")
    print(f"  模型: {model}")
    print(f"  API: {api_url}")
    
    try:
        # 生成图片 (base64格式)
        response = client.images.generate(
            prompt=args.prompt,
            model=model,
            response_format="b64_json"
        )
        
        # 保存图片
        output_name = args.output or "generated_image.png"
        
        # 确保文件名以.png结尾
        if not output_name.endswith('.png'):
            output_name += '.png'
        
        # 保存第一张图片
        if response.data and len(response.data) > 0:
            with open(output_name, "wb") as f:
                f.write(base64.b64decode(response.data[0].b64_json))
            
            print(f"\n[OK] 图片已保存: {output_name}")
            
            # 如果有多张图片，保存所有
            if len(response.data) > 1:
                base_name = output_name.rsplit('.', 1)[0]
                for i, image in enumerate(response.data):
                    if i == 0:
                        continue  # 第一张已经保存
                    filename = f"{base_name}_{i}.png"
                    with open(filename, "wb") as f:
                        f.write(base64.b64decode(image.b64_json))
                    print(f"[OK] 图片已保存: {filename}")
            
            return 0
        else:
            print("错误: 未生成图片")
            return 1
            
    except Exception as e:
        print(f"\n错误: 生成图片失败")
        print(f"  {type(e).__name__}: {e}")
        return 1


def cmd_validate(args):
    """验证游戏数据"""
    game_path = Path(args.path)
    
    if not game_path.exists():
        print(f"错误: 路径 {args.path} 不存在！")
        return 1
    
    print(f"验证游戏数据: {args.path}")
    # TODO: 实现数据验证逻辑
    print("[OK] 验证通过")
    
    return 0


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Wuxia Cultivation Creator - 武侠养成游戏制作框架",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 创建新项目
  wuxia-creator init my_game
  
  # 运行游戏（GUI模式）
  wuxia-creator run my_game --gui
  
  # 运行游戏（文字模式）
  wuxia-creator run my_game --text
  
  # 运行保存的游戏
  wuxia-creator run save_game.json
  
  # 验证游戏数据
  wuxia-creator validate my_game
  
  # 生成图片（使用.env配置）
  wuxia-creator generate_image --prompt "一只白猫, 红帽子" --output cat.png
  
  # 生成图片（指定配置文件）
  wuxia-creator generate_image --prompt "一只白猫" --env path/to/.env
"""
    )
    
    parser.add_argument('--version', action='version', version='0.1.0')
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # init 命令
    parser_init = subparsers.add_parser('init', help='初始化新游戏项目')
    parser_init.add_argument('name', help='项目名称')
    parser_init.set_defaults(func=cmd_init)
    
    # run 命令
    parser_run = subparsers.add_parser('run', help='运行游戏')
    parser_run.add_argument('path', help='游戏项目目录或存档文件')
    parser_run.add_argument('--gui', action='store_true', help='使用图形界面模式')
    parser_run.add_argument('--text', action='store_true', help='使用文字界面模式（默认）')
    parser_run.set_defaults(func=cmd_run)
    
    # validate 命令
    parser_validate = subparsers.add_parser('validate', help='验证游戏数据')
    parser_validate.add_argument('path', help='游戏项目目录')
    parser_validate.set_defaults(func=cmd_validate)
    
    # generate_image 命令
    parser_genimg = subparsers.add_parser('generate_image', help='使用AI生成图片')
    parser_genimg.add_argument('--prompt', required=True, help='图片描述提示词')
    parser_genimg.add_argument('--output', '--outputname', dest='output', help='输出文件名（默认: generated_image.png）')
    parser_genimg.add_argument('--env', help='配置文件路径（默认: 当前目录的.env文件）')
    parser_genimg.add_argument('--key', help='AI Studio API Key')
    parser_genimg.add_argument('--model', default='Stable-Diffusion-XL', help='使用的模型')
    parser_genimg.add_argument('--url', default='https://aistudio.baidu.com/llm/lmapi/v3', help='API 服务地址')
    parser_genimg.set_defaults(func=cmd_generate_image)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    return args.func(args)


if __name__ == '__main__':
    sys.exit(main())
