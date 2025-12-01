"""
游戏设置场景
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UILabel, UIHorizontalSlider
from ..scene import Scene


class SettingsScene(Scene):
    """
    游戏设置界面
    音量、窗口模式等设置
    """
    
    def __init__(self, game_app):
        """
        Initialize the settings scene.
        
        Args:
            game_app: Reference to the main GameApp
        """
        super().__init__(game_app)
        
        # 设置项
        self.bgm_volume = 50
        self.sfx_volume = 50
        
        # UI Elements
        self._create_ui()
    
    def _create_ui(self):
        """Create settings UI elements."""
        # 标题
        self.title_label = UILabel(
            relative_rect=pygame.Rect(490, 80, 300, 50),
            text="【游戏设置】",
            manager=self.ui_manager
        )
        
        # 音乐音量
        self.bgm_label = UILabel(
            relative_rect=pygame.Rect(300, 200, 200, 40),
            text="背景音乐:",
            manager=self.ui_manager
        )
        
        self.bgm_slider = UIHorizontalSlider(
            relative_rect=pygame.Rect(520, 200, 400, 40),
            start_value=self.bgm_volume,
            value_range=(0, 100),
            manager=self.ui_manager
        )
        
        self.bgm_value_label = UILabel(
            relative_rect=pygame.Rect(940, 200, 100, 40),
            text=f"{self.bgm_volume}%",
            manager=self.ui_manager
        )
        
        # 音效音量
        self.sfx_label = UILabel(
            relative_rect=pygame.Rect(300, 280, 200, 40),
            text="音效音量:",
            manager=self.ui_manager
        )
        
        self.sfx_slider = UIHorizontalSlider(
            relative_rect=pygame.Rect(520, 280, 400, 40),
            start_value=self.sfx_volume,
            value_range=(0, 100),
            manager=self.ui_manager
        )
        
        self.sfx_value_label = UILabel(
            relative_rect=pygame.Rect(940, 280, 100, 40),
            text=f"{self.sfx_volume}%",
            manager=self.ui_manager
        )
        
        # 窗口模式 (预留)
        self.window_label = UILabel(
            relative_rect=pygame.Rect(300, 360, 200, 40),
            text="窗口模式:",
            manager=self.ui_manager
        )
        
        self.fullscreen_button = UIButton(
            relative_rect=pygame.Rect(520, 360, 180, 40),
            text="窗口",
            manager=self.ui_manager
        )
        
        # 说明文字
        self.info_label = UILabel(
            relative_rect=pygame.Rect(300, 480, 680, 40),
            text="提示: 设置将在下次启动游戏时生效",
            manager=self.ui_manager
        )
        
        # 返回按钮
        self.back_button = UIButton(
            relative_rect=pygame.Rect(440, 580, 200, 60),
            text="【返回】",
            manager=self.ui_manager
        )
        
        # 保存按钮
        self.save_button = UIButton(
            relative_rect=pygame.Rect(660, 580, 200, 60),
            text="【保存设置】",
            manager=self.ui_manager
        )
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.back_button:
                # 返回开始菜单
                self.switch_scene('start')
            
            elif event.ui_element == self.save_button:
                # 保存设置
                self._save_settings()
                self.switch_scene('start')
            
            elif event.ui_element == self.fullscreen_button:
                # 切换窗口模式 (预留)
                pass
        
        elif event.type == pygame_gui.UI_HORIZONTAL_SLIDER_MOVED:
            if event.ui_element == self.bgm_slider:
                self.bgm_volume = int(self.bgm_slider.get_current_value())
                self.bgm_value_label.set_text(f"{self.bgm_volume}%")
            
            elif event.ui_element == self.sfx_slider:
                self.sfx_volume = int(self.sfx_slider.get_current_value())
                self.sfx_value_label.set_text(f"{self.sfx_volume}%")
    
    def _save_settings(self):
        """保存设置到文件"""
        # TODO: 实现设置保存
        print(f"保存设置: BGM={self.bgm_volume}%, SFX={self.sfx_volume}%")
    
    def update(self, time_delta: float) -> None:
        """Update scene logic."""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """Render the settings scene."""
        # 绘制背景
        screen.fill((30, 30, 40))
        
        # 绘制设置面板背景
        panel_rect = pygame.Rect(250, 150, 780, 400)
        pygame.draw.rect(screen, (40, 40, 50), panel_rect, border_radius=10)
        pygame.draw.rect(screen, (100, 90, 110), panel_rect, 2, border_radius=10)
