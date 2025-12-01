"""
读取存档场景
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UILabel, UIPanel, UITextBox
from ..scene import Scene
from pathlib import Path
import json
from datetime import datetime


class LoadGameScene(Scene):
    """
    读取存档界面
    显示可用存档列表,允许玩家选择加载
    """
    
    def __init__(self, game_app):
        """
        Initialize the load game scene.
        
        Args:
            game_app: Reference to the main GameApp
        """
        super().__init__(game_app)
        
        self.save_files = []
        self.selected_save = None
        self.save_buttons = []
        
        # UI Elements
        self._load_save_files()
        self._create_ui()
    
    def _load_save_files(self):
        """加载存档文件列表"""
        save_dir = Path("saves")
        
        if not save_dir.exists():
            return
        
        for save_file in save_dir.glob("*.json"):
            try:
                with open(save_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # 获取存档信息
                save_info = {
                    'path': save_file,
                    'name': save_file.stem,
                    'title': data.get('config', {}).get('title', '未知游戏'),
                    'timestamp': save_file.stat().st_mtime,
                    'player_name': '未知',
                    'player_level': 1
                }
                
                # 尝试获取玩家信息
                if 'characters' in data:
                    for char_id, char_data in data['characters'].items():
                        if char_id == 'player':
                            save_info['player_name'] = char_data.get('name', '未知')
                            save_info['player_level'] = char_data.get('attributes', {}).get('level', 1)
                            break
                
                self.save_files.append(save_info)
            except Exception as e:
                print(f"读取存档失败 {save_file}: {e}")
        
        # 按时间排序
        self.save_files.sort(key=lambda x: x['timestamp'], reverse=True)
    
    def _create_ui(self):
        """Create load game UI elements."""
        # 标题
        self.title_label = UILabel(
            relative_rect=pygame.Rect(440, 50, 400, 50),
            text="【读取存档】",
            manager=self.ui_manager
        )
        
        # 存档列表面板
        self.list_panel = UIPanel(
            relative_rect=pygame.Rect(100, 120, 1080, 480),
            starting_height=0,
            manager=self.ui_manager
        )
        
        # 创建存档按钮
        if not self.save_files:
            # 没有存档
            self.no_save_label = UILabel(
                relative_rect=pygame.Rect(440, 320, 400, 60),
                text="暂无存档",
                manager=self.ui_manager
            )
        else:
            # 显示存档列表
            y_offset = 140
            for i, save_info in enumerate(self.save_files[:5]):  # 最多显示5个
                self._create_save_button(save_info, i, y_offset)
                y_offset += 90
        
        # 返回按钮
        self.back_button = UIButton(
            relative_rect=pygame.Rect(100, 620, 200, 50),
            text="【返回】",
            manager=self.ui_manager
        )
        
        # 加载按钮
        self.load_button = UIButton(
            relative_rect=pygame.Rect(840, 620, 160, 50),
            text="【加载游戏】",
            manager=self.ui_manager
        )
        self.load_button.disable()
        
        # 删除按钮
        self.delete_button = UIButton(
            relative_rect=pygame.Rect(1020, 620, 160, 50),
            text="【删除存档】",
            manager=self.ui_manager
        )
        self.delete_button.disable()
    
    def _create_save_button(self, save_info, index, y_pos):
        """创建存档按钮"""
        # 格式化时间
        time_str = datetime.fromtimestamp(save_info['timestamp']).strftime('%Y-%m-%d %H:%M:%S')
        
        # 存档信息文本
        info_text = (
            f"<b>{save_info['title']}</b><br>"
            f"角色: {save_info['player_name']} | 等级: {save_info['player_level']}<br>"
            f"保存时间: {time_str}"
        )
        
        # 创建按钮
        button = UIButton(
            relative_rect=pygame.Rect(120, y_pos, 1040, 80),
            text=f"存档 {index + 1}",
            manager=self.ui_manager
        )
        button.save_info = save_info
        self.save_buttons.append(button)
        
        # 创建信息标签
        info_box = UITextBox(
            html_text=info_text,
            relative_rect=pygame.Rect(140, y_pos + 5, 1000, 70),
            manager=self.ui_manager
        )
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle pygame events."""
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.back_button:
                # 返回开始菜单
                self.switch_scene('start')
            
            elif event.ui_element == self.load_button:
                # 加载选中的存档
                if self.selected_save:
                    self._load_selected_save()
            
            elif event.ui_element == self.delete_button:
                # 删除选中的存档
                if self.selected_save:
                    self._delete_selected_save()
            
            else:
                # 检查是否点击了存档按钮
                for button in self.save_buttons:
                    if event.ui_element == button:
                        self.selected_save = button.save_info
                        self.load_button.enable()
                        self.delete_button.enable()
                        break
    
    def _delete_selected_save(self):
        """删除选中的存档"""
        if not self.selected_save:
            return
        
        try:
            # 删除存档文件
            save_path = self.selected_save['path']
            save_path.unlink()
            print(f"[OK] 已删除存档: {self.selected_save['name']}")
            
            # 重新加载存档列表
            self.save_files.clear()
            self.selected_save = None
            
            # 清除旧UI
            for button in self.save_buttons:
                button.kill()
            self.save_buttons.clear()
            
            # 重新加载
            self._load_save_files()
            
            # 重新创建UI
            if not self.save_files:
                # 没有存档了
                self.no_save_label = UILabel(
                    relative_rect=pygame.Rect(440, 320, 400, 60),
                    text="暂无存档",
                    manager=self.ui_manager
                )
                self.load_button.disable()
                self.delete_button.disable()
            else:
                # 显示存档列表
                y_offset = 140
                for i, save_info in enumerate(self.save_files[:5]):
                    self._create_save_button(save_info, i, y_offset)
                    y_offset += 90
                self.load_button.disable()
                self.delete_button.disable()
            
        except Exception as e:
            print(f"[ERROR] 删除存档失败: {e}")
            import traceback
            traceback.print_exc()
    
    def _load_selected_save(self):
        """加载选中的存档"""
        if not self.selected_save:
            return
        
        try:
            # 加载游戏存档
            from ...core.game import Game
            self.game_app.game = Game.load_from_file(str(self.selected_save['path']))
            self.game = self.game_app.game
            
            print(f"[OK] 已加载存档: {self.selected_save['name']}")
            
            # 进入主游戏场景
            self.switch_scene('main')
            
        except Exception as e:
            print(f"[ERROR] 加载存档失败: {e}")
            import traceback
            traceback.print_exc()
    
    def update(self, time_delta: float) -> None:
        """Update scene logic."""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """Render the load game scene."""
        # 绘制背景
        screen.fill((25, 25, 35))
        
        # 绘制装饰边框
        pygame.draw.rect(
            screen,
            (80, 70, 90),
            pygame.Rect(90, 110, 1100, 500),
            3,
            border_radius=10
        )
