"""
游戏启动场景 - 开始界面
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UILabel, UIPanel
from ..scene import Scene
from pathlib import Path


class StartMenuScene(Scene):
    """
    游戏启动界面 - 第一个显示的场景
    包含: 开始游戏、读取存档、退出游戏
    """
    
    def __init__(self, game_app):
        """
        Initialize the start menu scene.
        
        Args:
            game_app: Reference to the main GameApp
        """
        super().__init__(game_app)
        
        # 背景图片
        self.background_image = None
        self._load_background()
        
        # UI Elements
        self._create_ui()
    
    def _load_background(self):
        """加载背景图片"""
        if hasattr(self.game, 'config'):
            config_dict = self.game.config.__dict__ if hasattr(self.game.config, '__dict__') else {}
            if 'assets' in config_dict and 'backgrounds' in config_dict['assets']:
                bg_path = config_dict['assets']['backgrounds'].get('main_menu')
                if bg_path:
                    self.background_image = self.game_app.asset_manager.load_image(
                        bg_path,
                        size=(self.game_app.window_width, self.game_app.window_height),
                        create_placeholder=False
                    )
    
    def _create_ui(self):
        """Create start menu UI elements."""
        # 游戏标题
        title_text = self.game.config.title if hasattr(self.game, 'config') else "武侠养成游戏"
        
        self.title_label = UILabel(
            relative_rect=pygame.Rect(240, 150, 800, 100),
            text=title_text,
            manager=self.ui_manager
        )
        
        # 副标题/版本信息
        version_text = "基于 Pygame 的武侠养成游戏制作框架"
        if hasattr(self.game, 'config') and hasattr(self.game.config, 'version'):
            version_text = f"版本 {self.game.config.version}"
        
        self.version_label = UILabel(
            relative_rect=pygame.Rect(340, 260, 600, 40),
            text=version_text,
            manager=self.ui_manager
        )
        
        # 菜单按钮配置
        button_width = 350
        button_height = 70
        button_x = (self.game_app.window_width - button_width) // 2
        start_y = 350
        spacing = 90
        
        # 开始游戏按钮
        self.new_game_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y, button_width, button_height),
            text="【开始游戏】",
            manager=self.ui_manager
        )
        
        # 读取存档按钮
        self.load_game_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y + spacing, button_width, button_height),
            text="【读取存档】",
            manager=self.ui_manager
        )
        
        # 设置按钮 (预留)
        self.settings_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y + spacing * 2, button_width, button_height),
            text="【游戏设置】",
            manager=self.ui_manager
        )
        
        # 退出游戏按钮
        self.quit_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y + spacing * 3, button_width, button_height),
            text="【退出游戏】",
            manager=self.ui_manager
        )
        
        # 检查是否有存档,没有则禁用读取按钮
        self._check_save_files()
    
    def _check_save_files(self):
        """检查是否有存档文件"""
        # 查找存档文件
        save_dir = Path("saves")
        has_saves = False
        
        if save_dir.exists():
            save_files = list(save_dir.glob("*.json"))
            has_saves = len(save_files) > 0
        
        if not has_saves:
            self.load_game_button.disable()
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.new_game_button:
                # 开始新游戏
                self._start_new_game()
            
            elif event.ui_element == self.load_game_button:
                # 读取存档
                self.switch_scene('load_game')
            
            elif event.ui_element == self.settings_button:
                # 游戏设置
                self.switch_scene('settings')
            
            elif event.ui_element == self.quit_button:
                # 退出游戏
                self.game_app.quit()
    
    def _start_new_game(self):
        """开始新游戏"""
        # 检查游戏是否已初始化
        if not self.game.characters:
            print("警告: 游戏数据未加载,无法开始游戏")
            return
        
        # 重置游戏状态
        # TODO: 这里可以添加重置逻辑
        
        # 检查是否有开场对话配置
        if hasattr(self.game.config, 'opening_dialogue_id'):
            opening_dialogue_id = self.game.config.opening_dialogue_id
            # 进入开场对话
            self.switch_scene('dialogue', dialogue_id=opening_dialogue_id)
        else:
            # 直接进入主场景(养成或主菜单)
            main_scene = getattr(self.game.config, 'main_scene', 'cultivation')
            self.switch_scene(main_scene)
    
    def update(self, time_delta: float) -> None:
        """Update scene logic."""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """Render the start menu."""
        # 绘制背景
        if self.background_image:
            screen.blit(self.background_image, (0, 0))
        else:
            # 绘制渐变背景
            for y in range(self.game_app.window_height):
                ratio = y / self.game_app.window_height
                r = int(15 + ratio * 25)
                g = int(15 + ratio * 20)
                b = int(30 + ratio * 40)
                pygame.draw.line(screen, (r, g, b), (0, y), (self.game_app.window_width, y))
        
        # 绘制装饰元素 - 顶部边框
        pygame.draw.rect(
            screen,
            (120, 100, 80),
            pygame.Rect(0, 0, self.game_app.window_width, 8)
        )
        
        # 绘制装饰元素 - 底部边框
        pygame.draw.rect(
            screen,
            (120, 100, 80),
            pygame.Rect(0, self.game_app.window_height - 8, self.game_app.window_width, 8)
        )
        
        # 绘制标题背景装饰
        title_bg = pygame.Rect(200, 130, 880, 160)
        pygame.draw.rect(screen, (40, 35, 50, 128), title_bg, border_radius=15)
        pygame.draw.rect(screen, (150, 130, 100), title_bg, 3, border_radius=15)
