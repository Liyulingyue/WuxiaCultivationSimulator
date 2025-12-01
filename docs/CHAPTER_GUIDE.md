# 章节化对话配置指南

## 为什么需要章节化?

### 问题场景
假设你有一个完整的剧情线:
- 开场介绍 (5个对话)
- 师父教导 (3个对话)  
- 下山历练 (8个对话)
- 江湖奇遇 (10个对话)

**传统方式**: 需要创建 26 个 JSON 文件! 😱

**章节化方式**: 只需 4 个章节文件! ✨

---

## 章节文件结构

### 基本模板
```json
{
  "chapter_id": "章节唯一ID",
  "chapter_name": "章节显示名称",
  "description": "章节描述(可选)",
  "dialogues": [
    {
      "id": "对话ID",
      "speaker": "说话者",
      "text": "对话内容",
      "auto_next": "下一个对话ID",
      "choices": [...]
    }
  ]
}
```

### 完整示例
```json
{
  "chapter_id": "forest_adventure",
  "chapter_name": "森林探险",
  "description": "主角在森林中遭遇的一系列事件",
  "dialogues": [
    {
      "id": "enter_forest",
      "speaker": "旁白",
      "text": "你走进了幽深的森林,四周静谧无声。",
      "auto_next": "hear_sound"
    },
    {
      "id": "hear_sound",
      "speaker": "旁白",
      "text": "突然,你听到树林深处传来奇怪的声音...",
      "choices": [
        {
          "text": "上前查看",
          "next_dialogue_id": "investigate",
          "effects": {"courage": 5}
        },
        {
          "text": "悄悄离开",
          "next_dialogue_id": "leave_forest",
          "effects": {"caution": 5}
        }
      ]
    },
    {
      "id": "investigate",
      "speaker": "旁白",
      "text": "你小心翼翼地靠近声音来源,发现了...",
      "auto_next": null
    },
    {
      "id": "leave_forest",
      "speaker": "旁白",
      "text": "你决定不冒险,悄悄离开了森林。",
      "auto_next": null
    }
  ]
}
```

---

## 对话类型

### 1. 连续对话 (auto_next)
用于剧情推进,自动跳转到下一个对话。

```json
{
  "id": "scene_1",
  "speaker": "旁白",
  "text": "场景描述...",
  "auto_next": "scene_2"  // 自动进入 scene_2
}
```

### 2. 选择分支 (choices)
玩家做出选择,影响剧情走向。

```json
{
  "id": "decision_point",
  "speaker": "神秘人",
  "text": "你愿意接受我的考验吗?",
  "choices": [
    {
      "text": "我愿意!",
      "next_dialogue_id": "accept_trial",
      "effects": {"courage": 10}
    },
    {
      "text": "让我考虑一下...",
      "next_dialogue_id": "refuse_trial",
      "effects": {"caution": 5}
    }
  ]
}
```

### 3. 结束对话 (null)
对话链的终点。

```json
{
  "id": "ending",
  "speaker": "旁白",
  "text": "故事暂时告一段落...",
  "auto_next": null  // 对话结束
}
```

---

## 效果系统 (effects)

### 属性修改
```json
"effects": {
  "hp": 10,              // 增加生命值
  "mp": -5,              // 减少内力
  "sword": 3,            // 提升剑法
  "relationship_master": 5  // 好感度
}
```

### 任务触发
```json
"effects": {
  "quest_start": "任务ID",
  "quest_complete": "任务ID"
}
```

### 特殊标记
```json
"effects": {
  "start_cultivation": true,  // 进入养成模式
  "unlock_area": "秘境",      // 解锁区域
  "get_item": "神兵"          // 获得物品
}
```

---

## 章节组织建议

### 按剧情阶段
```
chapters/
├── 01_opening.json        # 开场
├── 02_tutorial.json       # 新手教学
├── 03_daily_life.json     # 日常生活
├── 04_first_quest.json    # 第一个任务
├── 05_boss_battle.json    # Boss战
└── 06_ending.json         # 结局
```

### 按NPC分类
```
chapters/
├── master_dialogues.json      # 师父对话集
├── brother_dialogues.json     # 师兄弟对话
├── enemy_dialogues.json       # 敌人对话
└── npc_dialogues.json         # 一般NPC
```

### 按功能分类
```
chapters/
├── story_main.json        # 主线剧情
├── story_side.json        # 支线剧情
├── events_random.json     # 随机事件
└── tutorials.json         # 教程提示
```

---

## 最佳实践

### 1. 命名规范
```json
// ✅ 好的命名
"chapter_id": "forest_adventure_01"
"dialogue_id": "forest_enter"

// ❌ 差的命名
"chapter_id": "ch1"
"dialogue_id": "dlg_001"
```

### 2. 合理的章节大小
- **推荐**: 每章 5-15 个对话
- **最多**: 不超过 30 个对话
- **太大**: 难以管理和维护
- **太小**: 文件过多,失去章节化意义

### 3. 清晰的对话流程
```json
// ✅ 好的流程
intro → event → choice → consequence → ending

// ❌ 混乱的流程
random_1 → choice → random_3 → random_2 → ???
```

### 4. 使用描述字段
```json
{
  "chapter_id": "temple_mystery",
  "chapter_name": "古寺之谜",
  "description": "主角探索废弃古寺,发现隐藏的秘密",  // 有助于后期维护
  "dialogues": [...]
}
```

---

## 迁移指南

### 从旧格式迁移

**步骤1**: 识别相关对话
```
旧文件:
├── opening_1.json
├── opening_2.json
├── opening_3.json
└── opening_4.json
```

**步骤2**: 创建章节文件
```bash
# 在 dialogues/chapters/ 目录创建
opening_chapter.json
```

**步骤3**: 合并内容
```json
{
  "chapter_id": "opening",
  "chapter_name": "开场章节",
  "dialogues": [
    // 复制 opening_1.json 的内容
    // 复制 opening_2.json 的内容
    // ...
  ]
}
```

**步骤4**: 删除旧文件(可选)
保留旧文件作为备份,系统会忽略它们。

---

## 调试技巧

### 检查章节加载
运行游戏时查看控制台:
```
✓ 加载章节: 开场章节
✓ 加载章节: 师父互动
```

### 验证对话链
确保每个 `auto_next` 和 `next_dialogue_id` 指向的对话都存在:
```json
// scene_1 → scene_2 → scene_3
{
  "id": "scene_1",
  "auto_next": "scene_2"  // 确保 scene_2 存在!
}
```

### 测试分支
每个分支都应该有明确的终点:
```json
{
  "choices": [
    {"next_dialogue_id": "path_a"},  // 确保 path_a 有结局
    {"next_dialogue_id": "path_b"}   // 确保 path_b 有结局
  ]
}
```

---

## 常见问题

**Q: 章节文件和独立文件可以混用吗?**  
A: 可以!系统会先加载章节,再加载独立文件。

**Q: 一个对话可以在多个章节中吗?**  
A: 不建议。每个对话ID应该是唯一的。

**Q: 如何在章节间跳转?**  
A: 使用 `next_dialogue_id` 指向其他章节中的对话ID即可。

**Q: 章节的 chapter_id 有什么用?**  
A: 用于日志记录和调试,不影响游戏逻辑。

**Q: 描述字段是必需的吗?**  
A: 不是,但强烈建议添加,方便团队协作和后期维护。

---

## 模板下载

在项目中已包含两个示例章节:
- `opening_chapter.json` - 开场剧情
- `master_interaction.json` - 师父互动

复制这些文件作为模板开始创建你自己的章节!

---

**建议**: 开始新项目时,先规划好剧情结构,然后按章节组织对话,会大大提高开发效率! 📝✨
