import ctypes
import importlib
import json
import math
import os
import random
import sys
import time

import pygame

# Optional external dependencies
try:
    import pyautogui
except ImportError:
    pyautogui = None

try:
    import torch
except Exception:
    torch = None

try:
    cupy = importlib.import_module('cupy')
except Exception:
    cupy = None

try:
    import numba.cuda as numba_cuda
except Exception:
    numba_cuda = None

# GPU backend detection
GPU_BACKEND = None
GPU_DEVICE = None

try:
    if torch is not None and getattr(torch, 'cuda', None) and torch.cuda.is_available():
        GPU_BACKEND = 'torch'
        GPU_DEVICE = torch.device('cuda')
    elif cupy is not None:
        GPU_BACKEND = 'cupy'
    elif numba_cuda is not None and getattr(numba_cuda, 'is_available', lambda: False)():
        GPU_BACKEND = 'numba'
except Exception:
    GPU_BACKEND = None
    GPU_DEVICE = None


def detect_cuda_gpu():
    if torch is not None:
        try:
            if torch.cuda.is_available():
                print('[GPU] 使用 torch.cuda 加速渲染')
                return True
        except Exception:
            pass

    if cupy is not None:
        try:
            if getattr(cupy.cuda.runtime, 'getDeviceCount', lambda: 0)() > 0:
                print('[GPU] 使用 cupy.cuda 加速渲染')
                return True
        except Exception:
            pass

    if numba_cuda is not None:
        try:
            if numba_cuda.is_available():
                print('[GPU] 使用 numba.cuda 加速渲染')
                return True
        except Exception:
            pass

    return False


pygame.init()
try:
    pygame.mixer.init()
except Exception:
    pass

# 音乐播放配置
MUSIC_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '音乐'))
MUSIC_END_EVENT = pygame.USEREVENT + 1
MUSIC_PLAYLIST = []
MUSIC_ENABLED = False
MUSIC_INDEX = 0
MUSIC_VOLUME = 0.14

# 基本画布与缩放
BASE_WIDTH, BASE_HEIGHT = 900, 700
UI_SCALE = 2.0
WIDTH, HEIGHT = int(BASE_WIDTH * UI_SCALE), int(BASE_HEIGHT * UI_SCALE)

# 运行参数
USE_GPU = True
TARGET_FPS = 60
PLAYER_PARTICLE_LIMIT = 180
AI_SEARCH_INTERVAL_MS = 120
AI_RECHECK_INTERVAL_MS = 160
CPU_COUNT = max(1, os.cpu_count() or 1)
CPU_WORKERS = max(2, min(CPU_COUNT - 1, 16))
USE_CPU_PARALLEL = True

GPU_RENDERING = detect_cuda_gpu()
GPU_MODE_LABEL = '模式二' if GPU_RENDERING else '模式一'
DISPLAY_FLAGS = pygame.HWSURFACE | pygame.DOUBLEBUF | pygame.SCALED

# 界面颜色
SKY_BLUE = (135, 206, 235)
OCEAN_BLUE = (70, 130, 180)
SPONGE_YELLOW = (255, 220, 50)
SPONGE_DARK = (230, 195, 30)
HOLE_COLOR = (200, 170, 20)
PANTS_BROWN = (139, 69, 19)
SHIRT_WHITE = (255, 255, 255)
TIE_RED = (200, 50, 50)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
EYE_BLUE = (100, 200, 255)

# 游戏状态
MENU = 0
PLAYING = 1
GAME_OVER = 2
SKIN_SELECT = 3
EASTER_EGG = 4
BG_SELECT = 5
LEVEL_SELECT = 6
LEVEL_INTRO = 7
LEVEL_SUCCESS = 8

# 游戏模式
MODE_ENDLESS = 'endless'
MODE_LEVEL = 'level'

FULLSCREEN = False

WINDOWS_FONT_DIR = os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts')
CHINESE_FONT_FILES = [
    'simsun.ttc',
    'simsunb.ttf',
    'SimsunExtG.ttf',
    'simhei.ttf',
    'msyh.ttf',
    'msyhbd.ttf',
    'msjh.ttc',
    'mingliu.ttc'
]

# 皮肤常量
SKIN_SPONGEBOB = 'spongebob'
SKIN_XIONGDA = 'xiongda'
SKIN_ULTRAMAN = 'ultraman'
SKIN_KUN = 'kun'
SKIN_GODZILLA = 'godzilla'

# 背景常量
BG_DEFAULT = 'default'
BG_BEACH = 'beach'
BG_BAMBOO = 'bamboo'
BG_ICE = 'ice'
BG_MAPLE = 'maple'

# 无尽模式特殊事件
AFRICAN_STAR_CHANCE = 0.02
AFRICAN_STAR_PITY = 100
AFRICAN_HELL_MODE = False
lava_drops = []
endless_platforms_since_star = 0

SEASON_SPRING = 'spring'
SEASON_SUMMER = 'summer'
SEASON_AUTUMN = 'autumn'
SEASON_WINTER = 'winter'
SEASONS = [SEASON_SPRING, SEASON_SUMMER, SEASON_AUTUMN, SEASON_WINTER]
