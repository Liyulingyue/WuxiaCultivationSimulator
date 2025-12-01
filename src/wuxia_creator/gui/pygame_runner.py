"""
Pygame-based game runner.
"""

from ..core.game import Game
from .game_app import GameApp
from .scenes import (
    StartMenuScene,
    LoadGameScene,
    SettingsScene,
    MainMenuScene,
    DialogueScene,
    BattleScene,
    InventoryScene,
    IntegratedCultivationScene
)


class PygameGameRunner:
    """
    Runner class that integrates the Game with Pygame GUI.
    """
    
    def __init__(
        self,
        game: Game,
        window_width: int = 1280,
        window_height: int = 720,
        fps: int = 60
    ):
        """
        Initialize the Pygame runner.
        
        Args:
            game: The Game instance to run
            window_width: Window width in pixels
            window_height: Window height in pixels
            fps: Target frames per second
        """
        self.game = game
        
        # Create GameApp
        title = game.title if hasattr(game, 'title') else "武侠养成游戏"
        self.app = GameApp(
            game=game,
            window_width=window_width,
            window_height=window_height,
            title=title,
            fps=fps
        )
        
        # Register scenes
        self.app.register_scene('start', StartMenuScene)
        self.app.register_scene('load_game', LoadGameScene)
        self.app.register_scene('settings', SettingsScene)
        self.app.register_scene('main', MainMenuScene)
        self.app.register_scene('integrated', IntegratedCultivationScene)
        self.app.register_scene('dialogue', DialogueScene)
        self.app.register_scene('battle', BattleScene)
        self.app.register_scene('inventory', InventoryScene)
    
    def run(self):
        """Start the game with Pygame GUI."""
        # Start with start menu instead of main menu
        self.app.run('start')
