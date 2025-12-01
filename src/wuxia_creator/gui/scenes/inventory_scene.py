"""
Inventory/backpack scene with grid layout.
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UILabel, UIPanel
from typing import List, Dict, Optional
from ..scene import Scene


class InventoryScene(Scene):
    """
    Inventory scene with grid-based item display.
    """
    
    def __init__(self, game_app, previous_scene='main'):
        """
        Initialize the inventory scene.
        
        Args:
            game_app: Reference to the main GameApp
            previous_scene: The scene to return to when closing inventory
        """
        super().__init__(game_app)
        self.previous_scene = previous_scene
        
        # Inventory settings
        self.grid_cols = 8
        self.grid_rows = 5
        self.cell_size = 80
        self.cell_padding = 10
        
        # Sample items (will be replaced with actual game data)
        self.items: List[Dict] = [
            {"id": "sword_01", "name": "青钢剑", "icon": "剑", "count": 1},
            {"id": "potion_hp", "name": "疗伤药", "icon": "药", "count": 5},
            {"id": "book_01", "name": "武功秘籍", "icon": "书", "count": 1},
            {"id": "armor_01", "name": "护心镜", "icon": "甲", "count": 1},
        ]
        
        self.selected_item: Optional[int] = None
        self.item_buttons: List[UIButton] = []
        
        # UI Elements
        self._create_ui()
    
    def _create_ui(self):
        """Create inventory UI elements."""
        # Background panel
        self.bg_panel = UIPanel(
            relative_rect=pygame.Rect(100, 50, 1080, 600),
            starting_height=0,
            manager=self.ui_manager
        )
        
        # Title
        self.title_label = UILabel(
            relative_rect=pygame.Rect(120, 70, 200, 40),
            text="物品背包",
            manager=self.ui_manager
        )
        
        # Close button
        self.close_button = UIButton(
            relative_rect=pygame.Rect(1050, 70, 100, 40),
            text="关闭",
            manager=self.ui_manager
        )
        
        # Item grid
        start_x = 120
        start_y = 130
        
        for row in range(self.grid_rows):
            for col in range(self.grid_cols):
                x = start_x + col * (self.cell_size + self.cell_padding)
                y = start_y + row * (self.cell_size + self.cell_padding)
                
                # Create item slot button
                button = UIButton(
                    relative_rect=pygame.Rect(x, y, self.cell_size, self.cell_size),
                    text="",
                    manager=self.ui_manager
                )
                button.slot_index = row * self.grid_cols + col
                button.disable()  # Disabled by default
                self.item_buttons.append(button)
        
        # Item info panel
        self.info_panel = UIPanel(
            relative_rect=pygame.Rect(900, 130, 260, 490),
            starting_height=1,
            manager=self.ui_manager
        )
        
        self.info_name_label = UILabel(
            relative_rect=pygame.Rect(920, 150, 220, 30),
            text="选择一个物品",
            manager=self.ui_manager
        )
        
        self.info_desc_box = pygame_gui.elements.UITextBox(
            html_text="物品描述将显示在这里",
            relative_rect=pygame.Rect(920, 190, 220, 300),
            manager=self.ui_manager
        )
        
        # Action buttons
        self.use_button = UIButton(
            relative_rect=pygame.Rect(920, 510, 100, 40),
            text="使用",
            manager=self.ui_manager
        )
        self.use_button.disable()
        
        self.drop_button = UIButton(
            relative_rect=pygame.Rect(1040, 510, 100, 40),
            text="丢弃",
            manager=self.ui_manager
        )
        self.drop_button.disable()
        
        # Update item display
        self._update_items()
    
    def _update_items(self):
        """Update item grid display."""
        for i, button in enumerate(self.item_buttons):
            if i < len(self.items):
                item = self.items[i]
                # Show item icon and count
                display_text = f"{item['icon']}\n×{item['count']}" if item['count'] > 1 else item['icon']
                button.set_text(display_text)
                button.enable()
            else:
                button.set_text("")
                button.disable()
    
    def _select_item(self, index: int):
        """Select an item and show its info."""
        if index < len(self.items):
            self.selected_item = index
            item = self.items[index]
            
            # Update info panel
            self.info_name_label.set_text(item['name'])
            self.info_desc_box.set_text(
                f"<b>{item['name']}</b><br><br>"
                f"数量: {item['count']}<br><br>"
                f"这是一个 {item['name']}。<br>"
                f"物品详细描述将在此显示。"
            )
            
            # Enable action buttons
            self.use_button.enable()
            self.drop_button.enable()
    
    def _use_item(self):
        """Use the selected item."""
        if self.selected_item is not None and self.selected_item < len(self.items):
            item = self.items[self.selected_item]
            
            # Decrease count
            item['count'] -= 1
            
            # Remove item if count reaches 0
            if item['count'] <= 0:
                self.items.pop(self.selected_item)
                self.selected_item = None
                self.use_button.disable()
                self.drop_button.disable()
                self.info_name_label.set_text("物品已用完")
                self.info_desc_box.set_text("")
            
            self._update_items()
    
    def _drop_item(self):
        """Drop the selected item."""
        if self.selected_item is not None and self.selected_item < len(self.items):
            item = self.items[self.selected_item]
            
            # Remove item
            self.items.pop(self.selected_item)
            self.selected_item = None
            self.use_button.disable()
            self.drop_button.disable()
            self.info_name_label.set_text("物品已丢弃")
            self.info_desc_box.set_text("")
            
            self._update_items()
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            # Close button
            if event.ui_element == self.close_button:
                self.switch_scene(self.previous_scene)
            
            # Use button
            elif event.ui_element == self.use_button:
                self._use_item()
            
            # Drop button
            elif event.ui_element == self.drop_button:
                self._drop_item()
            
            # Item slot buttons
            else:
                for button in self.item_buttons:
                    if event.ui_element == button:
                        self._select_item(button.slot_index)
                        break
    
    def update(self, time_delta: float) -> None:
        """Update scene logic."""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """Render the inventory scene."""
        # Draw background with slight blur effect
        screen.fill((30, 30, 40))
        
        # Draw decorative border
        pygame.draw.rect(
            screen,
            (80, 70, 100),
            pygame.Rect(90, 40, 1100, 620),
            3,
            border_radius=10
        )
