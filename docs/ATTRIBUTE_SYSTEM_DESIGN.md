# 配置驱动的属性系统设计

## 问题分析

当前问题：
1. 属性在代码中硬编码（如`getattr(attrs, 'music', 100)`）
2. 属性分类在代码中固定（基本功、招式、技能、艺能、实战）
3. 不同游戏可能有完全不同的属性体系
4. 无法通过配置文件自定义属性显示

## 设计目标

1. **完全配置化**：所有属性都由配置文件定义
2. **灵活分类**：属性分类可自定义
3. **可扩展**：不同游戏可以有不同的属性体系
4. **无默认值**：不在代码中假设任何属性存在

## 新的配置结构

### 1. 游戏级别配置 (`config.json`)

```json
{
  "title": "谷月轩传",
  "attribute_schema": {
    "categories": [
      {
        "id": "basic_stats",
        "name": "基本功",
        "color": "#D4A574",
        "attributes": [
          {"key": "hp", "name": "气血", "display": "current/max"},
          {"key": "mp", "name": "内力", "display": "current/max"},
          {"key": "arm_strength", "name": "臂力", "display": "value"},
          {"key": "leg_strength", "name": "腿功", "display": "value"}
        ]
      },
      {
        "id": "martial_skills",
        "name": "招式",
        "color": "#D4A574",
        "attributes": [
          {"key": "boxing", "name": "拳掌", "display": "value"},
          {"key": "sword", "name": "剑法", "display": "value"},
          {"key": "blade", "name": "刀法", "display": "value"}
        ]
      },
      {
        "id": "arts",
        "name": "技能",
        "color": "#D4A574",
        "attributes": [
          {"key": "music", "name": "音律", "display": "value"},
          {"key": "chess", "name": "棋艺", "display": "value"}
        ]
      }
    ],
    "value_colors": {
      "excellent": {"threshold": 100, "color": "#90EE90"},
      "good": {"threshold": 80, "color": "#FFD700"},
      "normal": {"threshold": 1, "color": "#FFFFFF"},
      "poor": {"threshold": 0, "color": "#808080"}
    }
  }
}
```

### 2. 角色配置 (`player.json`)

```json
{
  "id": "player",
  "name": "谷月轩",
  "attributes": {
    "constitution": 15,
    "spirit": 12,
    "comprehension": 8,
    "charm": 6,
    "fortune": 10,
    "level": 1,
    "exp": 0,
    "hp": 155,
    "mp": 99,
    "arm_strength": 100,
    "leg_strength": 100,
    "boxing": 99,
    "sword": 82,
    "blade": 0,
    "music": 100,
    "chess": 100,
    "medicine": 74,
    "poison": 100
  }
}
```

## 实现方案

### 1. 扩展 `Attributes` 类

```python
@dataclass
class Attributes:
    # 核心五维（必需）
    constitution: int
    spirit: int
    comprehension: int
    charm: int
    fortune: int
    
    # 基础属性
    level: int = 1
    exp: int = 0
    hp: int = -1
    mp: int = -1
    
    # 自定义属性字典 - 存储所有其他属性
    custom_attrs: Dict[str, Any] = field(default_factory=dict)
    
    def get_attr(self, key: str, default=None):
        """获取属性值，支持自定义属性"""
        # 先检查是否是类的直接属性
        if hasattr(self, key):
            return getattr(self, key)
        # 再检查custom_attrs
        return self.custom_attrs.get(key, default)
    
    def set_attr(self, key: str, value: Any):
        """设置属性值"""
        if hasattr(self, key) and key not in ['custom_attrs']:
            setattr(self, key, value)
        else:
            self.custom_attrs[key] = value
```

### 2. 扩展 `GameConfig`

```python
@dataclass
class GameConfig:
    title: str = "无名武侠游戏"
    version: str = "1.0.0"
    # ...
    attribute_schema: Optional[Dict[str, Any]] = None  # 属性系统配置
```

### 3. 修改 `IntegratedCultivationScene`

```python
def _generate_full_attribute_html(self):
    """根据配置生成属性HTML"""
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
            name = attr_def['name']
            display_type = attr_def.get('display', 'value')
            
            # 获取值
            if display_type == 'current/max':
                current = attrs.get_attr(key, 0)
                max_key = f"max_{key}"
                max_val = attrs.get_attr(max_key, current)
                html += self._attr_line(name, f"{current}/{max_val}")
            else:
                value = attrs.get_attr(key, None)
                if value is not None:
                    html += self._attr_line(name, value, schema.get('value_colors', {}))
        
        html += "<br>"
    
    html += "</font>"
    return html

def _get_attribute_schema(self):
    """获取属性架构配置"""
    if hasattr(self.game, 'config') and hasattr(self.game.config, 'attribute_schema'):
        return self.game.config.attribute_schema or {}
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
                ]
            }
        ]
    }
```

## 优势

1. **完全配置驱动**：修改`config.json`即可调整显示的属性
2. **游戏独立性**：不同游戏有完全不同的属性体系
3. **无硬编码**：代码不再假设任何特定属性存在
4. **易于扩展**：添加新属性只需修改配置文件
5. **向后兼容**：提供默认schema，现有游戏仍能运行

## 迁移步骤

1. 扩展 `Attributes` 类支持 `custom_attrs` 和 `get_attr/set_attr`
2. 扩展 `GameConfig` 添加 `attribute_schema`
3. 修改 `IntegratedCultivationScene` 读取配置生成UI
4. 更新 `config.json` 定义属性架构
5. 更新角色JSON文件包含完整属性值
6. 删除所有硬编码的属性假设

## 示例：不同游戏的属性体系

### 现代武侠游戏
```json
"attribute_schema": {
  "categories": [
    {"name": "基本功", "attributes": ["气血", "内力", "臂力"]},
    {"name": "招式", "attributes": ["拳掌", "剑法"]},
    {"name": "艺能", "attributes": ["医理", "毒术"]}
  ]
}
```

### 简化版游戏
```json
"attribute_schema": {
  "categories": [
    {"name": "属性", "attributes": ["生命", "攻击", "防御"]}
  ]
}
```

### 复杂养成游戏
```json
"attribute_schema": {
  "categories": [
    {"name": "战斗", "attributes": ["气血", "内力", "臂力", "腿功"]},
    {"name": "武学", "attributes": ["拳掌", "剑法", "刀法", "暗器"]},
    {"name": "文艺", "attributes": ["音律", "棋艺", "绘画", "书法"]},
    {"name": "生活", "attributes": ["医理", "毒术", "酒艺", "茶艺", "花艺"]},
    {"name": "社交", "attributes": ["魅力", "口才", "名望"]}
  ]
}
```
