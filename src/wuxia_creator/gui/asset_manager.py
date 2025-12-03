"""
图片资源管理器
用于加载、缓存和管理游戏中的图片资源
"""

import pygame
import os
from typing import Dict, Optional, Tuple
from pathlib import Path


class AssetManager:
    """
    图片资源管理器
    负责加载图片、生成占位图片、缓存已加载的资源
    """
    
    def __init__(self, base_path: Optional[str] = None):
        """
        初始化资源管理器
        
        Args:
            base_path: 资源文件的基础路径
        """
        self.base_path = Path(base_path) if base_path else None
        self._cache: Dict[str, pygame.Surface] = {}
        
    def load_image(
        self, 
        image_path: Optional[str], 
        size: Optional[Tuple[int, int]] = None,
        create_placeholder: bool = True,
        placeholder_color: Tuple[int, int, int] = (100, 100, 120)
    ) -> Optional[pygame.Surface]:
        """
        加载图片资源
        
        Args:
            image_path: 图片文件路径（相对于base_path或绝对路径）
            size: 目标尺寸 (width, height)，None表示保持原尺寸
            create_placeholder: 如果图片不存在，是否创建占位图
            placeholder_color: 占位图的颜色
            
        Returns:
            加载的图片Surface，如果失败且create_placeholder=False则返回None
        """
        # 如果没有提供路径，直接生成占位图
        if not image_path:
            if create_placeholder and size:
                return self._create_placeholder(size, placeholder_color)
            return None
        
        # 生成缓存键
        cache_key = f"{image_path}_{size}"
        
        # 检查缓存
        if cache_key in self._cache:
            return self._cache[cache_key]
        
        # 构建完整路径
        full_path = self._resolve_path(image_path)
        
        # 尝试加载图片
        try:
            if full_path and os.path.exists(full_path):
                surface = pygame.image.load(full_path).convert_alpha()
                
                # 调整大小
                if size:
                    surface = pygame.transform.scale(surface, size)
                
                # 缓存
                self._cache[cache_key] = surface
                return surface
            else:
                # 文件不存在
                print(f"图片文件不存在: {image_path}")
                if create_placeholder and size:
                    placeholder = self._create_placeholder(size, placeholder_color)
                    self._cache[cache_key] = placeholder
                    return placeholder
                return None
                
        except Exception as e:
            print(f"加载图片失败 {image_path}: {e}")
            if create_placeholder and size:
                placeholder = self._create_placeholder(size, placeholder_color)
                self._cache[cache_key] = placeholder
                return placeholder
            return None
    
    def _resolve_path(self, image_path: str) -> Optional[str]:
        """
        解析图片路径
        
        Args:
            image_path: 图片路径
            
        Returns:
            完整的文件路径
        """
        # 如果是绝对路径
        if os.path.isabs(image_path):
            return image_path
        
        # 如果有base_path，拼接路径
        if self.base_path:
            return str(self.base_path / image_path)
        
        return image_path
    
    def _create_placeholder(
        self, 
        size: Tuple[int, int], 
        color: Tuple[int, int, int] = (100, 100, 120),
        add_text: bool = True
    ) -> pygame.Surface:
        """
        创建占位图片
        
        Args:
            size: 图片尺寸 (width, height)
            color: 背景颜色
            add_text: 是否添加文字提示
            
        Returns:
            占位图片Surface
        """
        surface = pygame.Surface(size, pygame.SRCALPHA)
        
        # 填充背景色
        surface.fill(color)
        
        # 绘制边框
        pygame.draw.rect(surface, (80, 80, 100), surface.get_rect(), 3)
        
        # 绘制对角线
        width, height = size
        pygame.draw.line(surface, (80, 80, 100), (0, 0), (width, height), 2)
        pygame.draw.line(surface, (80, 80, 100), (width, 0), (0, height), 2)
        
        # 添加文字提示
        if add_text:
            try:
                font = pygame.font.Font(None, min(36, height // 4))
                text = font.render("No Image", True, (200, 200, 200))
                text_rect = text.get_rect(center=(width // 2, height // 2))
                surface.blit(text, text_rect)
            except:
                pass
        
        return surface
    
    def load_character_portrait(
        self, 
        character_id: str,
        character_config: Optional[Dict] = None,
        size: Tuple[int, int] = (200, 280)
    ) -> pygame.Surface:
        """
        加载角色立绘
        
        Args:
            character_id: 角色ID
            character_config: 角色配置字典（可能包含portrait字段）
            size: 目标尺寸
            
        Returns:
            角色立绘Surface
        """
        # 尝试从配置获取立绘路径
        portrait_path = None
        if character_config and 'portrait' in character_config:
            portrait_path = character_config['portrait']
        elif character_config and 'assets' in character_config and 'portrait' in character_config['assets']:
            portrait_path = character_config['assets']['portrait']
        
        # 如果没有配置，尝试默认路径
        if not portrait_path:
            portrait_path = f"characters/{character_id}.png"
        
        return self.load_image(portrait_path, size=size, create_placeholder=True)
    
    def load_background(
        self, 
        background_id: str,
        background_config: Optional[Dict] = None,
        size: Optional[Tuple[int, int]] = None
    ) -> Optional[pygame.Surface]:
        """
        加载背景图片
        
        Args:
            background_id: 背景ID
            background_config: 背景配置字典
            size: 目标尺寸，None表示保持原尺寸
            
        Returns:
            背景图片Surface
        """
        # 尝试从配置获取背景路径
        bg_path = None
        if background_config and 'path' in background_config:
            bg_path = background_config['path']
        elif background_config and 'background' in background_config:
            bg_path = background_config['background']
        
        # 如果没有配置，尝试默认路径
        if not bg_path:
            bg_path = f"backgrounds/{background_id}.png"
        
        # 背景不存在时返回None，由场景自行处理
        return self.load_image(bg_path, size=size, create_placeholder=False)
    
    def clear_cache(self):
        """清除所有缓存的图片"""
        self._cache.clear()
    
    def preload_assets(self, asset_list: list):
        """
        预加载资源列表
        
        Args:
            asset_list: 资源路径列表
        """
        for asset_path in asset_list:
            self.load_image(asset_path)
