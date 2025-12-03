"""
Main Pygame application class.
"""

import pygame
import sys
from typing import Dict, Optional, Type
from pathlib import Path
from ..core.game import Game
from .scene import Scene
from .asset_manager import AssetManager


class GameApp:
    """
    Main application class that manages the Pygame window,
    scene transitions, and the game loop.
    """
    
    def __init__(
        self,
        game: Game,
        window_width: int = 1280,
        window_height: int = 720,
        title: str = "武侠养成游戏",
        fps: int = 60
    ):
        """
        Initialize the Pygame application.
        
        Args:
            game: The Game instance to run
            window_width: Window width in pixels
            window_height: Window height in pixels
            title: Window title
            fps: Target frames per second
        """
        # Initialize Pygame
        pygame.init()
        
        # Initialize font module with Chinese support
        pygame.font.init()
        
        # Preload Chinese fonts
        try:
            from .font_utils import preload_fonts_for_pygame_gui
            preload_fonts_for_pygame_gui()
        except Exception as e:
            print(f"警告: 字体预加载失败: {e}")
        
        pygame.display.set_caption(title)
        
        # Window settings
        self.window_width = window_width
        self.window_height = window_height
        self.screen = pygame.display.set_mode((window_width, window_height))
        self.clock = pygame.time.Clock()
        self.fps = fps
        
        # Game instance
        self.game = game
        
        # Asset manager
        # Try to get base path from game config
        asset_base_path = None
        if hasattr(game, 'config') and hasattr(game.config, 'spec_dir'):
            asset_base_path = game.config.spec_dir
        self.asset_manager = AssetManager(base_path=asset_base_path)
        
        # Scene management
        self.scenes: Dict[str, Type[Scene]] = {}
        self.current_scene: Optional[Scene] = None
        self.running = False
        
    def register_scene(self, name: str, scene_class: Type[Scene]) -> None:
        """
        Register a scene class.
        
        Args:
            name: Unique name for the scene
            scene_class: Scene class to register
        """
        self.scenes[name] = scene_class
    
    def switch_scene(self, name: str, **kwargs) -> None:
        """
        Switch to a different scene.
        
        Args:
            name: Name of the scene to switch to
            **kwargs: Additional arguments to pass to the scene constructor
        """
        if name not in self.scenes:
            raise ValueError(f"Scene '{name}' not registered")
        
        # Exit current scene
        if self.current_scene:
            self.current_scene.on_exit()
        
        # Create and enter new scene
        scene_class = self.scenes[name]
        self.current_scene = scene_class(self, **kwargs)
        self.current_scene.on_enter()
    
    def run(self, initial_scene: str, **kwargs) -> None:
        """
        Start the main game loop.
        
        Args:
            initial_scene: Name of the first scene to display
            **kwargs: Additional arguments for the initial scene
        """
        self.running = True
        self.switch_scene(initial_scene, **kwargs)
        
        while self.running:
            time_delta = self.clock.tick(self.fps) / 1000.0
            
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    break
                
                # Pass event to current scene
                if self.current_scene:
                    self.current_scene.handle_event(event)
                    self.current_scene.ui_manager.process_events(event)
            
            # Update
            if self.current_scene:
                self.current_scene.update(time_delta)
                self.current_scene.ui_manager.update(time_delta)
            
            # Render
            self.screen.fill((0, 0, 0))  # Clear screen
            if self.current_scene:
                self.current_scene.render(self.screen)
                self.current_scene.ui_manager.draw_ui(self.screen)
            
            pygame.display.flip()
        
        # Cleanup
        pygame.quit()
        sys.exit()
    
    def quit(self) -> None:
        """Request to quit the application."""
        self.running = False
