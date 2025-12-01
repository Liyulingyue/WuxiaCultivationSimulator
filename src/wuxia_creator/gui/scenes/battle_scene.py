"""
Battle scene for turn-based combat.
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UILabel, UIProgressBar
from typing import List, Optional
from ..scene import Scene
from ...core.character import Character


class BattleScene(Scene):
    """
    Turn-based battle scene with character sprites, HP/MP bars, and action buttons.
    """
    
    def __init__(self, game_app, player: Character, enemy: Character):
        """
        Initialize the battle scene.
        
        Args:
            game_app: Reference to the main GameApp
            player: Player character
            enemy: Enemy character
        """
        super().__init__(game_app)
        
        self.player = player
        self.enemy = enemy
        self.turn = "player"  # "player" or "enemy"
        self.battle_log: List[str] = []
        
        # UI Elements
        self._create_ui()
        self._update_stats()
    
    def _create_ui(self):
        """Create battle UI elements."""
        # Player info panel
        self.player_panel = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(50, 500, 400, 180),
            starting_height=1,
            manager=self.ui_manager
        )
        
        # Player name
        self.player_name_label = UILabel(
            relative_rect=pygame.Rect(60, 510, 200, 30),
            text=self.player.name,
            manager=self.ui_manager
        )
        
        # Player HP bar
        self.player_hp_label = UILabel(
            relative_rect=pygame.Rect(60, 545, 100, 25),
            text="生命:",
            manager=self.ui_manager
        )
        
        self.player_hp_bar = UIProgressBar(
            relative_rect=pygame.Rect(140, 545, 290, 25),
            manager=self.ui_manager
        )
        
        # Player MP bar
        self.player_mp_label = UILabel(
            relative_rect=pygame.Rect(60, 575, 100, 25),
            text="内力:",
            manager=self.ui_manager
        )
        
        self.player_mp_bar = UIProgressBar(
            relative_rect=pygame.Rect(140, 575, 290, 25),
            manager=self.ui_manager
        )
        
        # Enemy info panel
        self.enemy_panel = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(830, 50, 400, 180),
            starting_height=1,
            manager=self.ui_manager
        )
        
        # Enemy name
        self.enemy_name_label = UILabel(
            relative_rect=pygame.Rect(840, 60, 200, 30),
            text=self.enemy.name,
            manager=self.ui_manager
        )
        
        # Enemy HP bar
        self.enemy_hp_label = UILabel(
            relative_rect=pygame.Rect(840, 95, 100, 25),
            text="生命:",
            manager=self.ui_manager
        )
        
        self.enemy_hp_bar = UIProgressBar(
            relative_rect=pygame.Rect(920, 95, 290, 25),
            manager=self.ui_manager
        )
        
        # Enemy MP bar
        self.enemy_mp_label = UILabel(
            relative_rect=pygame.Rect(840, 125, 100, 25),
            text="内力:",
            manager=self.ui_manager
        )
        
        self.enemy_mp_bar = UIProgressBar(
            relative_rect=pygame.Rect(920, 125, 290, 25),
            manager=self.ui_manager
        )
        
        # Action buttons
        self.attack_button = UIButton(
            relative_rect=pygame.Rect(60, 620, 120, 50),
            text="攻击",
            manager=self.ui_manager
        )
        
        self.skill_button = UIButton(
            relative_rect=pygame.Rect(200, 620, 120, 50),
            text="技能",
            manager=self.ui_manager
        )
        
        self.item_button = UIButton(
            relative_rect=pygame.Rect(340, 620, 120, 50),
            text="物品",
            manager=self.ui_manager
        )
        
        # Battle log panel
        self.log_panel = pygame_gui.elements.UIPanel(
            relative_rect=pygame.Rect(500, 500, 730, 180),
            starting_height=1,
            manager=self.ui_manager
        )
        
        self.log_label = UILabel(
            relative_rect=pygame.Rect(510, 510, 100, 30),
            text="战斗记录:",
            manager=self.ui_manager
        )
        
        self.log_text = pygame_gui.elements.UITextBox(
            html_text="",
            relative_rect=pygame.Rect(510, 545, 700, 120),
            manager=self.ui_manager
        )
    
    def _update_stats(self):
        """Update character stats display."""
        # Update player stats
        player_hp_percent = self.player.attributes.hp / self.player.attributes.max_hp
        self.player_hp_bar.set_current_progress(player_hp_percent * 100)
        
        player_mp_percent = self.player.attributes.mp / self.player.attributes.max_mp
        self.player_mp_bar.set_current_progress(player_mp_percent * 100)
        
        # Update enemy stats
        enemy_hp_percent = self.enemy.attributes.hp / self.enemy.attributes.max_hp
        self.enemy_hp_bar.set_current_progress(enemy_hp_percent * 100)
        
        enemy_mp_percent = self.enemy.attributes.mp / self.enemy.attributes.max_mp
        self.enemy_mp_bar.set_current_progress(enemy_mp_percent * 100)
    
    def _add_log(self, message: str):
        """Add a message to the battle log."""
        self.battle_log.append(message)
        # Keep only last 5 messages
        if len(self.battle_log) > 5:
            self.battle_log.pop(0)
        
        # Update log display
        log_html = "<br>".join(self.battle_log)
        self.log_text.set_text(log_html)
    
    def _player_attack(self):
        """Execute player attack."""
        if self.turn != "player":
            return
        
        # Simple damage calculation
        damage = max(1, self.player.attributes.attack - self.enemy.attributes.defense // 2)
        self.enemy.attributes.hp = max(0, self.enemy.attributes.hp - damage)
        
        self._add_log(f"{self.player.name} 对 {self.enemy.name} 造成 {damage} 点伤害!")
        self._update_stats()
        
        # Check if enemy is defeated
        if self.enemy.attributes.hp <= 0:
            self._add_log(f"{self.enemy.name} 被击败了!")
            pygame.time.set_timer(pygame.USEREVENT + 1, 2000)  # End battle after 2 seconds
        else:
            self.turn = "enemy"
            pygame.time.set_timer(pygame.USEREVENT, 1000)  # Enemy turn after 1 second
    
    def _enemy_turn(self):
        """Execute enemy turn."""
        if self.turn != "enemy" or self.enemy.attributes.hp <= 0:
            return
        
        # Simple AI: just attack
        damage = max(1, self.enemy.attributes.attack - self.player.attributes.defense // 2)
        self.player.attributes.hp = max(0, self.player.attributes.hp - damage)
        
        self._add_log(f"{self.enemy.name} 对 {self.player.name} 造成 {damage} 点伤害!")
        self._update_stats()
        
        # Check if player is defeated
        if self.player.attributes.hp <= 0:
            self._add_log(f"{self.player.name} 被击败了...")
            pygame.time.set_timer(pygame.USEREVENT + 2, 2000)  # Game over after 2 seconds
        else:
            self.turn = "player"
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        # Enemy turn timer
        if event.type == pygame.USEREVENT:
            pygame.time.set_timer(pygame.USEREVENT, 0)  # Cancel timer
            self._enemy_turn()
        
        # Battle end timer (victory)
        elif event.type == pygame.USEREVENT + 1:
            pygame.time.set_timer(pygame.USEREVENT + 1, 0)
            self.switch_scene('main')
        
        # Battle end timer (defeat)
        elif event.type == pygame.USEREVENT + 2:
            pygame.time.set_timer(pygame.USEREVENT + 2, 0)
            self.switch_scene('main')
        
        # Button events
        elif event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.attack_button and self.turn == "player":
                self._player_attack()
            
            elif event.ui_element == self.skill_button and self.turn == "player":
                self._add_log("技能系统开发中...")
            
            elif event.ui_element == self.item_button and self.turn == "player":
                self._add_log("物品系统开发中...")
    
    def update(self, time_delta: float) -> None:
        """Update scene logic."""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """Render the battle scene."""
        # Draw background
        screen.fill((40, 35, 50))
        
        # Draw battle ground
        pygame.draw.rect(
            screen,
            (60, 50, 70),
            pygame.Rect(0, 400, self.game_app.window_width, self.game_app.window_height - 400)
        )
        
        # Draw player character sprite (placeholder)
        pygame.draw.circle(
            screen,
            (100, 150, 255),
            (250, 350),
            80
        )
        pygame.draw.rect(
            screen,
            (80, 130, 235),
            pygame.Rect(210, 430, 80, 60),
            border_radius=10
        )
        
        # Draw enemy character sprite (placeholder)
        pygame.draw.circle(
            screen,
            (255, 100, 100),
            (1030, 280),
            80
        )
        pygame.draw.rect(
            screen,
            (235, 80, 80),
            pygame.Rect(990, 360, 80, 60),
            border_radius=10
        )
        
        # Draw turn indicator
        if self.turn == "player":
            turn_text = "你的回合"
            color = (100, 255, 100)
        else:
            turn_text = "敌人回合"
            color = (255, 100, 100)
        
        font = pygame.font.Font(None, 48)
        text_surface = font.render(turn_text, True, color)
        text_rect = text_surface.get_rect(center=(640, 50))
        screen.blit(text_surface, text_rect)
