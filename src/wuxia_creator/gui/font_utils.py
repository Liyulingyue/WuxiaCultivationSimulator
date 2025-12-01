"""
字体工具模块 - 用于查找和加载中文字体
"""

import pygame
import pygame_gui
import os
import sys
from pathlib import Path
from typing import Optional


def find_chinese_font() -> Optional[str]:
    """
    查找系统中可用的中文字体
    
    Returns:
        字体文件路径,如果找不到返回 None
    """
    # Windows 常见中文字体
    if sys.platform == "win32":
        windows_fonts = Path(os.environ.get("WINDIR", "C:\\Windows")) / "Fonts"
        
        # 按优先级尝试查找字体 (优先 .ttf 格式,pygame-gui 兼容性更好)
        font_names = [
            "simhei.ttf",    # 黑体 (TTF格式,兼容性最好)
            "simkai.ttf",    # 楷体
            "STZHONGS.TTF",  # 华文中宋
            "msyh.ttc",      # 微软雅黑 (TTC格式可能有兼容问题)
            "msyhbd.ttc",    # 微软雅黑 Bold
            "simsun.ttc",    # 宋体
        ]
        
        for font_name in font_names:
            font_path = windows_fonts / font_name
            if font_path.exists():
                return str(font_path)
    
    # macOS 中文字体
    elif sys.platform == "darwin":
        mac_fonts = [
            "/System/Library/Fonts/PingFang.ttc",
            "/System/Library/Fonts/STHeiti Light.ttc",
            "/Library/Fonts/Arial Unicode.ttf",
        ]
        
        for font_path in mac_fonts:
            if Path(font_path).exists():
                return font_path
    
    # Linux 中文字体
    else:
        linux_fonts = [
            "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
            "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
            "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        ]
        
        for font_path in linux_fonts:
            if Path(font_path).exists():
                return font_path
    
    return None


def get_default_font(size: int = 14) -> pygame.font.Font:
    """
    获取默认中文字体
    
    Args:
        size: 字体大小
        
    Returns:
        pygame.font.Font 对象
    """
    chinese_font = find_chinese_font()
    
    if chinese_font:
        try:
            return pygame.font.Font(chinese_font, size)
        except Exception as e:
            print(f"警告: 加载中文字体失败 ({chinese_font}): {e}")
    
    # 回退到系统默认字体
    print("警告: 未找到中文字体,使用系统默认字体")
    return pygame.font.Font(None, size)


# 全局字体缓存
_font_cache = {}


def get_font(size: int = 14, bold: bool = False) -> pygame.font.Font:
    """
    获取字体 (带缓存)
    
    Args:
        size: 字体大小
        bold: 是否粗体
        
    Returns:
        pygame.font.Font 对象
    """
    cache_key = (size, bold)
    
    if cache_key not in _font_cache:
        font = get_default_font(size)
        font.set_bold(bold)
        _font_cache[cache_key] = font
    
    return _font_cache[cache_key]


def render_text(
    text: str,
    size: int = 14,
    color: tuple = (255, 255, 255),
    bold: bool = False,
    antialias: bool = True
) -> pygame.Surface:
    """
    渲染文本为 Surface
    
    Args:
        text: 文本内容
        size: 字体大小
        color: 文本颜色 (R, G, B)
        bold: 是否粗体
        antialias: 是否抗锯齿
        
    Returns:
        渲染后的 Surface
    """
    font = get_font(size, bold)
    return font.render(text, antialias, color)


def preload_fonts_for_pygame_gui():
    """
    为 pygame-gui 预加载字体,避免运行时警告
    """
    font_path = find_chinese_font()
    
    if not font_path:
        print("警告: 未找到中文字体,文字可能显示为方块")
        return
    
    # 预加载常用字号 (扩展更多字号以覆盖所有 UI 元素)
    sizes = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24, 28, 32]
    
    for size in sizes:
        try:
            # 普通字体
            pygame_gui.core.utility.create_resource_path(font_path)
            pygame.font.Font(font_path, size)
            
            # 粗体
            font = pygame.font.Font(font_path, size)
            font.set_bold(True)
        except Exception as e:
            print(f"警告: 预加载字体失败 (size={size}): {e}")
    
    print(f"[OK] 已预加载中文字体: {Path(font_path).name} ({len(sizes)} 种字号)")
