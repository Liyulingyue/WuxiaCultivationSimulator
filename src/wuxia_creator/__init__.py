"""
Wuxia Cultivation Creator - 武侠养成游戏制作框架

一个完全支持 AI 辅助开发的武侠养成游戏框架。
"""

__version__ = "0.1.0"
__author__ = "Liyulingyue"

from .core.game import Game
from .core.character import Character
from .core.event import Event, EventManager
from .models.attributes import Attributes
from .engine.runner import GameRunner
from .engine.gui_runner import GUIGameRunner
from .gui.pygame_runner import PygameGameRunner

__all__ = [
    "Game",
    "Character", 
    "Event",
    "EventManager",
    "Attributes",
    "GameRunner",
    "GUIGameRunner",
    "PygameGameRunner",
]
