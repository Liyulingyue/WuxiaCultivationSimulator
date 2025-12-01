"""
融合的养成+属性场景 - 统一的游戏主界面
"""

import pygame
import pygame_gui
from pygame_gui.elements import UIButton, UILabel, UIPanel, UITextBox
from ..scene import Scene


class IntegratedCultivationScene(Scene):
    """
    融合的养成场景
    布局:
    - 左侧: 详细属性面板(可滚动)
    - 中央: 场景画面展示区域
    - 右侧/底部: 可展开的活动分类标签
    - 顶部: 时间、体力、精力信息
    """
    
    def __init__(self, game_app):
        super().__init__(game_app)
        self.player = self.game.player if hasattr(self.game, 'player') else self.game.get_character("player")
        
        # 游戏状态
        self.game_year = 1
        self.game_month = 1
        self.game_day = 1
        self.time_period = "清晨"
        self.stamina = 100
        self.energy = 100
        
        # 当前选中的活动分类
        self.active_category = None
        self.category_buttons = {}
        self.activity_buttons = []
        
        self._create_ui()
    
    def _create_ui(self):
        """创建UI元素"""
        self._create_top_bar()
        self._create_left_attribute_panel()
        self._create_center_scene_area()
        self._create_right_category_panel()
        self._create_bottom_controls()
    
    def _create_top_bar(self):
        """创建顶部信息栏"""
        bar_height = 50
        
        # 背景面板
        self.top_panel = UIPanel(
            relative_rect=pygame.Rect(0, 0, self.game_app.window_width, bar_height),
            manager=self.ui_manager,
            starting_height=1
        )
        
        # 日期时间
        date_text = f"第 {self.game_year} 年 {self.game_month} 月 {self.game_day} 日  {self.time_period}"
        self.date_label = UILabel(
            relative_rect=pygame.Rect(20, 12, 280, 26),
            text=date_text,
            manager=self.ui_manager,
            container=self.top_panel
        )
        
        # 角色名称
        if self.player:
            self.name_label = UILabel(
                relative_rect=pygame.Rect(320, 12, 150, 26),
                text=f"<b>{self.player.name}</b>",
                manager=self.ui_manager,
                container=self.top_panel
            )
        
        # 体力条
        stamina_x = 500
        self.stamina_label = UILabel(
            relative_rect=pygame.Rect(stamina_x, 12, 60, 26),
            text="体力:",
            manager=self.ui_manager,
            container=self.top_panel
        )
        self.stamina_value = UILabel(
            relative_rect=pygame.Rect(stamina_x + 60, 12, 90, 26),
            text=f"{self.stamina}/100",
            manager=self.ui_manager,
            container=self.top_panel
        )
        
        # 精力条
        energy_x = 680
        self.energy_label = UILabel(
            relative_rect=pygame.Rect(energy_x, 12, 60, 26),
            text="精力:",
            manager=self.ui_manager,
            container=self.top_panel
        )
        self.energy_value = UILabel(
            relative_rect=pygame.Rect(energy_x + 60, 12, 90, 26),
            text=f"{self.energy}/100",
            manager=self.ui_manager,
            container=self.top_panel
        )
        
        # 菜单按钮
        self.menu_button = UIButton(
            relative_rect=pygame.Rect(self.game_app.window_width - 140, 8, 120, 34),
            text="【菜单】",
            manager=self.ui_manager,
            container=self.top_panel
        )
    
    def _create_left_attribute_panel(self):
        """创建左侧属性面板 - 完整版"""
        panel_width = 280
        panel_height = self.game_app.window_height - 120
        
        self.attr_panel = UIPanel(
            relative_rect=pygame.Rect(10, 60, panel_width, panel_height),
            manager=self.ui_manager,
            starting_height=1
        )
        
        if self.player:
            # 角色名称和等级(更突出)
            name_text = f"<b><font size=5>{self.player.name}</font></b>"
            self.name_label = UITextBox(
                html_text=name_text,
                relative_rect=pygame.Rect(10, 10, 260, 35),
                manager=self.ui_manager,
                container=self.attr_panel
            )
            
            level_text = f"<font size=4>等级: {self.player.attributes.level}</font>"
            self.level_label = UITextBox(
                html_text=level_text,
                relative_rect=pygame.Rect(10, 50, 260, 30),
                manager=self.ui_manager,
                container=self.attr_panel
            )
            
            # 完整属性详情(可滚动) - 包含所有属性类别
            attr_html = self._generate_full_attribute_html()
            self.attr_textbox = UITextBox(
                html_text=attr_html,
                relative_rect=pygame.Rect(5, 90, 270, panel_height - 100),
                manager=self.ui_manager,
                container=self.attr_panel
            )
    
    def _generate_full_attribute_html(self):
        """生成完整属性HTML - 包含所有类别"""
        if not self.player:
            return "<font face='simhei' size=3>无角色数据</font>"
        
        attrs = self.player.attributes
        html = "<font face='simhei' size=3>"
        
        # 基本功
        html += "<b><font color='#D4A574' size=4>═══ 基本功 ═══</font></b><br>"
        html += self._attr_line("气血", f"{attrs.hp}/{attrs.max_hp}")
        html += self._attr_line("内力", f"{attrs.mp}/{attrs.max_mp}")
        html += self._attr_line("臂力", getattr(attrs, 'arm_strength', 100))
        html += self._attr_line("腿功", getattr(attrs, 'leg_strength', 100))
        html += self._attr_line("御功", getattr(attrs, 'defense', 100))
        html += self._attr_line("轻功", getattr(attrs, 'agility', 100))
        html += self._attr_line("直功", getattr(attrs, 'straight', 100))
        html += "<br>"
        
        # 招式
        html += "<b><font color='#D4A574' size=4>═══ 招式 ═══</font></b><br>"
        html += self._attr_line("拳掌", getattr(attrs, 'boxing', 99))
        html += self._attr_line("指爪", getattr(attrs, 'claw', 0))
        html += self._attr_line("剑法", getattr(attrs, 'sword', 82))
        html += self._attr_line("刀法", getattr(attrs, 'blade', 0))
        html += self._attr_line("奇门", getattr(attrs, 'special', 0))
        html += self._attr_line("暗器", getattr(attrs, 'hidden_weapon', 0))
        html += "<br>"
        
        # 技能
        html += "<b><font color='#D4A574' size=4>═══ 技能 ═══</font></b><br>"
        html += self._attr_line("音律", getattr(attrs, 'music', 100))
        html += self._attr_line("棋艺", getattr(attrs, 'chess', 100))
        html += self._attr_line("绘画", getattr(attrs, 'painting', 100))
        html += self._attr_line("书法", getattr(attrs, 'calligraphy', 100))
        html += "<br>"
        
        # 艺能
        html += "<b><font color='#D4A574' size=4>═══ 艺能 ═══</font></b><br>"
        html += self._attr_line("医理", getattr(attrs, 'medicine', 74))
        html += self._attr_line("毒术", getattr(attrs, 'poison', 100))
        html += self._attr_line("织艺", getattr(attrs, 'weaving', 45))
        html += self._attr_line("酒艺", getattr(attrs, 'wine', 100))
        html += self._attr_line("茶艺", getattr(attrs, 'tea', 100))
        html += self._attr_line("花艺", getattr(attrs, 'flower', 100))
        html += "<br>"
        
        # 实战
        html += "<b><font color='#D4A574' size=4>═══ 实战 ═══</font></b><br>"
        html += self._attr_line("体质", getattr(attrs, 'constitution', 70))
        html += self._attr_line("经验", getattr(attrs, 'exp', 427))
        html += self._attr_line("道德", getattr(attrs, 'morality', 100))
        html += self._attr_line("攻击", getattr(attrs, 'attack', 100))
        html += self._attr_line("防御", getattr(attrs, 'defense', 100))
        
        html += "</font>"
        return html
    
    def _attr_line(self, name, value):
        """生成属性行"""
        if isinstance(value, str):
            value_str = value
            color = "#FFFFFF"
        else:
            value_str = str(value)
            if value >= 100:
                color = "#90EE90"
            elif value >= 80:
                color = "#FFD700"
            elif value > 0:
                color = "#FFFFFF"
            else:
                color = "#808080"
        
        return f"{name}: <font color='{color}'>{value_str}</font><br>"
    
    def _create_center_scene_area(self):
        """创建中央场景展示区域"""
        area_x = 300  # 左侧面板变宽,调整起始位置
        area_y = 60
        area_width = 710  # 相应调整宽度
        area_height = self.game_app.window_height - 120
        
        self.scene_panel = UIPanel(
            relative_rect=pygame.Rect(area_x, area_y, area_width, area_height),
            manager=self.ui_manager,
            starting_height=1
        )
        
        # 场景提示文字 - 居中显示
        hint_text = "<font face='simhei' size=5 color='#D4A574'><b>逍遥谷·练武场</b></font><br><br>"
        hint_text += "<font face='simhei' size=3 color='#E8DCC8'>"
        hint_text += "此区域用于展示场景画面:<br><br>"
        hint_text += "• 场景背景图片<br>"
        hint_text += "• 角色立绘<br>"
        hint_text += "• 活动演示动画<br>"
        hint_text += "• 剧情事件画面<br>"
        hint_text += "• NPC互动界面<br><br>"
        hint_text += "<font color='#FFD700'>未来将添加精美的游戏场景!</font>"
        hint_text += "</font>"
        
        self.scene_hint = UITextBox(
            html_text=hint_text,
            relative_rect=pygame.Rect(150, 180, 410, 240),
            manager=self.ui_manager,
            container=self.scene_panel
        )
    
    def _create_right_category_panel(self):
        """创建右侧活动分类面板"""
        panel_x = 1020
        panel_y = 60
        panel_width = 240
        panel_height = self.game_app.window_height - 120
        
        self.category_panel = UIPanel(
            relative_rect=pygame.Rect(panel_x, panel_y, panel_width, panel_height),
            manager=self.ui_manager,
            starting_height=1
        )
        
        # 标题
        title_label = UILabel(
            relative_rect=pygame.Rect(10, 10, 220, 30),
            text="<b>修行活动</b>",
            manager=self.ui_manager,
            container=self.category_panel
        )
        
        # 活动分类按钮
        categories = [
            ("martial", "武学修炼", "#D4A574"),
            ("arts", "琴棋书画", "#90EE90"),
            ("craft", "医术工艺", "#87CEEB"),
            ("adventure", "外出历练", "#FFD700"),
            ("rest", "休息调养", "#DDA0DD"),
        ]
        
        btn_height = 50
        start_y = 50
        spacing = 60
        
        for idx, (cat_id, cat_name, color) in enumerate(categories):
            btn = UIButton(
                relative_rect=pygame.Rect(10, start_y + idx * spacing, 220, btn_height),
                text=f"<b>{cat_name}</b>",
                manager=self.ui_manager,
                container=self.category_panel
            )
            btn.category_id = cat_id
            self.category_buttons[cat_id] = btn
        
        # 活动详情面板(初始隐藏)
        self.activity_detail_panel = UIPanel(
            relative_rect=pygame.Rect(10, 370, 220, 220),
            manager=self.ui_manager,
            container=self.category_panel,
            starting_height=2
        )
        self.activity_detail_panel.hide()
    
    def _show_category_activities(self, category_id):
        """显示分类下的具体活动"""
        # 清除之前的活动按钮
        for btn in self.activity_buttons:
            btn.kill()
        self.activity_buttons.clear()
        
        # 活动配置
        activities = {
            "martial": [
                ("martial_arm", "臂力修炼", 20),
                ("martial_leg", "腿功修炼", 20),
                ("martial_sword", "剑法练习", 15),
                ("martial_internal", "内功打坐", 25),
            ],
            "arts": [
                ("art_music", "抚琴练习", 15),
                ("art_chess", "棋艺对弈", 15),
                ("art_paint", "绘画临摹", 10),
                ("art_calli", "书法练习", 10),
            ],
            "craft": [
                ("craft_med", "医术研习", 20),
                ("craft_poison", "毒术研习", 20),
                ("craft_weave", "织艺练习", 15),
            ],
            "adventure": [
                ("adv_hunt", "狩猎历练", 30),
                ("adv_explore", "探索秘境", 35),
                ("adv_quest", "接取任务", 25),
            ],
            "rest": [
                ("rest_sleep", "睡眠休息", -50),
                ("rest_meditate", "静坐调息", -30),
            ],
        }
        
        if category_id not in activities:
            self.activity_detail_panel.hide()
            return
        
        # 显示详情面板
        self.activity_detail_panel.show()
        
        # 创建活动按钮
        category_activities = activities[category_id]
        btn_height = 45
        spacing = 50
        
        for idx, (act_id, act_name, cost) in enumerate(category_activities):
            cost_text = f"恢复 {-cost}" if cost < 0 else f"消耗 {cost}"
            btn = UIButton(
                relative_rect=pygame.Rect(5, 5 + idx * spacing, 210, btn_height),
                text=f"{act_name}<br><font size=2>{cost_text}</font>",
                manager=self.ui_manager,
                container=self.activity_detail_panel
            )
            btn.activity_id = act_id
    def _create_bottom_controls(self):
        """创建底部控制按钮"""
        btn_y = self.game_app.window_height - 50
        
        self.inventory_btn = UIButton(
            relative_rect=pygame.Rect(280, btn_y, 150, 40),
            text="【物品背包】",
            manager=self.ui_manager
        )
        
        self.next_period_btn = UIButton(
            relative_rect=pygame.Rect(450, btn_y, 150, 40),
            text="【下一时段】",
            manager=self.ui_manager
        )
        
        self.save_btn = UIButton(
            relative_rect=pygame.Rect(620, btn_y, 150, 40),
            text="【保存游戏】",
            manager=self.ui_manager
        )
        
    def handle_event(self, event: pygame.event.Event) -> None:
        """处理事件"""
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            # 菜单按钮
            if event.ui_element == self.menu_button:
                self.switch_scene('main')
            
            # 背包按钮
            elif event.ui_element == self.inventory_btn:
                self.switch_scene('inventory')
            
            # 下一时段
            elif event.ui_element == self.next_period_btn:
                self._advance_time()
            
            # 保存游戏
            elif event.ui_element == self.save_btn:
                self._save_game()
            
            # 分类按钮
            elif hasattr(event.ui_element, 'category_id'):
                cat_id = event.ui_element.category_id
                self.active_category = cat_id
                self._show_category_activities(cat_id)
            
    def _do_activity(self, button):
        """执行活动"""
        cost = button.activity_cost
        
        # 检查体力
        if cost > 0 and self.stamina < cost:
            print(f"体力不足,无法进行{button.activity_name}")
            return
        
        # 消耗/恢复
        if cost < 0:
            self.stamina = min(100, self.stamina - cost)
            self.energy = min(100, self.energy - cost)
        else:
            self.stamina -= cost
        
        # 更新UI
        self.stamina_value.set_text(f"{self.stamina}/100")
        self.energy_value.set_text(f"{self.energy}/100")
        
        # 提升属性并刷新左侧面板
        self._apply_activity_effects(button.activity_id)
        self._refresh_attribute_panel()
        
        print(f"[OK] 完成活动: {button.activity_name}")
    
    def _apply_activity_effects(self, activity_id):
        """应用活动效果"""
        if not self.player:
            return
        
        # 活动效果映射
        effects_map = {
            "martial_arm": ("arm_strength", 2),
            "martial_leg": ("leg_strength", 2),
            "martial_sword": ("sword", 3),
            "martial_internal": ("mp", 5),
            "art_music": ("music", 2),
            "art_chess": ("chess", 2),
            "art_paint": ("painting", 2),
            "art_calli": ("calligraphy", 2),
            "craft_med": ("medicine", 2),
            "craft_poison": ("poison", 2),
            "craft_weave": ("weaving", 2),
            "adv_hunt": ("exp", 50),
            "adv_explore": ("exp", 60),
            "adv_quest": ("exp", 40),
        }
        
        if activity_id in effects_map:
            attr_name, gain = effects_map[activity_id]
            current = getattr(self.player.attributes, attr_name, 0)
            setattr(self.player.attributes, attr_name, current + gain)
            print(f"  {attr_name} +{gain}")
    
    def _refresh_attribute_panel(self):
        """刷新左侧属性面板"""
        if self.player:
            attr_html = self._generate_full_attribute_html()
            self.attr_textbox.set_text(attr_html)
    
    def _save_game(self):
        """保存游戏"""
        from pathlib import Path
        from datetime import datetime
        
        save_dir = Path("saves")
        save_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        player_name = self.player.name if self.player else "player"
        save_file = save_dir / f"save_{player_name}_{timestamp}.json"
        
        try:
            self.game.save_to_file(str(save_file))
            print(f"[OK] 游戏已保存: {save_file.name}")
        except Exception as e:
            print(f"[ERROR] 保存失败: {e}")
        
        # 消耗/恢复
        if cost < 0:
            self.stamina = min(100, self.stamina - cost)
            self.energy = min(100, self.energy - cost)
        else:
            self.stamina -= cost
        
        # 更新UI
        self.stamina_value.set_text(f"{self.stamina}/100")
        self.energy_value.set_text(f"{self.energy}/100")
        
        # TODO: 提升属性
        print(f"完成活动: {button.activity_name}")
    
    def _advance_time(self):
        """推进时间"""
        periods = ["清晨", "上午", "午时", "下午", "傍晚", "夜晚"]
        idx = periods.index(self.time_period)
        
        if idx < len(periods) - 1:
            self.time_period = periods[idx + 1]
        else:
            self.time_period = "清晨"
            self.game_day += 1
            if self.game_day > 30:
                self.game_day = 1
                self.game_month += 1
            if self.game_month > 12:
                self.game_month = 1
                self.game_year += 1
            
            # 新一天恢复
            self.stamina = 100
            self.energy = 100
        
        # 更新UI
        date_text = f"第 {self.game_year} 年 {self.game_month} 月 {self.game_day} 日  {self.time_period}"
        self.date_label.set_text(date_text)
        self.stamina_value.set_text(f"{self.stamina}/100")
        self.energy_value.set_text(f"{self.energy}/100")
    
    def update(self, time_delta: float) -> None:
        """更新逻辑"""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """渲染场景"""
        # 温暖的背景渐变
        for y in range(self.game_app.window_height):
            ratio = y / self.game_app.window_height
            r = int(50 + ratio * 30)
            g = int(38 + ratio * 22)
            b = int(25 + ratio * 15)
            pygame.draw.line(screen, (r, g, b), (0, y), (self.game_app.window_width, y))
        
        # 装饰边框
        pygame.draw.rect(screen, (139, 115, 85), pygame.Rect(0, 0, self.game_app.window_width, 4))
        pygame.draw.rect(screen, (139, 115, 85), pygame.Rect(0, self.game_app.window_height - 4, self.game_app.window_width, 4))
