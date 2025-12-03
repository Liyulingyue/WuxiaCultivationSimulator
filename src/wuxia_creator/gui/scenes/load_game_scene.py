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
    读取/保存存档界面
    显示可用存档列表,允许玩家选择加载或保存
    """
    
    def __init__(self, game_app, mode='load'):
        """
        Initialize the load/save game scene.
        
        Args:
            game_app: Reference to the main GameApp
            mode: 'load' for loading saves, 'save' for saving game
        """
        super().__init__(game_app)
        
        self.mode = mode  # 'load' or 'save'
        self.save_files = []
        self.selected_save = None
        self.save_buttons = []
        
        # UI Elements
        self._load_save_files()
        self._create_ui()
    
    def _load_save_files(self):
        """加载存档文件列表"""
        save_dir = Path("saves")
        save_dir.mkdir(exist_ok=True)
        
        # 初始化5个槽位
        self.save_slots = []
        for i in range(5):
            self.save_slots.append({
                'slot': i + 1,
                'save_info': None
            })
        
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
                
                # 尝试从文件名解析槽位号
                slot_num = self._get_slot_from_filename(save_file.stem)
                if slot_num and 1 <= slot_num <= 5:
                    self.save_slots[slot_num - 1]['save_info'] = save_info
                
            except Exception as e:
                print(f"读取存档失败 {save_file}: {e}")
    
    def _get_slot_from_filename(self, filename):
        """从文件名解析槽位号"""
        # 假设文件名格式为 save_slot_X 或类似
        if 'slot_' in filename:
            try:
                slot_str = filename.split('slot_')[1].split('_')[0]
                return int(slot_str)
            except:
                pass
        return None
    
    def _create_ui(self):
        """Create load/save game UI elements."""
        # 标题
        title_text = "【保存游戏】" if self.mode == 'save' else "【读取存档】"
        self.title_label = UILabel(
            relative_rect=pygame.Rect(440, 50, 400, 50),
            text=title_text,
            manager=self.ui_manager
        )
        
        # 存档列表面板
        self.list_panel = UIPanel(
            relative_rect=pygame.Rect(100, 120, 1080, 480),
            starting_height=0,
            manager=self.ui_manager
        )
        
        # 显示5个槽位
        y_offset = 140
        for i, slot_data in enumerate(self.save_slots):
            self._create_slot_button(slot_data, i, y_offset)
            y_offset += 90
        
        # 返回按钮
        self.back_button = UIButton(
            relative_rect=pygame.Rect(100, 620, 200, 50),
            text="【返回】",
            manager=self.ui_manager
        )
        
        # 主要操作按钮
        if self.mode == 'save':
            self.save_button = UIButton(
                relative_rect=pygame.Rect(840, 620, 160, 50),
                text="【保存游戏】",
                manager=self.ui_manager
            )
            self.save_button.disable()
            
            # 删除按钮
            self.delete_button = UIButton(
                relative_rect=pygame.Rect(1020, 620, 160, 50),
                text="【删除存档】",
                manager=self.ui_manager
            )
            self.delete_button.disable()
        else:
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
    
    def _create_slot_button(self, slot_data, index, y_pos):
        """创建槽位按钮"""
        slot_num = slot_data['slot']
        save_info = slot_data['save_info']
        
        if save_info:
            # 有存档
            time_str = datetime.fromtimestamp(save_info['timestamp']).strftime('%Y-%m-%d %H:%M:%S')
            info_text = (
                f"{save_info['title']}<br>"
                f"角色: {save_info['player_name']} | 等级: {save_info['player_level']}<br>"
                f"保存时间: {time_str}"
            )
            button_text = f"存档槽位 {slot_num} (有存档)"
        else:
            # 空槽位
            info_text = "空槽位<br>可以保存新游戏"
            button_text = f"存档槽位 {slot_num} (空)"
        
        # 创建按钮
        button = UIButton(
            relative_rect=pygame.Rect(120, y_pos, 1040, 80),
            text=button_text,
            manager=self.ui_manager
        )
        button.slot_data = slot_data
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
            
            elif self.mode == 'save' and event.ui_element == self.save_button:
                # 保存游戏到选中的槽位
                if self.selected_slot:
                    self._save_to_selected_slot()
            
            elif self.mode == 'load' and event.ui_element == self.load_button:
                # 加载选中的存档
                if self.selected_slot and self.selected_slot['save_info']:
                    self._load_selected_save()
            
            elif event.ui_element == self.delete_button:
                # 删除选中的存档
                if self.selected_slot and self.selected_slot['save_info']:
                    self._delete_selected_save()
            
            else:
                # 检查是否点击了槽位按钮
                for button in self.save_buttons:
                    if event.ui_element == button:
                        self.selected_slot = button.slot_data
                        if self.mode == 'save':
                            self.save_button.enable()
                            self.delete_button.enable() if button.slot_data['save_info'] else self.delete_button.disable()
                        else:
                            self.load_button.enable() if button.slot_data['save_info'] else self.load_button.disable()
                            self.delete_button.enable() if button.slot_data['save_info'] else self.delete_button.disable()
                        break
    
    def _load_selected_save(self):
        """加载选中的存档"""
        if not self.selected_slot or not self.selected_slot['save_info']:
            return
        
        try:
            # 加载游戏存档
            from ...core.game import Game
            save_path = self.selected_slot['save_info']['path']
            self.game_app.game = Game.load_from_file(str(save_path))
            self.game = self.game_app.game
            
            print(f"[OK] 已加载存档: {save_path.name}")
            
            # 进入主游戏场景
            self.switch_scene('main')
            
        except Exception as e:
            print(f"[ERROR] 加载存档失败: {e}")
            import traceback
            traceback.print_exc()
    
    def _save_to_selected_slot(self):
        """保存游戏到选中的槽位"""
        if not self.selected_slot:
            return
        
        try:
            save_dir = Path("saves")
            save_dir.mkdir(exist_ok=True)
            
            slot_num = self.selected_slot['slot']
            player_name = self.game.player.name if hasattr(self.game, 'player') and self.game.player else "player"
            save_file = save_dir / f"save_slot_{slot_num}_{player_name}.json"
            
            # 保存游戏
            self.game.save_to_file(str(save_file))
            print(f"[OK] 游戏已保存到槽位 {slot_num}: {save_file.name}")
            
            # 重新加载存档列表
            self._reload_save_slots()
            
        except Exception as e:
            print(f"[ERROR] 保存失败: {e}")
            import traceback
            traceback.print_exc()
    
    def _delete_selected_save(self):
        """删除选中的存档"""
        if not self.selected_slot or not self.selected_slot['save_info']:
            return
        
        try:
            # 删除存档文件
            save_path = self.selected_slot['save_info']['path']
            save_path.unlink()
            print(f"[OK] 已删除存档: {save_path.name}")
            
            # 重新加载存档列表
            self._reload_save_slots()
            
        except Exception as e:
            print(f"[ERROR] 删除存档失败: {e}")
            import traceback
            traceback.print_exc()
    
    def _reload_save_slots(self):
        """重新加载存档槽位"""
        # 清除旧UI
        for button in self.save_buttons:
            button.kill()
        self.save_buttons.clear()
        
        # 重新加载数据
        self._load_save_files()
        
        # 重新创建UI
        y_offset = 140
        for i, slot_data in enumerate(self.save_slots):
            self._create_slot_button(slot_data, i, y_offset)
            y_offset += 90
        
        # 重置选择状态
        self.selected_slot = None
        if self.mode == 'save':
            self.save_button.disable()
            self.delete_button.disable()
        else:
            self.load_button.disable()
            self.delete_button.disable()
    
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
