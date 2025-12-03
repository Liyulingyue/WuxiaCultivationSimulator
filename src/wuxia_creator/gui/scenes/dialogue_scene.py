"""
Dialogue scene for character conversations.
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UITextBox, UIPanel
from typing import List, Optional
from ..scene import Scene
from ...models.dialogue import Dialogue


class DialogueScene(Scene):
    """
    Scene for displaying character dialogues and choices.
    """
    
    def __init__(self, game_app, dialogue_id: Optional[str] = None):
        """
        Initialize the dialogue scene.
        
        Args:
            game_app: Reference to the main GameApp
            dialogue_id: ID of the dialogue to display
        """
        super().__init__(game_app)
        
        self.dialogue_id = dialogue_id
        self.current_dialogue: Optional[Dialogue] = None
        self.choice_buttons: List[UIButton] = []
        
        # 图片资源
        self.current_portrait: Optional[pygame.Surface] = None
        self.current_background: Optional[pygame.Surface] = None
        
        # UI Elements
        self._create_ui()
        
        # Load initial dialogue
        if dialogue_id:
            self._load_dialogue(dialogue_id)
    
    def _create_ui(self):
        """Create the UI elements."""
        # Background panel
        self.bg_panel = UIPanel(
            relative_rect=pygame.Rect(50, 400, 1180, 270),
            starting_height=0,
            manager=self.ui_manager
        )
        
        # Character name label
        self.name_box = UITextBox(
            html_text="角色名",
            relative_rect=pygame.Rect(70, 420, 200, 40),
            manager=self.ui_manager
        )
        
        # Dialogue text box
        self.text_box = UITextBox(
            html_text="对话内容...",
            relative_rect=pygame.Rect(70, 470, 1140, 120),
            manager=self.ui_manager
        )
        
        # Continue button
        self.continue_button = UIButton(
            relative_rect=pygame.Rect(1050, 610, 160, 40),
            text="继续",
            manager=self.ui_manager
        )
    
    def _load_dialogue(self, dialogue_id: str):
        """Load and display a dialogue."""
        # Get dialogue from game (dialogues is a dict)
        self.current_dialogue = self.game.get_dialogue(dialogue_id)
        
        if self.current_dialogue:
            self._update_display()
        else:
            print(f"警告: 对话 {dialogue_id} 不存在")
    
    def _update_display(self):
        """Update the display with current dialogue."""
        if not self.current_dialogue:
            return
        
        # Update character name (use speaker directly)
        character_name = self.current_dialogue.speaker
        
        self.name_box.set_text(character_name)
        
        # Update dialogue text
        self.text_box.set_text(self.current_dialogue.text)
        
        # 加载角色立绘
        self._load_portrait()
        
        # 加载背景图片
        self._load_background()
        
        # Clear existing choice buttons
        for button in self.choice_buttons:
            button.kill()
        self.choice_buttons.clear()
        
        # Create choice buttons if available
        if self.current_dialogue.choices:
            self.continue_button.hide()
            
            y_offset = 610
            for i, choice in enumerate(self.current_dialogue.choices):
                button = UIButton(
                    relative_rect=pygame.Rect(70, y_offset - i * 50, 400, 45),
                    text=choice.text,
                    manager=self.ui_manager
                )
                button.choice_data = choice
                self.choice_buttons.append(button)
        else:
            self.continue_button.show()
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            # Handle continue button
            if event.ui_element == self.continue_button:
                # Check if there's a next dialogue
                if self.current_dialogue and self.current_dialogue.auto_next:
                    self._load_dialogue(self.current_dialogue.auto_next)
                else:
                    # No more dialogue, go to main scene (cultivation or main menu)
                    self._end_dialogue()
            
            # Handle choice buttons
            for button in self.choice_buttons:
                if event.ui_element == button:
                    choice = button.choice_data
                    
                    # Apply choice effects if specified
                    if choice.effects:
                        # 检查是否有开始养成的标记
                        if 'start_cultivation' in choice.effects and choice.effects['start_cultivation']:
                            # 应用效果后进入养成界面
                            self._apply_effects(choice.effects)
                            self.switch_scene('integrated')
                            return
                        else:
                            self._apply_effects(choice.effects)
                    
                    # Go to next dialogue if specified
                    if choice.next_dialogue_id:
                        self._load_dialogue(choice.next_dialogue_id)
                    else:
                        self._end_dialogue()
                    break
    
    def _apply_effects(self, effects: dict):
        """应用对话选项的效果"""
        # TODO: 实现完整的效果系统
        for key, value in effects.items():
            print(f"应用效果: {key} = {value}")
    
    def _load_portrait(self):
        """加载角色立绘"""
        if not self.current_dialogue:
            return
        
        # 检查对话是否配置了不显示立绘
        if self.current_dialogue.show_portrait is False:
            self.current_portrait = None
            return
        
        # 尝试从对话配置中获取立绘路径
        portrait_path = self.current_dialogue.portrait
        
        # 如果没有指定，尝试从角色配置中获取
        if not portrait_path:
            speaker = self.current_dialogue.speaker
            # 尝试从游戏中获取角色配置
            character = None
            if hasattr(self.game, 'characters') and speaker in self.game.characters:
                character = self.game.characters[speaker]
                if hasattr(character, 'custom_data') and isinstance(character.custom_data, dict):
                    portrait_path = character.custom_data.get('portrait')
        
        # 加载立绘
        self.current_portrait = self.game_app.asset_manager.load_image(
            portrait_path,
            size=(200, 280),
            create_placeholder=True
        )
    
    def _load_background(self):
        """加载背景图片"""
        if not self.current_dialogue:
            return
        
        # 尝试从对话配置中获取背景路径
        background_path = self.current_dialogue.background
        
        # 如果没有指定，尝试使用默认对话背景
        if not background_path:
            # 尝试从配置中获取
            if hasattr(self.game, 'config'):
                config_dict = self.game.config.__dict__ if hasattr(self.game.config, '__dict__') else {}
                if 'assets' in config_dict and 'backgrounds' in config_dict['assets']:
                    background_path = config_dict['assets']['backgrounds'].get('dialogue')
        
        # 加载背景（如果不存在不生成占位图）
        if background_path:
            self.current_background = self.game_app.asset_manager.load_image(
                background_path,
                size=(self.game_app.window_width, self.game_app.window_height),
                create_placeholder=False
            )
    
    def _end_dialogue(self):
        """结束对话,返回主场景"""
        # 检查配置中的主场景
        if hasattr(self.game.config, 'main_scene'):
            main_scene = self.game.config.main_scene
            self.switch_scene(main_scene)
        else:
            # 默认返回主菜单
            self.switch_scene('main')
    
    def update(self, time_delta: float) -> None:
        """Update scene logic."""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """Render the scene."""
        # 绘制背景
        if self.current_background:
            # 如果有背景图片，显示背景图片
            screen.blit(self.current_background, (0, 0))
        else:
            # 绘制默认渐变背景
            for y in range(self.game_app.window_height):
                color_value = int(20 + (y / self.game_app.window_height) * 30)
                pygame.draw.line(
                    screen,
                    (color_value, color_value, color_value + 10),
                    (0, y),
                    (self.game_app.window_width, y)
                )
        
        # 绘制角色立绘
        if self.current_dialogue and self.current_portrait:
            screen.blit(self.current_portrait, (150, 100))
