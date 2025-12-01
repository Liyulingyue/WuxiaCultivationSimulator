"""
Base Scene class for Pygame GUI.
"""

import pygame
import pygame_gui
from abc import ABC, abstractmethod
from typing import Optional
from pathlib import Path


class Scene(ABC):
    """
    Abstract base class for all game scenes.
    
    Each scene represents a different game state (menu, dialogue, battle, inventory, etc.)
    and handles its own rendering, event processing, and updates.
    """
    
    # 类级别的主题路径缓存
    _theme_path = None
    
    def __init__(self, game_app: 'GameApp'):
        """
        Initialize the scene.
        
        Args:
            game_app: Reference to the main GameApp instance
        """
        self.game_app = game_app
        self.game = game_app.game
        
        # 确保主题文件存在
        if Scene._theme_path is None:
            theme_path = Path(__file__).parent / "theme.json"
            
            # 如果主题文件不存在或字体路径无效,重新生成
            if not theme_path.exists():
                try:
                    from .theme_generator import save_theme
                    save_theme(theme_path)
                except Exception as e:
                    print(f"警告: 无法生成主题文件: {e}")
                    theme_path = None
            
            Scene._theme_path = str(theme_path) if theme_path and theme_path.exists() else None
        
        self.ui_manager = pygame_gui.UIManager(
            (game_app.window_width, game_app.window_height),
            theme_path=Scene._theme_path
        )
        self.is_active = True
        
    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> None:
        """
        Handle pygame events.
        
        Args:
            event: Pygame event to process
        """
        pass
    
    @abstractmethod
    def update(self, time_delta: float) -> None:
        """
        Update scene logic.
        
        Args:
            time_delta: Time passed since last update (in seconds)
        """
        pass
    
    @abstractmethod
    def render(self, screen: pygame.Surface) -> None:
        """
        Render the scene to the screen.
        
        Args:
            screen: Pygame surface to render to
        """
        pass
    
    def on_enter(self) -> None:
        """Called when entering this scene."""
        self.is_active = True
    
    def on_exit(self) -> None:
        """Called when exiting this scene."""
        self.is_active = False
        
    def switch_scene(self, scene_name: str, **kwargs) -> None:
        """
        Request to switch to another scene.
        
        Args:
            scene_name: Name of the scene to switch to
            **kwargs: Additional arguments to pass to the new scene
        """
        self.game_app.switch_scene(scene_name, **kwargs)
