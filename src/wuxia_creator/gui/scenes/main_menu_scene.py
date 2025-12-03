"""
Main menu scene.
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UILabel
from ..scene import Scene


class MainMenuScene(Scene):
    """
    Main menu scene for game navigation.
    """
    
    def __init__(self, game_app):
        """
        Initialize the main menu scene.
        
        Args:
            game_app: Reference to the main GameApp
        """
        super().__init__(game_app)
        
        # UI Elements
        self._create_ui()
    
    def _create_ui(self):
        """Create main menu UI elements."""
        # Title
        self.title_label = UILabel(
            relative_rect=pygame.Rect(340, 60, 600, 60),
            text="系统菜单",
            manager=self.ui_manager
        )
        
        # Player info
        player = self.game.player if hasattr(self.game, 'player') else self.game.get_character("player")
        
        if player:
            player_info = (
                f"{player.name}<br>"
                f"等级: {player.attributes.level} | "
                f"生命: {player.attributes.hp}/{player.attributes.max_hp} | "
                f"内力: {player.attributes.mp}/{player.attributes.max_mp}"
            )
            
            self.player_info_box = pygame_gui.elements.UITextBox(
                html_text=player_info,
                relative_rect=pygame.Rect(340, 130, 600, 80),
                manager=self.ui_manager
            )
        
        # Menu buttons - Standard Game Options
        button_width = 300
        button_height = 50
        button_x = (self.game_app.window_width - button_width) // 2
        start_y = 240
        spacing = 60
        
        # 1. Return to Game (was Character Attributes)
        self.character_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y, button_width, button_height),
            text="【返回游戏】",
            manager=self.ui_manager
        )
        
        # 2. Inventory
        self.inventory_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y + spacing, button_width, button_height),
            text="【物品背包】",
            manager=self.ui_manager
        )
        
        # 3. Save Game
        self.save_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y + spacing * 2, button_width, button_height),
            text="【保存游戏】",
            manager=self.ui_manager
        )
        
        # 4. Return to Title
        self.quit_button = UIButton(
            relative_rect=pygame.Rect(button_x, start_y + spacing * 3, button_width, button_height),
            text="【返回标题】",
            manager=self.ui_manager
        )
        
        # Debug Section
        debug_start_y = start_y + spacing * 4 + 20
        
        self.debug_label = UILabel(
            relative_rect=pygame.Rect(button_x, debug_start_y, button_width, 30),
            text="--- 开发测试功能 ---",
            manager=self.ui_manager
        )
        
        # Debug Buttons (Smaller)
        debug_btn_width = 140
        
        self.dialogue_button = UIButton(
            relative_rect=pygame.Rect(button_x, debug_start_y + 40, debug_btn_width, 40),
            text="测试对话",
            manager=self.ui_manager
        )
        
        self.battle_button = UIButton(
            relative_rect=pygame.Rect(button_x + 160, debug_start_y + 40, debug_btn_width, 40),
            text="测试战斗",
            manager=self.ui_manager
        )
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.character_button:
                # 切换到融合的养成界面
                self.switch_scene('integrated')
            
            elif event.ui_element == self.dialogue_button:
                # Find first dialogue
                if self.game.dialogues:
                    # Get first dialogue from dict
                    first_dialogue_id = next(iter(self.game.dialogues.keys()))
                    self.switch_scene('dialogue', dialogue_id=first_dialogue_id)
                else:
                    print("没有可用的对话")
            
            elif event.ui_element == self.battle_button:
                # Find player and enemy for battle demo
                player = self.game.player if hasattr(self.game, 'player') else self.game.get_character("player")
                
                # Get first non-player character as enemy
                enemy = None
                for char_id, char in self.game.characters.items():
                    if char_id != "player":
                        enemy = char
                        break
                
                if player and enemy:
                    self.switch_scene('battle', player=player, enemy=enemy)
                else:
                    print("无法开始战斗:角色不足")
            
            elif event.ui_element == self.inventory_button:
                self.switch_scene('inventory', previous_scene='main')
            
            elif event.ui_element == self.save_button:
                self.switch_scene('load_game', mode='save')
            
            elif event.ui_element == self.quit_button:
                # 返回启动菜单
                self.switch_scene('start')
    
    def update(self, time_delta: float) -> None:
        """Update scene logic."""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """Render the main menu."""
        # Draw gradient background
        for y in range(self.game_app.window_height):
            ratio = y / self.game_app.window_height
            r = int(20 + ratio * 30)
            g = int(20 + ratio * 20)
            b = int(40 + ratio * 40)
            pygame.draw.line(screen, (r, g, b), (0, y), (self.game_app.window_width, y))
        
        # Draw decorative elements
        # Top border
        pygame.draw.rect(
            screen,
            (100, 80, 120),
            pygame.Rect(0, 0, self.game_app.window_width, 5)
        )
        
        # Bottom border
        pygame.draw.rect(
            screen,
            (100, 80, 120),
            pygame.Rect(0, self.game_app.window_height - 5, self.game_app.window_width, 5)
        )
