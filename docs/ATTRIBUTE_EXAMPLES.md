# 属性系统配置示例

本文档展示如何通过配置文件定义不同类型游戏的属性系统。

## 1. 武侠修仙类 (谷月轩传)

适用于传统武侠、修仙题材，强调武功招式和艺能修养:

```json
{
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
          {"key": "sword", "name": "剑法", "display": "value"}
        ]
      },
      {
        "id": "arts",
        "name": "艺能",
        "color": "#D4A574",
        "attributes": [
          {"key": "music", "name": "音律", "display": "value"},
          {"key": "medicine", "name": "医理", "display": "value"}
        ]
      }
    ]
  }
}
```

## 2. 现代都市类

适用于现代背景，强调社交、技能和财富:

```json
{
  "attribute_schema": {
    "categories": [
      {
        "id": "physical",
        "name": "身体素质",
        "color": "#90EE90",
        "attributes": [
          {"key": "health", "name": "健康", "display": "value"},
          {"key": "stamina", "name": "体力", "display": "value"},
          {"key": "fitness", "name": "健身", "display": "value"}
        ]
      },
      {
        "id": "social",
        "name": "社交能力",
        "color": "#FFD700",
        "attributes": [
          {"key": "eloquence", "name": "口才", "display": "value"},
          {"key": "charisma", "name": "魅力", "display": "value"},
          {"key": "networking", "name": "人脉", "display": "value"}
        ]
      },
      {
        "id": "career",
        "name": "职业技能",
        "color": "#87CEEB",
        "attributes": [
          {"key": "coding", "name": "编程", "display": "value"},
          {"key": "design", "name": "设计", "display": "value"},
          {"key": "management", "name": "管理", "display": "value"}
        ]
      },
      {
        "id": "wealth",
        "name": "财富状况",
        "color": "#FFD700",
        "attributes": [
          {"key": "money", "name": "资金", "display": "value"},
          {"key": "investment", "name": "投资", "display": "value"},
          {"key": "property", "name": "资产", "display": "value"}
        ]
      }
    ]
  }
}
```

## 3. 魔法学院类

适用于奇幻魔法题材，强调元素掌控和法术研究:

```json
{
  "attribute_schema": {
    "categories": [
      {
        "id": "basic_magic",
        "name": "基础魔力",
        "color": "#9370DB",
        "attributes": [
          {"key": "mana", "name": "魔力值", "display": "current/max"},
          {"key": "intelligence", "name": "智力", "display": "value"},
          {"key": "willpower", "name": "意志", "display": "value"}
        ]
      },
      {
        "id": "elemental",
        "name": "元素掌控",
        "color": "#FF6347",
        "attributes": [
          {"key": "fire", "name": "火系", "display": "value"},
          {"key": "water", "name": "水系", "display": "value"},
          {"key": "earth", "name": "土系", "display": "value"},
          {"key": "wind", "name": "风系", "display": "value"}
        ]
      },
      {
        "id": "arcane",
        "name": "奥术研究",
        "color": "#4169E1",
        "attributes": [
          {"key": "enchantment", "name": "附魔学", "display": "value"},
          {"key": "alchemy", "name": "炼金术", "display": "value"},
          {"key": "divination", "name": "预言术", "display": "value"}
        ]
      }
    ]
  }
}
```

## 4. 生存类游戏

适用于末日、荒岛求生等题材:

```json
{
  "attribute_schema": {
    "categories": [
      {
        "id": "survival",
        "name": "生存状态",
        "color": "#228B22",
        "attributes": [
          {"key": "hunger", "name": "饥饿度", "display": "current/max"},
          {"key": "thirst", "name": "口渴度", "display": "current/max"},
          {"key": "health", "name": "健康值", "display": "current/max"},
          {"key": "temperature", "name": "体温", "display": "value"}
        ]
      },
      {
        "id": "skills",
        "name": "求生技能",
        "color": "#8B4513",
        "attributes": [
          {"key": "hunting", "name": "狩猎", "display": "value"},
          {"key": "gathering", "name": "采集", "display": "value"},
          {"key": "crafting", "name": "制作", "display": "value"},
          {"key": "building", "name": "建造", "display": "value"}
        ]
      },
      {
        "id": "combat",
        "name": "战斗能力",
        "color": "#DC143C",
        "attributes": [
          {"key": "melee", "name": "近战", "display": "value"},
          {"key": "ranged", "name": "远程", "display": "value"},
          {"key": "stealth", "name": "潜行", "display": "value"}
        ]
      }
    ]
  }
}
```

## 5. 经营模拟类

适用于餐厅、商店等经营模拟:

```json
{
  "attribute_schema": {
    "categories": [
      {
        "id": "business",
        "name": "经营数据",
        "color": "#FFD700",
        "attributes": [
          {"key": "cash", "name": "现金", "display": "value"},
          {"key": "reputation", "name": "声誉", "display": "value"},
          {"key": "customer_satisfaction", "name": "顾客满意度", "display": "value"}
        ]
      },
      {
        "id": "skills",
        "name": "经营技能",
        "color": "#4169E1",
        "attributes": [
          {"key": "cooking", "name": "烹饪", "display": "value"},
          {"key": "service", "name": "服务", "display": "value"},
          {"key": "marketing", "name": "营销", "display": "value"},
          {"key": "accounting", "name": "财务", "display": "value"}
        ]
      },
      {
        "id": "resources",
        "name": "资源管理",
        "color": "#228B22",
        "attributes": [
          {"key": "ingredients", "name": "食材库存", "display": "value"},
          {"key": "equipment", "name": "设备状况", "display": "value"},
          {"key": "staff", "name": "员工数量", "display": "value"}
        ]
      }
    ]
  }
}
```

## 配置说明

### 分类 (categories)
- `id`: 分类唯一标识符
- `name`: 显示名称
- `color`: 分类颜色(十六进制)
- `attributes`: 该分类下的属性列表

### 属性 (attributes)
- `key`: 属性键名(用于代码访问)
- `name`: 显示名称
- `display`: 显示模式
  - `"value"`: 仅显示数值
  - `"current/max"`: 显示当前值/最大值格式

### 颜色阈值 (value_colors)
定义不同数值范围显示的颜色:
```json
{
  "value_colors": {
    "thresholds": [
      {"min": 100, "color": "#90EE90"},  // ≥100: 亮绿色
      {"min": 80, "color": "#FFD700"},   // 80-99: 金色
      {"min": 1, "color": "#FFFFFF"},    // 1-79: 白色
      {"min": 0, "color": "#808080"}     // 0: 灰色
    ]
  }
}
```

## 使用方法

1. 在 `config.json` 中添加 `attribute_schema` 配置
2. 在角色的 `attributes` 中添加对应的属性数值
3. 引擎会自动根据配置渲染UI和处理逻辑

这种设计使同一个游戏引擎可以支持完全不同类型的游戏,只需修改配置文件,无需修改代码。
