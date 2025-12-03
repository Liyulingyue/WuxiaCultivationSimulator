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
        
        # 背景图片
        self.background_image = None
        self._load_background()
        
        # 当前选中的活动分类
        self.active_category = None
        self.category_buttons = {}
        self.activity_buttons = []
        
        self._create_ui()
    
    def _load_background(self):
        """加载背景图片"""
        if hasattr(self.game, 'config'):
            config_dict = self.game.config.__dict__ if hasattr(self.game.config, '__dict__') else {}
            if 'assets' in config_dict and 'backgrounds' in config_dict['assets']:
                bg_path = config_dict['assets']['backgrounds'].get('cultivation')
                if bg_path:
                    self.background_image = self.game_app.asset_manager.load_image(
                        bg_path,
                        size=(self.game_app.window_width, self.game_app.window_height),
                        create_placeholder=False
                    )
    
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
        date_text = f"第 {self.game.game_year} 年 {self.game.game_month} 月 {self.game.game_day} 日  {self.game.time_period}"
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
                text=f"{self.player.name}",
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
            text=f"{self.game.stamina}/100",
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
            text=f"{self.game.energy}/100",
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
            name_text = f"<font size=5>{self.player.name}</font>"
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
        """根据配置生成属性HTML - 完全配置驱动"""
        if not self.player:
            return "<font face='simhei' size=3>无角色数据</font>"
        
        attrs = self.player.attributes
        html = "<font face='simhei' size=3>"
        
        # 从配置读取属性架构
        schema = self._get_attribute_schema()
        
        for category in schema.get('categories', []):
            # 分类标题
            color = category.get('color', '#D4A574')
            name = category.get('name', '')
            html += f"<font color='{color}' size=4>═══ {name} ═══</font><br>"
            
            # 分类下的属性
            for attr_def in category.get('attributes', []):
                key = attr_def['key']
                display_name = attr_def['name']
                display_type = attr_def.get('display', 'value')
                
                # 获取值
                if display_type == 'current/max':
                    current = attrs.get_attr(key, 0)
                    max_key = f"max_{key}"
                    max_val = attrs.get_attr(max_key, current)
                    html += self._attr_line_simple(display_name, f"{current}/{max_val}")
                else:
                    value = attrs.get_attr(key, None)
                    if value is not None:
                        html += self._attr_line(display_name, value, schema.get('value_colors', {}))
            
            html += "<br>"
        
        html += "</font>"
        return html
    
    def _get_attribute_schema(self):
        """获取属性架构配置"""
        if hasattr(self.game, 'config') and hasattr(self.game.config, 'attribute_schema') and self.game.config.attribute_schema:
            return self.game.config.attribute_schema
        return self._get_default_schema()
    
    def _get_default_schema(self):
        """默认的属性架构（向后兼容）"""
        return {
            'categories': [
                {
                    'name': '基础属性',
                    'color': '#D4A574',
                    'attributes': [
                        {'key': 'hp', 'name': '生命', 'display': 'current/max'},
                        {'key': 'mp', 'name': '内力', 'display': 'current/max'},
                        {'key': 'constitution', 'name': '体质', 'display': 'value'},
                        {'key': 'spirit', 'name': '灵力', 'display': 'value'},
                        {'key': 'comprehension', 'name': '悟性', 'display': 'value'},
                        {'key': 'charm', 'name': '魅力', 'display': 'value'},
                        {'key': 'fortune', 'name': '福缘', 'display': 'value'},
                    ]
                }
            ],
            'value_colors': {
                'thresholds': [
                    {'min': 100, 'color': '#90EE90'},
                    {'min': 80, 'color': '#FFD700'},
                    {'min': 1, 'color': '#FFFFFF'},
                    {'min': 0, 'color': '#808080'}
                ]
            }
        }
    
    def _attr_line(self, name, value, color_config=None):
        """生成属性行（带颜色配置）"""
        if isinstance(value, str):
            value_str = value
            color = "#FFFFFF"
        else:
            value_str = str(value)
            # 根据配置确定颜色
            if color_config and 'thresholds' in color_config:
                color = "#FFFFFF"  # 默认颜色
                for threshold in color_config['thresholds']:
                    if value >= threshold['min']:
                        color = threshold['color']
                        break
            else:
                # 默认颜色逻辑
                if value >= 100:
                    color = "#90EE90"
                elif value >= 80:
                    color = "#FFD700"
                elif value > 0:
                    color = "#FFFFFF"
                else:
                    color = "#808080"
        
        return f"{name}: <font color='{color}'>{value_str}</font><br>"
    
    def _attr_line_simple(self, name, value_str):
        """生成简单属性行（用于current/max显示）"""
        return f"{name}: <font color='#FFFFFF'>{value_str}</font><br>"
    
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
        hint_text = "<font face='simhei' size=5 color='#D4A574'>逍遥谷·练武场</font><br><br>"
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
            text="修行活动",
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
                text=f"{cat_name}",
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
            cost_text = f"恢复{-cost}" if cost < 0 else f"消耗{cost}"
            btn = UIButton(
                relative_rect=pygame.Rect(5, 5 + idx * spacing, 210, btn_height),
                text=f"{act_name} ({cost_text})",
                manager=self.ui_manager,
                container=self.activity_detail_panel
            )
            btn.activity_id = act_id
            btn.activity_name = act_name
            btn.activity_cost = cost
            self.activity_buttons.append(btn)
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
                self.switch_scene('inventory', previous_scene='integrated')
            
            # 下一时段
            elif event.ui_element == self.next_period_btn:
                self._advance_time()
            
            # 保存游戏
            elif event.ui_element == self.save_btn:
                self.switch_scene('load_game', mode='save')
            
            # 分类按钮
            elif hasattr(event.ui_element, 'category_id'):
                cat_id = event.ui_element.category_id
                self.active_category = cat_id
                self._show_category_activities(cat_id)
            
            # 活动按钮
            elif hasattr(event.ui_element, 'activity_id'):
                self._do_activity(event.ui_element)
            
    def _do_activity(self, button):
        """执行活动"""
        cost = button.activity_cost
        
        # 检查体力
        if cost > 0 and self.game.stamina < cost:
            print(f"体力不足,无法进行{button.activity_name}")
            return
        
        # 消耗/恢复
        if cost < 0:
            self.game.stamina = min(100, self.game.stamina - cost)
            self.game.energy = min(100, self.game.energy - cost)
        else:
            self.game.stamina -= cost
            self.game.energy -= cost  # 精力也消耗
        
        # 提升属性并刷新左侧面板
        self._apply_activity_effects(button.activity_id)
        self._refresh_attribute_panel()
        
        # 推进时间
        self._advance_time()
        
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
            current = self.player.attributes.get_attr(attr_name, 0)
            self.player.attributes.set_attr(attr_name, current + gain)
            print(f"  {attr_name} +{gain}")
    
    def _refresh_attribute_panel(self):
        """刷新左侧属性面板"""
        if self.player:
            attr_html = self._generate_full_attribute_html()
            self.attr_textbox.set_text(attr_html)
    
    def _advance_time(self):
        """推进时间"""
        periods = ["清晨", "上午", "午时", "下午", "傍晚", "夜晚"]
        idx = periods.index(self.game.time_period)
        
        if idx < len(periods) - 1:
            self.game.time_period = periods[idx + 1]
        else:
            self.game.time_period = "清晨"
            self.game.game_day += 1
            if self.game.game_day > 30:
                self.game.game_day = 1
                self.game.game_month += 1
            if self.game.game_month > 12:
                self.game.game_month = 1
                self.game.game_year += 1
            
            # 新一天恢复
            self.game.stamina = 100
            self.game.energy = 100
        
        # 更新UI
        date_text = f"第 {self.game.game_year} 年 {self.game.game_month} 月 {self.game.game_day} 日  {self.game.time_period}"
        self.date_label.set_text(date_text)
        self.stamina_value.set_text(f"{self.game.stamina}/100")
        self.energy_value.set_text(f"{self.game.energy}/100")
    
    def update(self, time_delta: float) -> None:
        """更新逻辑"""
        pass
    
    def render(self, screen: pygame.Surface) -> None:
        """渲染场景"""
        # 绘制背景
        if self.background_image:
            screen.blit(self.background_image, (0, 0))
        else:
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
