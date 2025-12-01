"""
自动生成支持中文的 pygame-gui 主题配置
"""

import json
from pathlib import Path
from .font_utils import find_chinese_font


def generate_theme_with_font():
    """生成包含中文字体路径的主题配置"""
    
    # 查找中文字体
    font_path = find_chinese_font()
    
    if not font_path:
        print("警告: 未找到中文字体,主题将使用默认字体")
        font_path = ""
    else:
        print(f"找到中文字体: {font_path}")
    
    theme = {
        "defaults": {
            "colours": {
                "normal_bg": "#25292e",
                "hovered_bg": "#35393e",
                "disabled_bg": "#25292e",
                "selected_bg": "#193754",
                "dark_bg": "#15191e",
                "normal_text": "#c5cbd8",
                "hovered_text": "#FFFFFF",
                "selected_text": "#FFFFFF",
                "disabled_text": "#6d736f",
                "link_text": "#0000EE",
                "link_hover": "#2020FF",
                "link_selected": "#551A8B",
                "text_shadow": "#777777",
                "normal_border": "#DDDDDD",
                "hovered_border": "#B0B0B0",
                "disabled_border": "#808080",
                "selected_border": "#8866AA",
                "active_border": "#8866AA",
                "filled_bar": "#f4251b",
                "unfilled_bar": "#CCCCCC"
            },
            "font": {
                "name": "chinese_font",
                "size": "14",
                "bold": "0",
                "italic": "0"
            },
            "misc": {
                "shape_corner_radius": "2",
                "border_width": "1",
                "shadow_width": "2"
            }
        },
        "button": {
            "font": {
                "name": "chinese_font",
                "size": "16",
                "bold": "1"
            }
        },
        "text_box": {
            "font": {
                "name": "chinese_font",
                "size": "14"
            }
        },
        "label": {
            "font": {
                "name": "chinese_font",
                "size": "14",
                "bold": "1"
            }
        }
    }
    
    # 如果找到了字体路径,添加到配置中
    if font_path:
        # 添加字体路径到各个配置项
        for key in ["defaults", "button", "text_box", "label"]:
            if "font" in theme[key]:
                theme[key]["font"]["regular_path"] = font_path
                theme[key]["font"]["bold_path"] = font_path
    
    return theme


def save_theme(output_path: Path = None):
    """保存主题配置到文件"""
    if output_path is None:
        output_path = Path(__file__).parent / "theme.json"
    
    theme = generate_theme_with_font()
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(theme, f, indent=2, ensure_ascii=False)
    
    print(f"主题配置已保存到: {output_path}")


if __name__ == "__main__":
    save_theme()
