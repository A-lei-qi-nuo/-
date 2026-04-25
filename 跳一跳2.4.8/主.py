import pygame
import sys
import random
import math
import subprocess
import time
import ctypes
import os
import json
import importlib
import concurrent.futures

# ========== 1. 依赖与初始化 ==========
# 游戏、系统与第三方库导入；窗口、分辨率、颜色、状态常量初始化

# 可选模块：pyautogui 仅用于模拟关机流程，不应阻塞程序启动
try:
    import pyautogui
except ImportError:
    pyautogui = None
# 尝试按 ocr_server.py 的可选依赖导入方式加载 GPU 加速库（优先 torch）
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

# 简单选择可用的 GPU 后端（用于数值计算加速）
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

# 初始化
pygame.init()
try:
    pygame.mixer.init()
except Exception:
    pass

# 音乐播放配置
MUSIC_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), '音乐'))
MUSIC_END_EVENT = pygame.USEREVENT + 1
MUSIC_PLAYLIST = []
MUSIC_ENABLED = False
MUSIC_INDEX = 0
MUSIC_VOLUME = 0.14

# 设计分辨率（基准）
BASE_WIDTH, BASE_HEIGHT = 900, 700
# 界面缩放倍数（1.0=原始，2.0=两倍），启动时窗口大小按缩放倍数设置
UI_SCALE = 2.0
# 启动时使用窗口模式（恢复为非全屏）
WIDTH, HEIGHT = int(BASE_WIDTH * UI_SCALE), int(BASE_HEIGHT * UI_SCALE)

# 运行时配置
USE_GPU = True  # 运行时开关：是否尝试使用 GPU 加速（优先 torch.cuda）
TARGET_FPS = 60  # 稳定帧率，避免过高帧率带来额外负载
PLAYER_PARTICLE_LIMIT = 180  # 单个玩家粒子上限，防止过多粒子占用 CPU
AI_SEARCH_INTERVAL_MS = 120  # AI 规划计算间隔
AI_RECHECK_INTERVAL_MS = 160  # AI 充能期间重新评估间隔
CPU_COUNT = max(1, os.cpu_count() or 1)
CPU_WORKERS = max(2, min(CPU_COUNT - 1, 16))  # 24核机器时使用最多 16 个 worker
USE_CPU_PARALLEL = True

# GPU 检测：如果环境中有 CUDA 库，则启用硬件加速渲染模式
# 这只是一个“能否使用 GPU 的探测”，实际渲染仍由 pygame 的硬件表面加速驱动。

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

GPU_RENDERING = detect_cuda_gpu()
GPU_MODE_LABEL = "模式二" if GPU_RENDERING else "模式一"
# 尝试使用硬件表面和双缓冲；若当前系统不支持硬件渲染，则 fallback 到缩放窗口。
DISPLAY_FLAGS = pygame.HWSURFACE | pygame.DOUBLEBUF | pygame.SCALED


def _make_target_info(target):
    """提取目标平台的纯数值信息，便于进程池并行计算。"""
    target_info = {
        'x': float(getattr(target, 'x', 0.0)),
        'y': float(getattr(target, 'y', 0.0)),
        'width': float(getattr(target, 'width', 0.0)),
        'is_moving': getattr(target.__class__, '__name__', '') == 'MovingPlatform',
        'start_x': float(getattr(target, 'start_x', getattr(target, 'x', 0.0))),
        'move_range': float(getattr(target, 'move_range', 0.0)),
        'speed': float(getattr(target, 'speed', 0.0)),
        'direction': int(getattr(target, 'direction', 1)),
    }
    return target_info


def _cpu_simulate_jump(start_x, start_y, vx, vy, target_info, force_static=False, delay_steps=0, gravity=0.42, ui_scale=1.0):
    x = float(start_x)
    y = float(start_y)
    target_y = float(target_info.get('y', 0.0))

    if target_info.get('is_moving', False) and not force_static:
        t_x = float(target_info.get('x', 0.0))
        t_dir = int(target_info.get('direction', 1))
        t_start_x = float(target_info.get('start_x', t_x))
        t_range = float(target_info.get('move_range', 0.0))
        t_speed = float(target_info.get('speed', 0.0))
    else:
        t_x = float(target_info.get('x', 0.0))
        t_dir = 0
        t_start_x = float(target_info.get('x', 0.0))
        t_range = 0.0
        t_speed = 0.0

    if delay_steps and target_info.get('is_moving', False) and not force_static:
        for _ in range(delay_steps):
            t_x += t_speed * t_dir
            if t_x > t_start_x + t_range:
                t_x = t_start_x + t_range
                t_dir = -1
            elif t_x < t_start_x - t_range:
                t_x = t_start_x - t_range
                t_dir = 1

    for _ in range(500):
        vy += gravity
        x += vx
        y += vy

        if not force_static and target_info.get('is_moving', False):
            t_x += t_speed * t_dir
            if t_x > t_start_x + t_range:
                t_x = t_start_x + t_range
                t_dir = -1
            elif t_x < t_start_x - t_range:
                t_x = t_start_x - t_range
                t_dir = 1

        if vy > 0 and y >= target_y:
            return x, t_x + target_info.get('width', 0.0) / 2.0, None

    return x, t_x + target_info.get('width', 0.0) / 2.0, None


def _cpu_evaluate_jump_candidate(args):
    (start_x, start_y, power, angle, target_info, start_platform_speed, ui_scale, gravity, is_moving) = args
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    sim_vx = power * cos_a * ui_scale
    sim_vy = power * sin_a * ui_scale
    jump_power = (power - 10.0) * 100.0 / 18.0
    charge_ms = jump_power * 12.0
    delay_steps = int(charge_ms * 60.0 / 1000.0 + 0.5)
    release_start_x = start_x + start_platform_speed * delay_steps
    land_x, predicted_center, _ = _cpu_simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target_info,
                                                    force_static=not is_moving, delay_steps=delay_steps,
                                                    gravity=gravity, ui_scale=ui_scale)
    return abs(land_x - predicted_center), power, angle


def _make_cpu_executor():
    return concurrent.futures.ProcessPoolExecutor(max_workers=CPU_WORKERS)


def init_music_playlist():
    global MUSIC_PLAYLIST, MUSIC_INDEX
    MUSIC_PLAYLIST = []
    MUSIC_INDEX = 0
    try:
        if os.path.isdir(MUSIC_FOLDER):
            for filename in os.listdir(MUSIC_FOLDER):
                if filename.lower().endswith('.mp3'):
                    MUSIC_PLAYLIST.append(os.path.join(MUSIC_FOLDER, filename))
            MUSIC_PLAYLIST.sort()
    except Exception:
        MUSIC_PLAYLIST = []


def play_music_track(index):
    global MUSIC_INDEX
    if not MUSIC_PLAYLIST:
        return
    try:
        MUSIC_INDEX = index % len(MUSIC_PLAYLIST)
        pygame.mixer.music.load(MUSIC_PLAYLIST[MUSIC_INDEX])
        pygame.mixer.music.set_volume(0.25)
        pygame.mixer.music.play()
        pygame.mixer.music.set_endevent(MUSIC_END_EVENT)
    except Exception:
        pass


def play_next_music():
    if not MUSIC_PLAYLIST:
        return
    try:
        next_index = (MUSIC_INDEX + 1) % len(MUSIC_PLAYLIST)
        play_music_track(next_index)
    except Exception:
        pass


def toggle_music():
    global MUSIC_ENABLED
    if not MUSIC_PLAYLIST:
        return
    try:
        if MUSIC_ENABLED:
            pygame.mixer.music.stop()
            MUSIC_ENABLED = False
        else:
            if not pygame.mixer.get_init():
                try:
                    pygame.mixer.init()
                except Exception:
                    pass
            play_music_track(MUSIC_INDEX)
            MUSIC_ENABLED = True
    except Exception:
        MUSIC_ENABLED = False

try:
    screen = pygame.display.set_mode((WIDTH, HEIGHT), DISPLAY_FLAGS)
except Exception:
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)

pygame.display.set_caption("SpongeBob Jump")
init_music_playlist()
clock = pygame.time.Clock()

# 海绵宝宝配色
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
SKIN_SELECT = 3  # 皮肤选择界面
EASTER_EGG = 4  # 彩蛋界面
BG_SELECT = 5  # 背景选择界面
LEVEL_SELECT = 6  # 关卡选择界面
LEVEL_INTRO = 7  # 关卡准备界面
LEVEL_SUCCESS = 8  # 关卡挑战成功
COLLECTION = 9  # 收藏室界面
ENDLESS_DIFFICULTY = 10  # 无尽模式难度选择界面

# 游戏模式
MODE_ENDLESS = 'endless'
MODE_LEVEL = 'level'

# 添加全屏切换功能
FULLSCREEN = False  # 全局变量，记录当前是否为全屏模式（默认窗口模式）

# 常用中文字体优先列表（Windows 系统字体文件）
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

# ========== 2. 通用工具函数 ==========
# 缩放字体、UI 缩放转换、全屏切换、系统状态检测等通用函数

def find_chinese_font_path():
    try:
        if os.path.isdir(WINDOWS_FONT_DIR):
            for filename in CHINESE_FONT_FILES:
                path = os.path.join(WINDOWS_FONT_DIR, filename)
                if os.path.isfile(path):
                    return path
    except Exception:
        pass
    return None

FONT_CACHE = {}
CHINESE_FONT_PATH = None


def scaled_font(size):
    font_size = max(8, int(size * UI_SCALE))
    if font_size in FONT_CACHE:
        return FONT_CACHE[font_size]

    global CHINESE_FONT_PATH
    try:
        if CHINESE_FONT_PATH is None:
            CHINESE_FONT_PATH = find_chinese_font_path()
        if CHINESE_FONT_PATH:
            font = pygame.font.Font(CHINESE_FONT_PATH, font_size)
        else:
            font = pygame.font.Font(None, font_size)
    except Exception:
        try:
            font = pygame.font.SysFont(None, font_size)
        except Exception:
            font = pygame.font.Font(None, font_size)

    FONT_CACHE[font_size] = font
    return font


def save_ai_config(path, enabled, sensitivity):
    try:
        cfg = {'ai_enabled': bool(enabled), 'dynamic_sensitivity': float(sensitivity)}
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(cfg, f)
    except Exception:
        pass


def s(n):
    return int(n * UI_SCALE)


def toggle_fullscreen():
    global FULLSCREEN, screen, WIDTH, HEIGHT
    if FULLSCREEN:
        # 退出全屏，恢复基准窗口大小
        WIDTH, HEIGHT = int(BASE_WIDTH * UI_SCALE), int(BASE_HEIGHT * UI_SCALE)
        try:
            screen = pygame.display.set_mode((WIDTH, HEIGHT), DISPLAY_FLAGS)
        except Exception:
            screen = pygame.display.set_mode((WIDTH, HEIGHT))
    else:
        # 进入全屏模式
        info = pygame.display.Info()
        WIDTH, HEIGHT = info.current_w, info.current_h
        flags = pygame.FULLSCREEN | DISPLAY_FLAGS if GPU_RENDERING else pygame.FULLSCREEN | pygame.SCALED
        try:
            screen = pygame.display.set_mode((WIDTH, HEIGHT), flags)
        except Exception:
            screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
    FULLSCREEN = not FULLSCREEN

# ========== 3. UI 按钮组件 ==========
# 通用按钮类，支持缩放、hover、点击检测和高亮效果

# 按钮类
class Button:
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=(255, 255, 255)):
        self.original_rect = pygame.Rect(x, y, width, height)  # 保存初始尺寸
        self.rect = self.original_rect.copy()
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.hovered = False

    def draw(self, surface, font):
        color = self.hover_color if self.hovered else self.color
        if self.hovered:
            glow = pygame.Surface((self.rect.w + 14, self.rect.h + 14), pygame.SRCALPHA)
            pygame.draw.rect(glow, (255, 255, 180, 80), (0, 0, glow.get_width(), glow.get_height()), border_radius=14)
            surface.blit(glow, (self.rect.x - 7, self.rect.y - 7))
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (50, 50, 50), self.rect, border_radius=10, width=2)
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def update(self, mouse_pos, scale_x=1.0, scale_y=1.0):
        # 动态调整按钮位置和大小（向后兼容：默认缩放为1.0）
        self.rect = pygame.Rect(
            int(self.original_rect.x * scale_x),
            int(self.original_rect.y * scale_y),
            int(self.original_rect.width * scale_x),
            int(self.original_rect.height * scale_y),
        )
        self.hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, event):
        """安全的点击检测：处理缺失属性并只对左键点击返回 True。"""
        try:
            if not hasattr(event, 'type'):
                return False
            if event.type != pygame.MOUSEBUTTONDOWN:
                return False
            # 仅响应左键（1）点击
            if hasattr(event, 'button') and event.button != 1:
                return False
            if not hasattr(event, 'pos'):
                return False

            # 首选使用当前 rect（已按缩放更新）检测
            try:
                if self.rect.collidepoint(event.pos):
                    return True
            except Exception:
                pass

            # 后备：将屏幕坐标映射回基准坐标再检测 original_rect（处理 DPI/窗口缩放差异）
            try:
                surf = pygame.display.get_surface()
                if surf:
                    sw, sh = surf.get_size()
                    # 使用全局基准尺寸进行反算
                    scale_x = float(sw) / float(BASE_WIDTH) if BASE_WIDTH else 1.0
                    scale_y = float(sh) / float(BASE_HEIGHT) if BASE_HEIGHT else 1.0
                    ox = int(event.pos[0] / (scale_x or 1.0))
                    oy = int(event.pos[1] / (scale_y or 1.0))
                    return self.original_rect.collidepoint((ox, oy))
            except Exception:
                pass

            return False
        except Exception:
            return False

# 检查Caps Lock状态的函数（使用Windows API）
def is_caps_lock_on():
    return ctypes.windll.user32.GetKeyState(0x14) & 0x0001 != 0

def shutdown_main():
    if pyautogui is None:
        print("pyautogui 模块未安装，无法执行模拟按键操作。")
        return False

    try:
        # 模拟按下Win+X键
        pyautogui.hotkey('winleft', 'x')
        time.sleep(0.5)  # 等待菜单弹出
        
        # 检查Caps Lock状态，若关闭则打开
        if not is_caps_lock_on():
            print("Caps Lock当前关闭，正在打开...")
            pyautogui.press('capslock')
            time.sleep(0.2)  # 确保状态切换
        else:
            print("Caps Lock已经打开")
        
        # 模拟按下U键两次
        print("正在模拟按下U键两次...")
        for _ in range(2):
            pyautogui.press('u')
            time.sleep(0.1)  # 按键间短暂延迟
        
        print("操作完成！")
        return True
        
    except Exception as e:
        print(f"出现错误: {e}")
        print("提示：请确保以管理员身份运行此程序")
        return False


# ========== 4. AI 控制模块 ==========
# 负责跳跃轨迹预测、目标选择、移动平台补偿和AI自动蓄力释放
class AIController:
    def __init__(self):
        self.enabled = False
        self.is_charging = False
        self.charge_start_time = 0
        self.target_charge_end = 0
        self.debug_info = ""
        self.gravity = 0.42 * UI_SCALE
        # 动态平台灵敏度（越大越激进/提前），用于移动平台补偿
        self.dynamic_sensitivity = 1.0
        # 当前选定的蓄力/角度（用于蓄力期间的重评估）
        self.selected_power = None
        self.selected_angle = None
        self.selected_target = None
        self.last_search_time = 0
        self.last_recheck_time = 0
        self.cpu_executor = None

    def _get_cpu_executor(self):
        if self.cpu_executor is None:
            try:
                self.cpu_executor = _make_cpu_executor()
            except Exception:
                self.cpu_executor = None
        return self.cpu_executor

    def simulate_jump(self, start_x, start_y, vx, vy, target, force_static=False, delay_steps=0):
        # 优先在可用 GPU 上运行静态目标的矢量化仿真，其余或发生异常时回退到 CPU 的逐步仿真。
        if GPU_RENDERING and torch is not None:
            try:
                if not isinstance(target, MovingPlatform) or force_static:
                    return self._simulate_jump_gpu(start_x, start_y, vx, vy, target, force_static, delay_steps)
            except Exception:
                pass
        return self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static, delay_steps)

    def _simulate_jump_cpu(self, start_x, start_y, vx, vy, target, force_static=False, delay_steps=0):
        x = float(start_x)
        y = float(start_y)
        target_y = float(target.y)

        # 移动平台预测参数（只在需要时启用）
        if isinstance(target, MovingPlatform) and not force_static:
            t_x = float(target.x)
            t_dir = int(target.direction)
            t_start_x = float(target.start_x)
            t_range = float(target.move_range)
            t_speed = float(target.speed)
        else:
            t_x = float(target.x)
            t_dir = 0
            t_start_x = float(target.x)
            t_range = 0.0
            t_speed = 0.0

        # 在释放前的延迟期间，仅预测平台的位置（玩家随坐骑移动由调用方通过 start_x 调整）
        if delay_steps and isinstance(target, MovingPlatform) and not force_static:
            for _ in range(delay_steps):
                t_x += t_speed * t_dir
                if t_x > t_start_x + t_range:
                    t_x = t_start_x + t_range
                    t_dir = -1
                elif t_x < t_start_x - t_range:
                    t_x = t_start_x - t_range
                    t_dir = 1

        # 使用固定步进的离散仿真（与游戏帧同步的近似）
        steps = 0
        for _ in range(500):
            steps += 1
            vy += self.gravity
            x += vx
            y += vy

            # 预测移动平台位置（飞行期间）
            if not force_static and isinstance(target, MovingPlatform):
                t_x += t_speed * t_dir
                if t_x > t_start_x + t_range:
                    t_x = t_start_x + t_range
                    t_dir = -1
                elif t_x < t_start_x - t_range:
                    t_x = t_start_x - t_range
                    t_dir = 1

            # 当垂直速度向下并穿过平台高度时视为着陆
            if vy > 0 and y >= target_y:
                target_center = t_x + target.width / 2
                return x, target_center, steps

        # 超出步数限制，返回预测的最后位置
        return x, t_x + target.width / 2, steps

    def _simulate_jump_gpu(self, start_x, start_y, vx, vy, target, force_static=False, delay_steps=0):
        """使用 torch 在 GPU 上并行计算静态目标的轨迹（向量化求解）。"""
        if torch is None or not getattr(torch, 'cuda', None) or not torch.cuda.is_available():
            return self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static, delay_steps)
        try:
            if GPU_DEVICE is None:
                device = torch.device('cuda')
            else:
                device = GPU_DEVICE
            n_max = 500
            # 构建步数向量 1..n_max
            n = torch.arange(1, n_max + 1, device=device, dtype=torch.float32)
            vy0 = torch.tensor(float(vy), device=device, dtype=torch.float32)
            vx_t = torch.tensor(float(vx), device=device, dtype=torch.float32)
            start_x_t = torch.tensor(float(start_x), device=device, dtype=torch.float32)
            start_y_t = torch.tensor(float(start_y), device=device, dtype=torch.float32)
            g_t = torch.tensor(float(self.gravity), device=device, dtype=torch.float32)

            # 解析表达式：vy_n = vy0 + n * g ; y_n = start_y + n*vy0 + g * n*(n+1)/2 ; x_n = start_x + n*vx
            vy_n = vy0 + n * g_t
            y_n = start_y_t + n * vy0 + g_t * n * (n + 1) / 2.0
            x_n = start_x_t + n * vx_t

            target_y = torch.tensor(float(target.y), device=device, dtype=torch.float32)
            cond = (vy_n > 0) & (y_n >= target_y)
            idx = torch.nonzero(cond, as_tuple=False)
            if idx.numel() == 0:
                # 未找到着陆点，返回最后位置
                land_x = float(x_n[-1].item())
                pred_center = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
                steps = int(n_max)
                return land_x, pred_center, steps
            first = int(idx[0].item())
            land_x = float(x_n[first].item())
            pred_center = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
            steps = first + 1
            return land_x, pred_center, steps
        except Exception:
            return self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static, delay_steps)

    def _simulate_jump_batch_gpu(self, start_x, start_y, vx_list, vy_list, target, n_max=500):
        """在 GPU 上批量计算多个 (vx,vy) 候选的落点，仅用于静态目标（或当移动平台被标记为 force_static）。

        参数:
          start_x, start_y: 标量起始位置
          vx_list, vy_list: iterable 候选初速度（长度 M）
          target: 目标平台对象（仅读取 y, width, x）
        返回: (land_x_list, predicted_center_list, steps_list)
        """
        if torch is None or not getattr(torch, 'cuda', None) or not torch.cuda.is_available() or not USE_GPU:
            # 回退：逐个 CPU 仿真
            out_x = []
            out_steps = []
            for vx, vy in zip(vx_list, vy_list):
                lx, pc, st = self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static=True)
                out_x.append(lx)
                out_steps.append(st)
            pc_val = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
            return out_x, [pc_val] * len(out_x), out_steps

        try:
            if GPU_DEVICE is None:
                device = torch.device('cuda')
            else:
                device = GPU_DEVICE
            g = float(self.gravity)
            M = len(vx_list)
            # 构造张量
            vx_t = torch.tensor(vx_list, device=device, dtype=torch.float32)
            vy_t = torch.tensor(vy_list, device=device, dtype=torch.float32)
            start_x_t = torch.full((M,), float(start_x), device=device, dtype=torch.float32)
            start_y_t = torch.full((M,), float(start_y), device=device, dtype=torch.float32)
            g_t = torch.tensor(g, device=device, dtype=torch.float32)

            n = torch.arange(1, n_max + 1, device=device, dtype=torch.float32).unsqueeze(0)  # (1, n_max)

            vy_n = vy_t.unsqueeze(1) + n * g_t  # (M, n_max)
            y_n = start_y_t.unsqueeze(1) + n * vy_t.unsqueeze(1) + g_t * n * (n + 1) / 2.0
            x_n = start_x_t.unsqueeze(1) + n * vx_t.unsqueeze(1)

            target_y = float(getattr(target, 'y', 0))
            cond = (vy_n > 0) & (y_n >= target_y)
            any_hit = cond.any(dim=1)

            # 找到每一行的第一个 True 的索引，若没有则选择最后一帧
            first_idx = torch.where(any_hit, cond.float().argmax(dim=1).to(torch.long), torch.full((M,), n_max - 1, device=device, dtype=torch.long))
            steps = (first_idx + 1).to(torch.int32)
            land_x = (start_x_t + steps.to(torch.float32) * vx_t).to('cpu').numpy().tolist()
            steps_list = steps.to('cpu').numpy().astype(int).tolist()
            pred_center = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
            return land_x, [pred_center] * M, steps_list
        except Exception:
            # 回退到 CPU 仿真
            out_x = []
            out_steps = []
            for vx, vy in zip(vx_list, vy_list):
                lx, pc, st = self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static=True)
                out_x.append(lx)
                out_steps.append(st)
            pc_val = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
            return out_x, [pc_val] * len(out_x), out_steps

    def _predict_target_center_steps(self, target, steps, force_static=False):
        """预测目标在若干帧后（delay + flight）的中心 x。"""
        try:
            if force_static or not isinstance(target, MovingPlatform):
                return float(target.x) + target.width / 2.0

            t_x = float(target.x)
            t_dir = int(target.direction)
            t_start_x = float(target.start_x)
            t_range = float(target.move_range)
            t_speed = float(target.speed)

            for _ in range(max(0, int(steps))):
                t_x += t_speed * t_dir
                if t_x > t_start_x + t_range:
                    t_x = t_start_x + t_range
                    t_dir = -1
                elif t_x < t_start_x - t_range:
                    t_x = t_start_x - t_range
                    t_dir = 1

            return t_x + target.width / 2.0
        except Exception:
            return float(getattr(target, 'x', 0)) + getattr(target, 'width', 0) / 2.0

    def _analytic_solve(self, player, target, start_platform_speed=0.0, force_static=False, min_n=6, max_n=140):
        """解析求解器：尝试在离散帧数 n 下精确求解初速度，使落点与目标中心对齐。

        返回 (power, angle, error, flight_frames, delay_steps) 或 (None, None, None, None, None)
        """
        try:
            start_x = float(player.x)
            start_y = float(player.y)
            g = float(self.gravity)

            best = (None, None, float('inf'), None, None)

            # 允许的角度范围
            min_angle = -math.pi * 0.85
            max_angle = -math.pi * 0.15

            # 枚举可能的飞行帧数 n 与蓄力延迟 D（暴力搜索但范围有限），使用“可实现”的 power = 10 + D/4 进行验证
            max_delay = min(120, max_n * 2)
            for n in range(min_n, max_n + 1):
                for D in range(0, max_delay + 1):
                    pred_center = self._predict_target_center_steps(target, D + n, force_static=force_static)
                    release_start_x = start_x + start_platform_speed * D

                    # 期望的水平/垂直位移速度（像素/帧）
                    vx_req = (pred_center - release_start_x) / float(n)
                    vy_req = (float(target.y) - start_y - g * n * (n + 1) / 2.0) / float(n)

                    # 理想的连续 power（仅用于判断），以及由延迟 D 映射回的实际可实现 power
                    ideal_power = math.hypot(vx_req / UI_SCALE, vy_req / UI_SCALE)
                    power_from_D = 10.0 + float(D) / 4.0
                    if power_from_D < 10.0 - 1e-9 or power_from_D > 28.0 + 1e-9:
                        continue

                    # 角度由期望速度方向决定（随后使用 power_from_D 做仿真）
                    if ideal_power <= 0 or math.isnan(ideal_power):
                        continue
                    angle = math.atan2(vy_req, vx_req)
                    if not (min_angle - 1e-9 <= angle <= max_angle + 1e-9):
                        continue
                    if vy_req + g * n <= 0:
                        continue

                    # 用实际可实现的 power 与该角度进行仿真验证
                    sim_vx = power_from_D * math.cos(angle) * UI_SCALE
                    sim_vy = power_from_D * math.sin(angle) * UI_SCALE
                    land_x, pred_center_after, steps_sim = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=force_static, delay_steps=D)
                    err = abs(land_x - pred_center_after)

                    if err < best[2]:
                        best = (power_from_D, angle, err, n, D)
                        if err <= 1e-9:
                            return best

            # 若找到候选，做局部细化（调整 n 与 delay 的小邻域）
            if best[0] is not None:
                bp, ba, berr, bn, bD = best
                if bD is None:
                    bD = 0
                if ba is None:
                    ba = 0.0
                for dn in range(-3, 4):
                    n2 = bn + dn
                    if n2 is None or n2 < min_n or n2 > max_n:
                        continue
                    for dD in range(-2, 3):
                        D2 = int(bD) + dD
                        if D2 < 0:
                            continue

                        pred_center2 = self._predict_target_center_steps(target, D2 + n2, force_static=force_static)
                        release_start_x2 = start_x + start_platform_speed * float(D2)
                        vx02 = (pred_center2 - release_start_x2) / float(n2)
                        vy02 = (float(target.y) - start_y - g * n2 * (n2 + 1) / 2.0) / float(n2)
                        # 使用 D2 映射回可实现的 power
                        power2_from_D = 10.0 + float(D2) / 4.0
                        if power2_from_D < 10.0 - 1e-6 or power2_from_D > 28.0 + 1e-6:
                            continue
                        if math.isnan(power2_from_D):
                            continue
                        angle2 = float(math.atan2(vy02, vx02))
                        if not (min_angle - 1e-6 <= angle2 <= max_angle + 1e-6):
                            continue

                        step_delay2 = int(D2) if D2 is not None else 0
                        land_x2, pred_center_after2, steps_sim2 = self.simulate_jump(
                            release_start_x2,
                            start_y,
                            power2_from_D * math.cos(angle2) * UI_SCALE,
                            power2_from_D * math.sin(angle2) * UI_SCALE,
                            target,
                            force_static=force_static,
                            delay_steps=step_delay2
                        )
                        err2 = abs(land_x2 - pred_center_after2)
                        if err2 < berr:
                            berr = err2
                            bp, ba, bn, bD = power2_from_D, angle2, n2, D2
                            if err2 <= 1e-9:
                                return (bp, ba, err2, bn, bD)

                return (bp, ba, berr, bn, bD)
                
            # 最后进行微调：对角度做数值微调以消除残余误差（若存在）
            try:
                bp, ba, berr, bn, bD = best
                if bp is not None:
                    # 兼容性处理：bD/ba 可能为 None
                    if bD is None:
                        bD = 0
                    if ba is None:
                        ba = 0.0
                    # 计算 release 起始 x（确保数值）
                    release_start_x = start_x + start_platform_speed * float(bD)
                    for _t in range(12):
                        sim_vx = bp * math.cos(ba) * UI_SCALE
                        sim_vy = bp * math.sin(ba) * UI_SCALE
                        step_delay = int(bD) if bD is not None else 0
                        land_x, pred_center_after, steps_sim = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=force_static, delay_steps=step_delay)
                        delta = pred_center_after - land_x
                        if abs(delta) <= 1e-9:
                            return (bp, ba, abs(delta), bn, bD)
                        # 数值导数（角度微扰）
                        eps = 1e-4
                        sim_vx2 = bp * math.cos(ba + eps) * UI_SCALE
                        sim_vy2 = bp * math.sin(ba + eps) * UI_SCALE
                        step_delay2 = int(bD) if bD is not None else 0
                        land_x2, _, _ = self.simulate_jump(release_start_x, start_y, sim_vx2, sim_vy2, target, force_static=force_static, delay_steps=step_delay2)
                        deriv = (land_x2 - land_x) / eps
                        if abs(deriv) < 1e-9:
                            break
                        ba += delta / deriv
                        # 限制角度
                        ba = max(min_angle, min(max_angle, ba))
                    # 更新误差并返回
                    sim_vx = bp * math.cos(ba) * UI_SCALE
                    sim_vy = bp * math.sin(ba) * UI_SCALE
                    step_delay = int(bD) if bD is not None else 0
                    land_x, pred_center_after, steps_sim = self.simulate_jump(
                        release_start_x,
                        start_y,
                        sim_vx,
                        sim_vy,
                        target,
                        force_static=force_static,
                        delay_steps=step_delay
                    )
                    berr = abs(land_x - pred_center_after)
                    return (bp, ba, berr, bn, bD)
            except Exception:
                pass
        except Exception:
            pass
        return (None, None, None, None, None)

    def find_best_jump(self, player, target):
        # 简单的参数搜索：采样角度与蓄力（power）来找到误差最小的组合
        best_power = None
        best_angle = None
        best_error = float('inf')

        # 角度搜索范围（与游戏中限制一致）
        min_angle = -math.pi * 0.85
        max_angle = -math.pi * 0.15
        angle_steps = 9

        #  蓄力（power）范围，对应 release_jump 中的映射（10..28）
        power_values = [10 + i for i in range(0, 19)]  # 10..28

        start_x = float(player.x)
        start_y = float(player.y)

        # 若目标为静态且 GPU 可用，则一次性在 GPU 上批量评估所有候选
        if USE_GPU and GPU_BACKEND == 'torch' and not isinstance(target, MovingPlatform):
            angles = []
            powers = []
            for ai in range(angle_steps):
                angle = min_angle + (max_angle - min_angle) * (ai / max(1, angle_steps - 1))
                for power in power_values:
                    angles.append(angle)
                    powers.append(power)

            vx_list = [p * math.cos(a) * UI_SCALE for (a, p) in zip(angles, powers)]
            vy_list = [p * math.sin(a) * UI_SCALE for (a, p) in zip(angles, powers)]

            land_x_list, pred_centers, steps_list = self._simulate_jump_batch_gpu(start_x, start_y, vx_list, vy_list, target)
            # 误差数组化并寻找最小
            errors = [abs(lx - pred_centers[i]) for i, lx in enumerate(land_x_list)]
            if errors:
                idx = int(min(range(len(errors)), key=lambda k: errors[k]))
                best_error = errors[idx]
                best_power = powers[idx]
                best_angle = angles[idx]
                if best_error < max(4, target.width * 0.15):
                    return best_power, best_angle, best_error

        # 回退到原始逐项搜索（适用于移动平台或未启用 GPU 的情况）
        for ai in range(angle_steps):
            angle = min_angle + (max_angle - min_angle) * (ai / max(1, angle_steps - 1))
            for power in power_values:
                sim_vx = power * math.cos(angle) * UI_SCALE
                sim_vy = power * math.sin(angle) * UI_SCALE
                # 使用 simulate_jump 进行落点预测（会考虑移动平台）
                land_x, predicted_center, _ = self.simulate_jump(start_x, start_y, sim_vx, sim_vy, target)
                # 误差：落点 x 与平台中心的水平距离
                error = abs(land_x - predicted_center)
                if error < best_error:
                    best_error = error
                    best_power = power
                    best_angle = angle
                    # 误差非常小时提前返回
                    if best_error < max(4, target.width * 0.15):
                        return best_power, best_angle, best_error

        return best_power, best_angle, best_error

    def find_best_static_jump(self, player, target, start_platform_speed=0.0):
        """针对静态平台的搜索：对角度采样并对蓄力做二分查找以精确命中平台中心。

        start_platform_speed: 玩家所在平台的水平速度（像素/帧），用于考虑蓄力期间玩家随平台的位移。
        """
        return self._search_best_jump(player, target, force_static=True, start_platform_speed=start_platform_speed)

    def find_best_moving_jump(self, player, target, start_platform_speed=0.0):
        """针对移动平台的搜索：对角度采样并对蓄力做二分查找，同时预测平台位置。

        start_platform_speed: 玩家所在平台的水平速度（像素/帧），用于考虑蓄力期间玩家随平台的位移。
        """
        return self._search_best_jump(player, target, force_static=False, start_platform_speed=start_platform_speed)

    def _search_best_jump(self, player, target, force_static=True, start_platform_speed=0.0):
        """通用搜索器：对角度采样 + 蓄力二分搜索。

        force_static: True 时按静态平台处理；False 时允许预测移动平台位置。
        返回 (power, angle, error) 或 (None, None, None) 如果未找到。
        """
        try:
            best_power = None
            best_angle = None
            best_error = float('inf')

            min_angle = -math.pi * 0.85
            max_angle = -math.pi * 0.15
            angle_steps = 13 if force_static else 9

            start_x = player.x
            start_y = player.y

            # 尝试使用解析求解器优先找到精确解（仅在静态平台上开启）
            try:
                analytic = None
                if force_static:
                    analytic = self._analytic_solve(player, target, start_platform_speed=start_platform_speed, force_static=force_static)
                if analytic and analytic[0] is not None:
                    # analytic -> (power, angle, err, flight_frames, delay_steps)
                    return analytic[0], analytic[1], analytic[2]
            except Exception:
                pass

            for ai in range(angle_steps):
                angle = min_angle + (max_angle - min_angle) * (ai / max(1, angle_steps - 1))
                cos_a = math.cos(angle)
                # 水平分量太小时跳过以避免二分不稳定
                if abs(cos_a) < 0.02:
                    continue

                # 对移动平台使用更密集的搜索策略（先粗略网格，再细化），静态平台使用二分法
                if not force_static and isinstance(target, MovingPlatform):
                    # 粗略网格（0.5 步长）
                    power_grid = [10.0 + i * 0.5 for i in range(0, 37)]
                    allowed_base = max(4, target.width * 0.12) + int(target.speed * self.dynamic_sensitivity * 2)

                    if USE_CPU_PARALLEL:
                        args = []
                        target_info = _make_target_info(target)
                        for power in power_grid:
                            args.append((start_x, start_y, power, angle, target_info, start_platform_speed, UI_SCALE, float(self.gravity), True))

                        executor = self._get_cpu_executor()
                        if executor is not None:
                            try:
                                for error, power, angle in executor.map(_cpu_evaluate_jump_candidate, args):
                                    if error < best_error:
                                        best_error = error
                                        best_power = power
                                        best_angle = angle
                                        if best_error <= allowed_base:
                                            return best_power, best_angle, best_error
                            except Exception:
                                # 并行执行失败时退回到串行计算
                                best_power = None
                                best_angle = None
                                best_error = float('inf')

                    if best_power is None:
                        for power in power_grid:
                            # 计算释放前的延迟步数（毫秒 -> 帧近似）
                            jump_power = (power - 10.0) * 100.0 / 18.0
                            charge_ms = jump_power * 12.0
                            delay_steps = int(charge_ms * 60.0 / 1000.0 + 0.5)

                            # 考虑玩家随当前平台移动的位移（由调用方提供速度）
                            release_start_x = start_x + start_platform_speed * delay_steps

                            sim_vx = power * cos_a * UI_SCALE
                            sim_vy = power * math.sin(angle) * UI_SCALE
                            land_x, predicted_center, steps = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=False, delay_steps=delay_steps)
                            error = abs(land_x - predicted_center)

                            if error < best_error:
                                best_error = error
                                best_power = power
                                best_angle = angle
                                if best_error <= allowed_base:
                                    return best_power, best_angle, best_error

                    # 在找到粗略最优 power 后，用二分在附近精细化
                    if best_power is not None:
                        low = max(10.0, best_power - 1.0)
                        high = min(28.0, best_power + 1.0)
                        for _ in range(10):
                            mid = (low + high) / 2.0
                            jump_power = (mid - 10.0) * 100.0 / 18.0
                            charge_ms = jump_power * 12.0
                            delay_steps = int(charge_ms * 60.0 / 1000.0 + 0.5)
                            release_start_x = start_x + start_platform_speed * delay_steps

                            sim_vx = mid * cos_a * UI_SCALE
                            sim_vy = mid * math.sin(angle) * UI_SCALE
                            land_x, predicted_center, steps = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=False, delay_steps=delay_steps)
                            error = abs(land_x - predicted_center)
                            if error < best_error:
                                best_error = error
                                best_power = mid
                                best_angle = angle
                            # 调整二分方向
                            if (land_x < predicted_center) ^ (cos_a < 0):
                                low = mid
                            else:
                                high = mid

                else:
                    # 静态平台：使用二分搜索快速收敛
                    low = 10.0
                    high = 28.0
                    for _ in range(12):
                        mid = (low + high) / 2.0
                        jump_power = (mid - 10.0) * 100.0 / 18.0
                        charge_ms = jump_power * 12.0
                        delay_steps = int(charge_ms * 60.0 / 1000.0 + 0.5)
                        release_start_x = start_x + start_platform_speed * delay_steps

                        sim_vx = mid * cos_a * UI_SCALE
                        sim_vy = mid * math.sin(angle) * UI_SCALE
                        land_x, predicted_center, steps = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=True, delay_steps=delay_steps)
                        error = abs(land_x - predicted_center)

                        if error < best_error:
                            best_error = error
                            best_power = mid
                            best_angle = angle
                            if best_error < max(4, target.width * 0.12):
                                return best_power, best_angle, best_error

                        # 二分方向判定（单调性：增加 power 会让落点沿 vx 方向移动）
                        if cos_a > 0:
                            if land_x < predicted_center:
                                low = mid
                            else:
                                high = mid
                        else:
                            if land_x > predicted_center:
                                low = mid
                            else:
                                high = mid

            if best_power is not None:
                return best_power, best_angle, best_error
        except Exception:
            pass
        return None, None, None

    def find_best_target_and_jump(self, player, platforms, current_platform_idx, lookahead=3):
        """从后续平台中选择一个最优跳跃目标，优先可命中平台且误差最小"""
        best = (None, None, None, float('inf'), None)

        # 计算玩家当前所站平台的水平速度（像素/帧），用于考虑蓄力期间玩家随平台的位移
        start_platform_speed = 0.0
        if not player.is_jumping and 0 <= current_platform_idx < len(platforms):
            pf0 = platforms[current_platform_idx]
            if isinstance(pf0, MovingPlatform):
                start_platform_speed = pf0.speed * pf0.direction

        for i in range(current_platform_idx + 1, min(len(platforms), current_platform_idx + 1 + lookahead)):
            target = platforms[i]
            if isinstance(target, MovingPlatform):
                power, angle, error = self.find_best_moving_jump(player, target, start_platform_speed=start_platform_speed)
            else:
                power, angle, error = self.find_best_static_jump(player, target, start_platform_speed=start_platform_speed)
            if power is None:
                continue

            # 允许一定误差（平台宽度+容错）
            if error <= target.width / 2 + 15:
                # 立即返回可行解
                return target, power, angle, error

            if error < best[3]:
                best = (target, power, angle, error, i)

        # 如果没有完美解，返回误差最小的预估解
        if best[0] is not None:
            target, power, angle, error, index = best
            return target, power, angle, error

        # 无候选
        return None, None, None, None

    def update(self, player, platforms, current_platform_idx):
        """更新AI状态"""
        if not self.enabled or player.is_jumping:
            return None

        if current_platform_idx + 1 >= len(platforms):
            return None

        now = pygame.time.get_ticks()

        # 限制 AI 计算频率，避免每帧重复搜索导致卡顿
        if not self.is_charging:
            if now - self.last_search_time < AI_SEARCH_INTERVAL_MS:
                return None
            self.last_search_time = now
        else:
            if now - self.last_recheck_time < AI_RECHECK_INTERVAL_MS and now < self.target_charge_end:
                if now >= self.target_charge_end:
                    self.is_charging = False
                    return "release"
                return None
            self.last_recheck_time = now

        # 先根据下一个平台类型选择专用系统
        if current_platform_idx + 1 < len(platforms):
            next_target = platforms[current_platform_idx + 1]
            # 计算玩家当前所站平台速度（用于考虑蓄力延迟期间玩家随平台的位移）
            start_platform_speed = 0.0
            if not player.is_jumping and 0 <= current_platform_idx < len(platforms):
                pf0 = platforms[current_platform_idx]
                if isinstance(pf0, MovingPlatform):
                    start_platform_speed = pf0.speed * pf0.direction

            if isinstance(next_target, MovingPlatform):
                power, angle, error = self.find_best_moving_jump(player, next_target, start_platform_speed=start_platform_speed)
            else:
                power, angle, error = self.find_best_static_jump(player, next_target, start_platform_speed=start_platform_speed)
            target = next_target
        else:
            return None

        # 若下一个目标找不到可行解，用前向目标方案补充
        if power is None:
            target, power, angle, error = self.find_best_target_and_jump(player, platforms, current_platform_idx)
            if target is None:
                return None

        # 开始新跳跃
        if not self.is_charging and not player.is_charging:
            # 备用方案
            if power is None:
                dx = (target.x + target.width // 2) - player.x
                dy = target.y - player.y
                distance = math.sqrt(dx * dx + dy * dy)
                power = min(distance / 12, 28)
                angle = math.atan2(dy, dx)
                angle = max(-math.pi * 0.8, min(-math.pi * 0.1, angle))

            # 设置瞄准角度
            player.aim_angle = angle

            # 保存选定方案，便于蓄力期间重评估
            self.selected_power = power
            self.selected_angle = angle
            self.selected_target = target

            # 计算蓄力时间
            # power = 10 + (jump_power / 100) * 18
            # jump_power = (power - 10) * 100 / 18
            # elapsed = jump_power * 12
            jump_power = (power - 10) * 100 / 18
            charge_ms = int(jump_power * 12)

            self.charge_start_time = now
            self.target_charge_end = now + charge_ms
            self.is_charging = True
            angle_val = 0.0 if angle is None else float(angle)
            self.debug_info = f"power:{power:.1f}, angle:{math.degrees(angle_val):.0f}°, err:{error:.0f}"

            return "start_charge"

        # 蓄力中，检查释放时机
        if self.is_charging:
            # 在释放前做一次动态重评估（若平台/目标移动，可能需要微调蓄力以减少误差）
            try:
                # 计算玩家当前所站平台速度（像素/帧）
                start_platform_speed = 0.0
                if not player.is_jumping and 0 <= current_platform_idx < len(platforms):
                    pf0 = platforms[current_platform_idx]
                    if isinstance(pf0, MovingPlatform):
                        start_platform_speed = pf0.speed * pf0.direction

                # 计算剩余毫秒与步数
                remaining_ms = max(0, int(self.target_charge_end - now))
                remaining_steps = int(remaining_ms * 60.0 / 1000.0 + 0.5)

                # 使用当前选定的 power/angle 预测落点误差
                if self.selected_power is not None and self.selected_angle is not None and self.selected_target is not None:
                    sp = self.selected_power
                    sa = self.selected_angle
                    cos_a = math.cos(sa)
                    sim_vx = sp * cos_a * UI_SCALE
                    sim_vy = sp * math.sin(sa) * UI_SCALE
                    release_start_x = player.x + start_platform_speed * remaining_steps
                    land_x, predicted_center, _ = self.simulate_jump(release_start_x, player.y, sim_vx, sim_vy, self.selected_target, force_static=not isinstance(self.selected_target, MovingPlatform), delay_steps=remaining_steps)
                    current_error = abs(land_x - predicted_center)

                    allowed = max(4, self.selected_target.width * 0.12) + int(getattr(self.selected_target, 'speed', 0) * self.dynamic_sensitivity * 2)

                    # 若误差超出容忍，尝试重新搜索更优方案
                    if current_error > allowed:
                        if isinstance(self.selected_target, MovingPlatform):
                            new_p, new_a, new_err = self.find_best_moving_jump(player, self.selected_target, start_platform_speed=start_platform_speed)
                        else:
                            new_p, new_a, new_err = self.find_best_static_jump(player, self.selected_target, start_platform_speed=start_platform_speed)

                        if new_p is not None and new_err < current_error:
                            # 采用更优方案并更新释放时间
                            self.selected_power = new_p
                            self.selected_angle = new_a
                            jump_power = (new_p - 10) * 100 / 18
                            charge_ms = int(jump_power * 12)
                            self.target_charge_end = now + charge_ms
                            player.aim_angle = new_a

                # 最终判断是否到达释放时刻
                if now >= self.target_charge_end:
                    self.is_charging = False
                    return "release"
            except Exception:
                # 若任何重评估出错，按原计划释放
                if now >= self.target_charge_end:
                    self.is_charging = False
                    return "release"

        return None

# 皮肤常量
SKIN_SPONGEBOB = "spongebob"
SKIN_XIONGDA = "xiongda"
SKIN_ULTRAMAN = "ultraman"  # 迪迦奥特曼皮肤
SKIN_KUN = "kun"  # 蔡徐坤Q版皮肤
SKIN_GODZILLA = "godzilla"  # 哥斯拉电影特效皮肤

# ========== 5. 玩家与皮肤角色 ==========
# 玩家类、皮肤常量、玩家状态与不同皮肤绘制逻辑

import random
# 背景常量
BG_DEFAULT = "default"  # 默认星辰海边沙滩夜景
BG_BEACH = "beach"  # 沙滩椰子树螃蟹海星背景
BG_BAMBOO = "bamboo"  # 竹林雨夜背景
BG_ICE = "ice"  # 冰雪世界背景
BG_MAPLE = "maple"  # 枫树长椅秋景背景

# 无尽模式幸运事件
AFRICAN_STAR_CHANCE = 0.01  # 1%概率生成非洲之星钻石平台
AFRICAN_STAR_PITY = 100  # 累计跳过100个平台后第101个平台必出钻石
endless_platforms_since_star = 0
AFRICAN_HELL_MODE = False  # 触发钻石后开启地狱红平台+岩浆滴效果
lava_drops = []

# 季节平台类型
SEASON_SPRING = "spring"    # 春天 - 粉色樱花
SEASON_SUMMER = "summer"    # 夏天 - 绿色草地
SEASON_AUTUMN = "autumn"    # 秋天 - 金黄落叶
SEASON_WINTER = "winter"    # 冬天 - 冰雪世界
SEASONS = [SEASON_SPRING, SEASON_SUMMER, SEASON_AUTUMN, SEASON_WINTER]

class SpongeBob:
    """海绵宝宝角色"""
    def __init__(self, skin=SKIN_SPONGEBOB):
        self.skin = skin
        # 按 UI_SCALE 放大人物尺寸与初始位置
        self.width = s(50)
        self.height = s(60)
        self.x = s(100)
        self.y = HEIGHT - s(200)
        self.jump_power = 0
        self.is_jumping = False
        self.is_charging = False
        self.charge_start_time = 0
        self.vx = 0
        self.vy = 0
        self.score = 0
        self.best_score = 0
        self.power_points = 0
        self.can_double_jump = False
        self.buff_slime = False
        self.last_skill_time = 0
        self.skill_cooldown = 5000  # 毫秒
        self.aim_angle = -math.pi / 2
        self.squash = 1.0
        self.face_offset = 0
        self.anim_time = 0
        # 物理与皮肤手感调节
        self.gravity = 0.42 * UI_SCALE
        self.skin_gravity_mod = 1.0
        self.skin_power_mod = 1.0
        self.skin_charge_speed_mod = 1.0  # 蓄力速度倍率
        if self.skin == SKIN_XIONGDA:
            # 熊大手感：略微加重重力与加力感，提供沉甸甸但有力的跳跃手感
            self.skin_gravity_mod = 1.04
            self.skin_power_mod = 1.06
        elif self.skin == SKIN_KUN:
            # 蔡徐坤：蓄力6秒到满，跳跃高度保持正常（比例与正常皮肤一样）
            self.skin_power_mod = 1.0  # 跳跃高度保持正常
            self.skin_charge_speed_mod = 5.0  # 蓄力时间延长到6秒

        # 粒子/特效系统（用于蓄力、跳跃时的“拉屎”特效与待机特效）
        self.particles = []  # 每个粒子: {'type','x','y','vx','vy','life','size','color'}
        self.poop_emitter = 0  # 发射器计时（帧数），>0 时在跳跃期间持续产生拉屎粒子
        self.charge_glow = 0
        if self.is_jumping:
            self.vy += 0.42 * UI_SCALE
            self.x += self.vx
            self.y += self.vy
        else:
            self.y += math.sin(self.anim_time) * 0.5

    def update_charge(self, mouse_pos=None):
        if self.is_charging:
            elapsed = pygame.time.get_ticks() - self.charge_start_time
            # 根据皮肤调整蓄力速度
            charge_speed = 12.0 * getattr(self, 'skin_charge_speed_mod', 1.0)
            self.jump_power = min(elapsed / charge_speed, 100)
            self.squash = 1.0 - (self.jump_power / 100) * 0.4
            # 面部偏移按像素缩放
            self.face_offset = (self.jump_power / 100) * s(5)

            # 根据鼠标位置计算瞄准角度
            if mouse_pos:
                dx = mouse_pos[0] - self.x
                dy = mouse_pos[1] - (self.y - self.height // 2)
                self.aim_angle = math.atan2(dy, dx)
                # 限制角度范围（不能太向下）
                self.aim_angle = max(-math.pi * 0.9, min(-math.pi * 0.1, self.aim_angle))

            # 熊大专属：在蓄力期间产生光环/粒子特效
            try:
                if self.skin == SKIN_XIONGDA and random.random() < 0.35:
                    self._emit_charge_particle()
            except Exception:
                pass

    def cancel_charge(self):
        """取消蓄力"""
        if self.is_charging:
            self.is_charging = False
            self.jump_power = 0
            self.squash = 1.0
            self.face_offset = 0

    def start_charge(self):
        """开始蓄力"""
        if not self.is_jumping and not self.is_charging:
            self.is_charging = True
            self.charge_start_time = pygame.time.get_ticks()
            self.jump_power = 0
            self.squash = 1.0
            self.face_offset = 0
            return True
        return False

    def release_jump(self):
        if self.is_charging and not self.is_jumping:
            self.is_charging = False
            self.is_jumping = True
            self.squash = 1.0
            self.face_offset = 0
            # 使用鼠标瞄准角度
            power = self.jump_power / 100 * 18 + 10  # 增加基础力度
            try:
                power = power * getattr(self, 'skin_power_mod', 1.0)
            except Exception:
                pass
            # 将速度按像素缩放以匹配放大后的世界坐标
            self.vx = power * math.cos(self.aim_angle) * UI_SCALE
            self.vy = power * math.sin(self.aim_angle) * UI_SCALE
            # 熊大专属：启动短时拉屎发射器
            try:
                if self.skin == SKIN_XIONGDA:
                    self.poop_emitter = max(self.poop_emitter, int(16 + (power - 10) * 0.8))
                    # 计算屁股后方的位置并在该点集中喷发几颗粒子以增强视觉反馈
                    try:
                        if abs(getattr(self, 'vx', 0)) > 0.1:
                            facing = 1 if self.vx > 0 else -1
                        else:
                            facing = 1 if math.cos(getattr(self, 'aim_angle', -math.pi / 2)) >= 0 else -1
                    except Exception:
                        facing = 1
                    bx = float(self.x - facing * (self.width * 0.32))
                    by = float(self.y - self.height * 0.18)
                    for _ in range(3):
                        self._emit_poop_particle(bx + random.uniform(-4, 4), by + random.uniform(-2, 3))
            except Exception:
                pass
            self.jump_power = 0
            return True
        return False

    def update(self):
        self.anim_time += 0.1
        if self.is_jumping:
            # 使用每个角色可配置的重力，改善不同皮肤的手感
            self.vy += self.gravity * getattr(self, 'skin_gravity_mod', 1.0)
            self.x += self.vx
            self.y += self.vy

            # 若拉屎发射器激活，在跳跃期间持续产生少量粒子
            try:
                if getattr(self, 'poop_emitter', 0) > 0:
                    if random.random() < 0.45:
                        self._emit_poop_particle()
                    self.poop_emitter = max(0, self.poop_emitter - 1)
            except Exception:
                pass
        else:
            # 待机动画
            self.y += math.sin(self.anim_time) * 0.5
            # 待机特效（熊大：偶尔有小飞虫/气泡环绕）
            try:
                if self.skin == SKIN_XIONGDA and random.random() < 0.03:
                    self._emit_idle_particle()
            except Exception:
                pass

        # 更新并清理粒子系统
        try:
            self._update_particles()
        except Exception:
            pass

    # ----------------- 特效粒子系统 -----------------
    def _emit_poop_particle(self, ox=None, oy=None):
        """产生一颗拉屎粒子（棕色小团）并附带增强特效（烟雾/光晕/火花/尾迹）。
        若提供 ox, oy 则在传入位置产生，否则默认在角色屁股后方产生。
        """
        try:
            # 限制单个玩家粒子数量，避免因粒子过多导致 CPU 占用飙升
            try:
                if len(self.particles) >= PLAYER_PARTICLE_LIMIT:
                    return
            except Exception:
                pass
            # 计算朝向：优先使用水平速度，其次使用瞄准向量，最后默认向右
            try:
                if abs(getattr(self, 'vx', 0)) > 0.1:
                    facing = 1 if self.vx > 0 else -1
                else:
                    facing = 1 if math.cos(getattr(self, 'aim_angle', -math.pi / 2)) >= 0 else -1
            except Exception:
                facing = 1

            # 如果没有传入坐标，则生成在屁股后方（相对于朝向的反方向）
            if ox is None or oy is None:
                offset_x = self.width * 0.32
                px = float(self.x - facing * offset_x + random.uniform(-self.width * 0.06, self.width * 0.06))
                py = float(self.y - self.height * 0.18 + random.uniform(-3, 4))
            else:
                px = float(ox)
                py = float(oy)

            # 主体 poop 粒子（体积较大、有抛物运动）
            size = max(2, int(5 * UI_SCALE + random.random() * 5))
            vx = -facing * random.uniform(0.6, 1.6) + (getattr(self, 'vx', 0) * 0.06)
            vy = random.uniform(-2.0, 0.8)
            life = random.randint(36, 80)
            color = (95, 62, 30)
            self.particles.append({'type': 'poop', 'x': px, 'y': py, 'vx': vx, 'vy': vy, 'life': life, 'size': size, 'color': color})

            # 增强层：烟雾（扩散、上升）
            for _ in range(random.randint(1, 2)):
                s_size = max(4, int(6 * UI_SCALE + random.random() * 8))
                s_vx = vx * 0.25 + random.uniform(-0.4, 0.4)
                s_vy = random.uniform(-1.2, -0.2)
                s_life = random.randint(28, 60)
                s_col = (110, 90, 70)
                self.particles.append({'type': 'poop_smoke', 'x': px + random.uniform(-4, 4), 'y': py + random.uniform(-2, 2), 'vx': s_vx, 'vy': s_vy, 'life': s_life, 'size': s_size, 'color': s_col})

            # 发光光晕（短时大范围叠加）
            if random.random() < 0.9:
                g_size = max(8, int(12 * UI_SCALE + random.random() * 12))
                g_life = random.randint(18, 36)
                g_col = (220, 180, 100)
                self.particles.append({'type': 'poop_glow', 'x': px, 'y': py, 'vx': 0, 'vy': 0, 'life': g_life, 'size': g_size, 'color': g_col})

            # 火花（小而短暂，增加视觉冲击）
            for _ in range(random.randint(1, 3)):
                sp_vx = random.uniform(-2.2, 2.2) + (getattr(self, 'vx', 0) * 0.02)
                sp_vy = random.uniform(-3.0, -0.6)
                sp_life = random.randint(10, 26)
                sp_col = (255, random.randint(150, 220), random.randint(60, 120))
                sp_size = max(1, int(1 + random.random() * 2))
                self.particles.append({'type': 'poop_spark', 'x': px + random.uniform(-3, 3), 'y': py + random.uniform(-3, 3), 'vx': sp_vx, 'vy': sp_vy, 'life': sp_life, 'size': sp_size, 'color': sp_col})

        except Exception:
            pass

    def _emit_land_splat(self, ox=None, oy=None):
        """着陆时产生溅射/污渍效果（长时生命值），用于增强落地视觉反馈。"""
        try:
            try:
                if len(self.particles) >= PLAYER_PARTICLE_LIMIT:
                    return
            except Exception:
                pass
            # 计算默认位置为屁股后方偏下靠近平台表面
            try:
                if ox is None or oy is None:
                    if abs(getattr(self, 'vx', 0)) > 0.1:
                        facing = 1 if self.vx > 0 else -1
                    else:
                        facing = 1 if math.cos(getattr(self, 'aim_angle', -math.pi / 2)) >= 0 else -1
                    ox = float(self.x - facing * (self.width * 0.28) + random.uniform(-4, 4))
                    oy = float(self.y + s(2))
            except Exception:
                ox = float(getattr(self, 'x', 0))
                oy = float(getattr(self, 'y', 0))

            # 主体污渍（停留较久）
            size = max(6, int(10 * UI_SCALE + random.random() * 8))
            life = random.randint(240, 480)
            col = (80, 50, 28)
            self.particles.append({'type': 'poop_splat', 'x': ox, 'y': oy, 'vx': 0, 'vy': 0, 'life': life, 'size': size, 'color': col})

            # 伴随烟雾与小飞溅
            for _ in range(random.randint(2, 5)):
                sx = ox + random.uniform(-size * 0.6, size * 0.6)
                sy = oy + random.uniform(-2, 4)
                s_size = max(3, int(6 * UI_SCALE + random.random() * 6))
                s_vx = random.uniform(-0.6, 0.6)
                s_vy = random.uniform(-1.2, -0.2)
                s_life = random.randint(40, 120)
                s_col = (110, 95, 75)
                self.particles.append({'type': 'poop_smoke', 'x': sx, 'y': sy, 'vx': s_vx, 'vy': s_vy, 'life': s_life, 'size': s_size, 'color': s_col})

            for _ in range(random.randint(1, 4)):
                sp_vx = random.uniform(-1.8, 1.8)
                sp_vy = random.uniform(-2.8, -0.6)
                sp_life = random.randint(12, 28)
                sp_col = (255, random.randint(160, 220), random.randint(80, 140))
                sp_size = max(1, int(1 + random.random() * 2))
                self.particles.append({'type': 'poop_spark', 'x': ox + random.uniform(-6, 6), 'y': oy + random.uniform(-4, 2), 'vx': sp_vx, 'vy': sp_vy, 'life': sp_life, 'size': sp_size, 'color': sp_col})
        except Exception:
            pass

    def _emit_charge_particle(self):
        """蓄力期间的小光点/光环粒子（偏亮色，用于视觉反馈）。"""
        try:
            try:
                if len(self.particles) >= PLAYER_PARTICLE_LIMIT:
                    return
            except Exception:
                pass
            px = float(self.x + random.uniform(-self.width * 0.3, self.width * 0.3))
            py = float(self.y + self.height * 0.15 + random.uniform(-2, 4))
            size = max(2, int(4 * UI_SCALE + (self.jump_power / 100.0) * 6))
            vx = random.uniform(-0.4, 0.4)
            vy = random.uniform(-0.8, -0.2)
            life = random.randint(18, 36)
            color = (255, 220, 90)
            self.particles.append({'type': 'charge', 'x': px, 'y': py, 'vx': vx, 'vy': vy, 'life': life, 'size': size, 'color': color})
        except Exception:
            pass

    def _emit_idle_particle(self):
        """待机时的小光点或气泡，用于熊大皮肤的静态表现。"""
        try:
            try:
                if len(self.particles) >= PLAYER_PARTICLE_LIMIT:
                    return
            except Exception:
                pass
            px = float(self.x + random.uniform(-self.width * 0.45, self.width * 0.45))
            py = float(self.y - self.height * 0.2 + random.uniform(-3, 6))
            size = max(1, int(2 * UI_SCALE + random.random() * 2))
            vx = random.uniform(-0.2, 0.2)
            vy = random.uniform(-0.5, -0.05)
            life = random.randint(40, 90)
            color = (230, 210, 150)
            self.particles.append({'type': 'idle', 'x': px, 'y': py, 'vx': vx, 'vy': vy, 'life': life, 'size': size, 'color': color})
        except Exception:
            pass

    def _update_particles(self):
        """每帧更新所有粒子的位置与生命周期并清理过期粒子。"""
        new_list = []
        # 临时列表用于生成子粒子（尾迹等）避免在迭代中修改原列表
        extras = []
        for p in self.particles:
            try:
                p['x'] += p.get('vx', 0)
                p['y'] += p.get('vy', 0)

                t = p.get('type')
                if t == 'poop':
                    # 重力、摩擦和轻微旋转抑制
                    p['vy'] += 0.28 * UI_SCALE
                    p['vx'] *= 0.993
                    # 留下小尾迹/烟雾以形成运动轨迹
                    if random.random() < 0.36:
                        tr_size = max(1, int(p.get('size', 3) * 0.5))
                        extras.append({'type': 'poop_trail', 'x': p['x'], 'y': p['y'], 'vx': 0, 'vy': 0, 'life': 12, 'size': tr_size, 'color': (85, 60, 35)})

                elif t == 'poop_smoke':
                    # 烟雾上升并扩散，轻微阻尼水平速度
                    p['vy'] -= 0.03 * UI_SCALE
                    p['vx'] *= 0.985
                    # 逐渐放大
                    p['size'] = p.get('size', 4) + 0.08 * UI_SCALE

                elif t == 'poop_glow':
                    # 光晕只做淡入淡出（无重力影响）
                    p['vx'] *= 0.98
                    p['vy'] *= 0.98
                    # 让光晕逐步收缩
                    p['size'] = max(1, p.get('size', 8) - 0.06)

                elif t == 'poop_spark':
                    # 火花受微重力影响并有减速
                    p['vy'] += 0.12 * UI_SCALE
                    p['vx'] *= 0.994

                else:
                    # 默认轻微下沉（适用于 charge/idle/其他非粪类粒子）
                    p['vy'] += 0.02 * UI_SCALE

                p['life'] = p.get('life', 0) - 1
                # 保留在合理可视范围内且仍有生命的粒子
                if p['life'] > 0 and -2000 < p['x'] < WIDTH + 200 and -2000 < p['y'] < HEIGHT + 200:
                    new_list.append(p)
            except Exception:
                continue

        # 将在迭代中产生的额外粒子追加进列表
        for e in extras:
            try:
                new_list.append(e)
            except Exception:
                pass

        # 限制粒子总数，避免过多导致卡顿（保留最新的 600 个）
        if len(new_list) > 600:
            self.particles = new_list[-600:]
        else:
            self.particles = new_list

    def _draw_particles(self, surface, types=None):
        """绘制粒子：支持按类型过滤（types 可为 ('poop','charge','idle') 的元组）。"""
        for p in list(self.particles):
            try:
                if types and p.get('type') not in types:
                    continue
                px = int(p['x'])
                py = int(p['y'])
                size = int(max(1, p.get('size', 3)))
                col = p.get('color', (200, 200, 200))
                ptype = p.get('type')

                if ptype == 'poop_splat':
                    # 着陆污渍 - 扁平椭圆，半透明停留较久
                    r_w = max(6, int(size))
                    r_h = max(3, int(size * 0.45))
                    surf = pygame.Surface((r_w * 4, r_h * 4), pygame.SRCALPHA)
                    alpha = int(180 * max(0.15, p.get('life', 1) / 480.0))
                    pygame.draw.ellipse(surf, (col[0], col[1], col[2], alpha), (0, 0, surf.get_width(), surf.get_height()))
                    surface.blit(surf, (px - surf.get_width() // 2, py - surf.get_height() // 2), special_flags=pygame.BLEND_RGBA_ADD)

                elif ptype == 'poop':
                    # 主体粪团
                    rect = pygame.Rect(px - size, py - size // 2, size * 2, max(2, size))
                    pygame.draw.ellipse(surface, col, rect)
                    # 高光增加立体感
                    pygame.draw.ellipse(surface, (min(255, col[0] + 30), min(255, col[1] + 20), min(255, col[2] + 10)),
                                        (px - size // 2, py - size // 4, max(1, size), max(1, size // 2)))

                elif ptype == 'poop_smoke':
                    # 柔和烟雾（半透明扩散圆）
                    alpha = int(100 * max(0.08, p.get('life', 1) / 60.0))
                    r = max(2, int(size))
                    surf = pygame.Surface((r * 4, r * 4), pygame.SRCALPHA)
                    pygame.draw.circle(surf, (col[0], col[1], col[2], alpha), (r * 2, r * 2), int(r * 1.6))
                    surface.blit(surf, (px - r * 2, py - r * 2), special_flags=pygame.BLEND_RGBA_ADD)

                elif ptype == 'poop_glow':
                    # 发光光晕（additive）
                    alpha = int(160 * max(0.06, p.get('life', 1) / 36.0))
                    r = max(4, int(size))
                    glow_s = pygame.Surface((r * 4, r * 4), pygame.SRCALPHA)
                    pygame.draw.circle(glow_s, (col[0], col[1], col[2], alpha), (r * 2, r * 2), int(r * 1.6))
                    surface.blit(glow_s, (px - r * 2, py - r * 2), special_flags=pygame.BLEND_RGBA_ADD)

                elif ptype == 'poop_spark':
                    # 火花（短小高亮）——带尾迹线
                    c = p.get('color', (255, 200, 80))
                    pygame.draw.circle(surface, c, (px, py), max(1, size))
                    # 小尾迹
                    vx = int(p.get('vx', 0))
                    vy = int(p.get('vy', 0))
                    tail_end = (px - vx * 2, py - vy * 2)
                    pygame.draw.line(surface, c, (px, py), tail_end, max(1, size))

                elif ptype == 'poop_trail':
                    # 细小尾迹，低 alpha
                    alpha = max(12, int(90 * max(0.05, p.get('life', 1) / 18.0)))
                    r = max(1, size)
                    trail_s = pygame.Surface((r * 3, r * 3), pygame.SRCALPHA)
                    pygame.draw.circle(trail_s, (col[0], col[1], col[2], alpha), (r, r), r)
                    surface.blit(trail_s, (px - r, py - r), special_flags=pygame.BLEND_RGBA_ADD)

                elif ptype == 'charge':
                    # 发光环（使用半透明surface以获得柔和效果）
                    r = max(2, size)
                    surf = pygame.Surface((r * 4, r * 4), pygame.SRCALPHA)
                    alpha = int(120 * max(0.2, p.get('life', 1) / 36.0))
                    pygame.draw.circle(surf, (col[0], col[1], col[2], alpha), (r * 2, r * 2), r + 1)
                    surface.blit(surf, (px - r * 2, py - r * 2), special_flags=pygame.BLEND_RGBA_ADD)
                    pygame.draw.circle(surface, col, (px, py), max(1, r // 2))

                else:
                    # idle & 其它
                    pygame.draw.circle(surface, col, (px, py), max(1, size))
            except Exception:
                continue

    def activate_skill(self):
        current_time = pygame.time.get_ticks()
        if self.skin == "ultraman" and current_time - self.last_skill_time >= self.skill_cooldown:
            self.can_double_jump = True
            self.last_skill_time = current_time
            return True
        return False

    def draw(self, surface):
        if self.skin == SKIN_XIONGDA:
            self._draw_xiongda(surface)
        elif self.skin == SKIN_ULTRAMAN:
            self._draw_ultraman(surface)
        elif self.skin == SKIN_KUN:
            self._draw_kun(surface)
        elif self.skin == SKIN_GODZILLA:
            self._draw_godzilla(surface)
        else:
            self._draw_spongebob(surface)

    def _draw_xiongda(self, surface):
        """绘制3D熊大皮肤 - 超级增强版"""
        # 动态时间
        time = pygame.time.get_ticks() * 0.001
        breath = math.sin(time * 2) * 0.02  # 呼吸动画

        # 绘制蓄力/待机粒子（在身体下方，避免遮挡细节）
        try:
            self._draw_particles(surface, types=('charge', 'idle'))
        except Exception:
            pass

        # 增强版熊大颜色 - 更丰富的层次
        BEAR_BROWN = (139, 90, 43)
        BEAR_DARK = (100, 60, 30)
        BEAR_LIGHT = (180, 130, 80)
        BEAR_SHADOW = (60, 35, 20)
        BEAR_HIGHLIGHT = (200, 160, 110)
        SHORTS_COLOR = (200, 180, 140)
        SHORTS_DARK = (140, 125, 95)
        SHORTS_LIGHT = (240, 220, 180)

        # 挤压变形 + 呼吸效果
        w = self.width * (2 - self.squash) * (1 + breath)
        h = self.height * self.squash * (1 - breath * 0.5)
        x = self.x - w // 2
        y = self.y - h

        # ===== 3D耳朵 - 多层球体效果 =====
        ear_radius = int(w * 0.28)
        left_ear_x = int(x + w * 0.18)
        right_ear_x = int(x + w * 0.82)
        ear_y = int(y + h * 0.12)

        for ear_x in [left_ear_x, right_ear_x]:
            # 耳朵外层阴影
            for r in range(ear_radius, 0, -2):
                ratio = r / ear_radius
                color = (
                    int(BEAR_BROWN[0] - 40 * ratio),
                    int(BEAR_BROWN[1] - 30 * ratio),
                    int(BEAR_BROWN[2] - 20 * ratio)
                )
                pygame.draw.circle(surface, color, (ear_x, ear_y), r)

            # 耳朵内层
            inner_r = ear_radius // 2
            for r in range(inner_r, 0, -1):
                ratio = r / inner_r
                color = (
                    int(BEAR_LIGHT[0] - 30 * ratio),
                    int(BEAR_LIGHT[1] - 20 * ratio),
                    int(BEAR_LIGHT[2] - 10 * ratio)
                )
                pygame.draw.circle(surface, color, (ear_x - 1, ear_y - 1), r)

            # 耳朵高光
            pygame.draw.circle(surface, BEAR_HIGHLIGHT,
                             (ear_x - ear_radius//3, ear_y - ear_radius//3), ear_radius//4)

        # ===== 3D身体 - 渐变球体 =====
        body_center_x = int(self.x)
        body_center_y = int(y + h * 0.5)
        body_w = int(w * 0.75)
        body_h = int(h * 0.6)

        # 身体阴影层
        pygame.draw.ellipse(surface, BEAR_SHADOW,
                           (body_center_x - body_w//2 + 5, body_center_y - body_h//2 + 5,
                            body_w, body_h))

        # 身体渐变层
        for i in range(5):
            ratio = i / 5
            color = (
                int(BEAR_DARK[0] + (BEAR_BROWN[0] - BEAR_DARK[0]) * ratio),
                int(BEAR_DARK[1] + (BEAR_BROWN[1] - BEAR_DARK[1]) * ratio),
                int(BEAR_DARK[2] + (BEAR_BROWN[2] - BEAR_DARK[2]) * ratio)
            )
            offset = i * 2
            pygame.draw.ellipse(surface, color,
                              (body_center_x - body_w//2 + offset, body_center_y - body_h//2 + offset,
                               body_w - offset*2, body_h - offset*2))

        # 身体高光
        pygame.draw.ellipse(surface, BEAR_HIGHLIGHT,
                           (body_center_x - body_w//4, body_center_y - body_h//3,
                            body_w//2, body_h//4))

        # ===== 3D肚子 =====
        belly_x = int(self.x)
        belly_y = int(y + h * 0.55)
        belly_w = int(w * 0.45)
        belly_h = int(h * 0.4)

        # 肚子渐变
        for i in range(4):
            ratio = i / 4
            color = (
                int(160 + 40 * ratio),
                int(120 + 40 * ratio),
                int(70 + 30 * ratio)
            )
            offset = i
            pygame.draw.ellipse(surface, color,
                              (belly_x - belly_w//2 + offset, belly_y - belly_h//2 + offset,
                               belly_w - offset*2, belly_h - offset*2))

        # 肚子月牙形状
        pygame.draw.arc(surface, (180, 140, 90),
                       (belly_x - belly_w//3, belly_y - belly_h//4,
                        belly_w//1.5, belly_h//2),
                       math.pi * 0.2, math.pi * 0.8, 3)

        # ===== 3D头部 - 精致球体 =====
        head_x = int(self.x)
        head_y = int(y + h * 0.22)
        head_r = int(w * 0.38)

        # 头部多层阴影
        for i in range(3):
            offset = i * 2
            pygame.draw.circle(surface,
                             (BEAR_SHADOW[0] + i*10, BEAR_SHADOW[1] + i*5, BEAR_SHADOW[2]),
                             (head_x + 4 - offset, head_y + 4 - offset), head_r - i)

        # 头部主体渐变
        for r in range(head_r, 0, -3):
            ratio = r / head_r
            color = (
                int(BEAR_DARK[0] + (BEAR_BROWN[0] - BEAR_DARK[0]) * ratio),
                int(BEAR_DARK[1] + (BEAR_BROWN[1] - BEAR_DARK[1]) * ratio),
                int(BEAR_DARK[2] + (BEAR_BROWN[2] - BEAR_DARK[2]) * ratio)
            )
            pygame.draw.circle(surface, color, (head_x, head_y), r)

        # 头部高光
        pygame.draw.circle(surface, BEAR_HIGHLIGHT,
                         (head_x - head_r//3, head_y - head_r//3), head_r//3)
        pygame.draw.circle(surface, (220, 190, 150),
                         (head_x - head_r//4, head_y - head_r//4), head_r//5)

        # ===== 3D眉毛 - 浓密效果 =====
        brow_y = int(y + h * 0.08 + self.face_offset)

        for start_x, end_x, direction in [(x + w*0.28, x + w*0.45, 1),
                                          (x + w*0.55, x + w*0.72, -1)]:
            # 眉毛阴影
            points = []
            for t in range(0, 11):
                t = t / 10
                bx = int(start_x + (end_x - start_x) * t)
                by = int(brow_y + 5 * direction * math.sin(t * math.pi))
                points.append((bx+2, by+2))
            if len(points) > 1:
                pygame.draw.lines(surface, BEAR_SHADOW, False, points, 6)

            # 眉毛主体
            points = []
            for t in range(0, 11):
                t = t / 10
                bx = int(start_x + (end_x - start_x) * t)
                by = int(brow_y + 5 * direction * math.sin(t * math.pi))
                points.append((bx, by))
            if len(points) > 1:
                pygame.draw.lines(surface, BLACK, False, points, 4)
                pygame.draw.lines(surface, (60, 40, 20), False, points, 2)

        # ===== 3D眼睛 - 大而有神 =====
        eye_y = int(y + h * 0.18 + self.face_offset)
        eye_r = int(w * 0.14)

        for eye_x in [int(x + w * 0.38), int(x + w * 0.62)]:
            # 眼白 - 多层渐变
            for r in range(eye_r, 0, -2):
                ratio = r / eye_r
                color = (int(255 - 15*ratio), int(255 - 15*ratio), int(255 - 10*ratio))
                pygame.draw.circle(surface, color, (eye_x, eye_y), r)

            # 眼眶阴影
            pygame.draw.circle(surface, BEAR_DARK, (eye_x, eye_y), eye_r, 2)

            # 眼珠
            pygame.draw.circle(surface, BLACK, (eye_x, eye_y), eye_r // 3)

            # 眼睛高光 - 生动感
            pygame.draw.circle(surface, WHITE, (eye_x - eye_r//3, eye_y - eye_r//3), eye_r//4)
            pygame.draw.circle(surface, (200, 230, 255), (eye_x - eye_r//4, eye_y - eye_r//4), eye_r//6)

        # ===== 3D大鼻子 =====
        nose_x = int(self.x)
        nose_y = int(y + h * 0.28 + self.face_offset)
        nose_r = 10

        # 鼻子多层立体
        for i in range(3):
            offset = i
            color = (50 - i*10, 35 - i*10, 20 - i*5)
            pygame.draw.circle(surface, color, (nose_x + 3 - offset, nose_y + 3 - offset), nose_r - i)

        # 鼻子高光
        pygame.draw.circle(surface, (100, 70, 50), (nose_x - 2, nose_y - 2), 4)
        pygame.draw.circle(surface, (120, 90, 70), (nose_x - 3, nose_y - 3), 2)

        # ===== 3D嘴巴 - 自信微笑 =====
        mouth_y = int(y + h * 0.35 + self.face_offset)

        # 嘴部阴影
        pygame.draw.arc(surface, BEAR_SHADOW,
                       (int(x + w * 0.3), mouth_y - 5, int(w * 0.4), 15),
                       math.pi * 0.1, math.pi * 0.9, 5)

        # 嘴部主体
        points = []
        for t in range(0, 101, 5):
            t = t / 100
            mx = int(x + w * 0.3 + w * 0.4 * t)
            my = int(mouth_y + 6 * math.sin(t * math.pi))
            points.append((mx, my))
        if len(points) > 1:
            pygame.draw.lines(surface, (60, 30, 15), False, points, 3)

        # ===== 3D短裤 - 牛仔质感 =====
        shorts_h = h * 0.25
        shorts_y = y + h - shorts_h

        # 短裤主体渐变
        for i in range(int(shorts_h)):
            ratio = i / shorts_h
            color = (
                int(SHORTS_DARK[0] + (SHORTS_COLOR[0] - SHORTS_DARK[0]) * (1-ratio)),
                int(SHORTS_DARK[1] + (SHORTS_COLOR[1] - SHORTS_DARK[1]) * (1-ratio)),
                int(SHORTS_DARK[2] + (SHORTS_COLOR[2] - SHORTS_DARK[2]) * (1-ratio))
            )
            pygame.draw.line(surface, color,
                           (int(x + w*0.12), int(shorts_y + i)),
                           (int(x + w*0.88), int(shorts_y + i)))

        # 短裤纹理 - 牛仔布效果
        for stitch_x in [x + w*0.25, x + w*0.5, x + w*0.75]:
            pygame.draw.line(surface, (120, 100, 70),
                           (int(stitch_x), int(shorts_y)),
                           (int(stitch_x), int(shorts_y + shorts_h)), 2)

        # 裤腰带
        belt_y = int(shorts_y + shorts_h * 0.15)
        for i in range(4):
            belt_x = int(x + w * 0.2 + i * w * 0.2)
            # 皮带扣
            pygame.draw.rect(surface, (100, 80, 50),
                           (belt_x - 2, belt_y - 2, 14, 12), border_radius=2)
            pygame.draw.rect(surface, (150, 130, 90),
                           (belt_x, belt_y, 10, 8), border_radius=1)
            pygame.draw.rect(surface, (80, 60, 40),
                           (belt_x + 3, belt_y + 2, 4, 4))

        # ===== 3D腿和熊掌 =====
        leg_w, leg_h = 14, 18
        left_leg_x = int(x + w * 0.32)
        right_leg_x = int(x + w * 0.68)
        leg_y = int(y + h)

        for lx in [left_leg_x, right_leg_x]:
            # 腿部圆柱效果
            for i in range(leg_w):
                ratio = abs(i - leg_w//2) / (leg_w//2)
                color = (
                    int(BEAR_BROWN[0] - 30 * ratio),
                    int(BEAR_BROWN[1] - 25 * ratio),
                    int(BEAR_BROWN[2] - 15 * ratio)
                )
                pygame.draw.line(surface, color,
                               (lx - leg_w//2 + i, leg_y),
                               (lx - leg_w//2 + i, leg_y + leg_h))

            # 熊掌
            foot_y = leg_y + leg_h
            foot_r = 10

            # 熊掌阴影
            pygame.draw.ellipse(surface, BEAR_SHADOW,
                               (lx - foot_r - 2, foot_y - 2, foot_r*2 + 4, foot_r + 4))

            # 熊掌主体
            for r in range(foot_r, 0, -2):
                ratio = r / foot_r
                color = (
                    int(BEAR_DARK[0] + (BEAR_BROWN[0] - BEAR_DARK[0]) * ratio),
                    int(BEAR_DARK[1] + (BEAR_BROWN[1] - BEAR_DARK[1]) * ratio),
                    int(BEAR_DARK[2] + (BEAR_BROWN[2] - BEAR_DARK[2]) * ratio)
                )
                pygame.draw.ellipse(surface, color,
                                  (lx - foot_r + (foot_r-r), foot_y - (foot_r-r)//2,
                                   (foot_r - (foot_r-r))*2, foot_r))

            # 熊掌肉垫
            pygame.draw.ellipse(surface, (80, 50, 30),
                               (lx - 3, foot_y + 2, 6, 4))

        # ===== 3D手臂 - 强壮有力 =====
        arm_w, arm_h = 12, 26
        left_arm_x = int(x + w * 0.08)
        right_arm_x = int(x + w * 0.92)
        arm_y = int(y + h * 0.4)

        for ax in [left_arm_x, right_arm_x]:
            # 手臂圆柱
            for i in range(arm_w):
                ratio = abs(i - arm_w//2) / (arm_w//2)
                color = (
                    int(BEAR_BROWN[0] - 25 * ratio),
                    int(BEAR_BROWN[1] - 20 * ratio),
                    int(BEAR_BROWN[2] - 10 * ratio)
                )
                pygame.draw.line(surface, color,
                               (ax - arm_w//2 + i, arm_y),
                               (ax - arm_w//2 + i, arm_y + arm_h))

            # 手掌
            hand_y = arm_y + arm_h
            hand_r = 8
            pygame.draw.circle(surface, BEAR_DARK, (ax, hand_y), hand_r)
            pygame.draw.circle(surface, BEAR_HIGHLIGHT, (ax - 2, hand_y - 2), 3)

        # 跳跃期间/飞行时的拉屎粒子（在身体前后渲染以增强可见性）
        try:
            self._draw_particles(surface, types=('poop', 'poop_smoke', 'poop_glow', 'poop_spark', 'poop_trail', 'poop_splat'))
        except Exception:
            pass

    def _draw_ultraman(self, surface):
        """绘制迪迦奥特曼皮肤 - 超级增强版"""
        # 动态时间
        time = pygame.time.get_ticks() * 0.001
        pulse = abs(math.sin(time * 3))  # 能量脉动

        # 迪迦奥特曼配色 - 金属质感增强
        SILVER_BASE = (220, 225, 235)
        SILVER_DARK = (150, 160, 180)
        SILVER_LIGHT = (255, 255, 255)
        SILVER_SHINE = (200, 210, 230)

        PURPLE_BASE = (180, 60, 220)
        PURPLE_DARK = (100, 30, 140)
        PURPLE_LIGHT = (220, 100, 255)

        RED_BASE = (240, 60, 60)
        RED_DARK = (160, 30, 30)
        RED_LIGHT = (255, 120, 120)

        GOLD_BASE = (255, 215, 100)
        GOLD_DARK = (200, 170, 80)
        GOLD_LIGHT = (255, 240, 150)

        BLUE_EYE = (80, 180, 255)
        BLUE_GLOW = (120, 200, 255)

        # 挤压变形 + 呼吸效果
        w = self.width * (2 - self.squash)
        h = self.height * self.squash
        x = self.x - w // 2
        y = self.y - h

        # ===== 能量场效果（跳跃时） =====
        if self.is_jumping:
            # 飞行轨迹
            for i in range(20):
                alpha = 255 - i * 12
                size = max(2, 10 - i // 2)
                offset_y = i * 10
                color_val = min(255, max(0, int(180 + alpha * 0.3)))
                pygame.draw.circle(surface, (color_val, color_val, 255),
                                 (int(self.x), int(self.y + offset_y)), size)

            # 能量光环
            for r in range(30, 0, -3):
                intensity = int(60 + (30 - r) * 4)
                pygame.draw.circle(surface, (intensity, intensity, 255),
                                 (int(self.x), int(self.y - h // 2)), r, 1)

        # ===== 腿部 - 红色装甲质感 =====
        leg_w, leg_h = 16, 24
        left_leg_x = int(x + w * 0.28)
        right_leg_x = int(x + w * 0.72)
        leg_y = int(y + h)

        for lx in [left_leg_x, right_leg_x]:
            # 腿部金属渐变
            for i in range(leg_h):
                ratio = i / leg_h
                color = (
                    int(RED_DARK[0] + (RED_BASE[0] - RED_DARK[0]) * ratio),
                    int(RED_DARK[1] + (RED_BASE[1] - RED_DARK[1]) * ratio),
                    int(RED_DARK[2] + (RED_BASE[2] - RED_DARK[2]) * ratio)
                )
                pygame.draw.line(surface, color,
                               (lx - leg_w//2, leg_y - leg_h + i),
                               (lx + leg_w//2, leg_y - leg_h + i))

            # 腿部线条
            pygame.draw.line(surface, SILVER_LIGHT,
                           (lx - 2, leg_y - leg_h), (lx - 2, leg_y), 3)
            pygame.draw.line(surface, SILVER_SHINE,
                           (lx + 2, leg_y - leg_h), (lx + 2, leg_y), 2)

            # 脚部 - 银色装甲
            foot_y = leg_y
            foot_w, foot_h = 20, 10
            for i in range(foot_h):
                ratio = i / foot_h
                color = (
                    int(SILVER_DARK[0] + (SILVER_BASE[0] - SILVER_DARK[0]) * (1-ratio)),
                    int(SILVER_DARK[1] + (SILVER_BASE[1] - SILVER_DARK[1]) * (1-ratio)),
                    int(SILVER_DARK[2] + (SILVER_BASE[2] - SILVER_DARK[2]) * (1-ratio))
                )
                pygame.draw.line(surface, color,
                               (int(lx - foot_w//2), foot_y + i),
                               (int(lx + foot_w//2), foot_y + i))

        # ===== 身体 - 银色主体+紫红条纹 =====
        body_h = h * 0.48
        body_y = y + h - body_h - leg_h
        body_w = w * 0.7

        # 身体银色渐变
        for i in range(int(body_h)):
            ratio = i / body_h
            color = (
                int(SILVER_DARK[0] + (SILVER_BASE[0] - SILVER_DARK[0]) * ratio),
                int(SILVER_DARK[1] + (SILVER_BASE[1] - SILVER_DARK[1]) * ratio),
                int(SILVER_DARK[2] + (SILVER_BASE[2] - SILVER_DARK[2]) * ratio)
            )
            pygame.draw.line(surface, color,
                           (int(x + w * 0.15), int(body_y + i)),
                           (int(x + w * 0.85), int(body_y + i)))

        # 身体边框
        pygame.draw.rect(surface, SILVER_SHINE,
                        (int(x + w * 0.15), int(body_y), int(body_w), int(body_h)),
                        border_radius=5, width=2)

        # 胸部紫色V型条纹
        chest_y = body_y + body_h * 0.25
        v_points = [
            (x + w * 0.35, chest_y),
            (x + w * 0.5, chest_y + body_h * 0.3),
            (x + w * 0.65, chest_y),
            (x + w * 0.65, chest_y - 8),
            (x + w * 0.5, chest_y + body_h * 0.18),
            (x + w * 0.35, chest_y - 8)
        ]

        # V型渐变填充
        for offset in range(5, 0, -1):
            offset_points = [(p[0], p[1] + offset) for p in v_points]
            color = (
                PURPLE_DARK[0] + (PURPLE_BASE[0] - PURPLE_DARK[0]) * (5-offset) // 5,
                PURPLE_DARK[1] + (PURPLE_BASE[1] - PURPLE_DARK[1]) * (5-offset) // 5,
                PURPLE_DARK[2] + (PURPLE_BASE[2] - PURPLE_DARK[2]) * (5-offset) // 5
            )
            pygame.draw.polygon(surface, color, offset_points)
        pygame.draw.polygon(surface, PURPLE_LIGHT, v_points[:3])
        pygame.draw.polygon(surface, PURPLE_DARK, v_points, 2)

        # 红色肩甲
        shoulder_y = body_y + 5
        for sx in [x + w * 0.12, x + w * 0.88]:
            for r in range(10, 0, -2):
                ratio = r / 10
                color = (
                    int(RED_DARK[0] + (RED_BASE[0] - RED_DARK[0]) * ratio),
                    int(RED_DARK[1] + (RED_BASE[1] - RED_DARK[1]) * ratio),
                    int(RED_DARK[2] + (RED_BASE[2] - RED_DARK[2]) * ratio)
                )
                pygame.draw.ellipse(surface, color,
                                  (int(sx) - r, int(shoulder_y), r*2, r+2))

        # ===== 彩色计时器（动态发光） =====
        timer_x = int(x + w * 0.5)
        timer_y = int(body_y + body_h * 0.6)
        timer_r = 10

        # 外圈金色
        for r in range(timer_r, timer_r-3, -1):
            color = (
                int(GOLD_DARK[0] + (GOLD_BASE[0] - GOLD_DARK[0]) * (timer_r-r) / 3),
                int(GOLD_DARK[1] + (GOLD_BASE[1] - GOLD_DARK[1]) * (timer_r-r) / 3),
                int(GOLD_DARK[2] + (GOLD_BASE[2] - GOLD_DARK[2]) * (timer_r-r) / 3)
            )
            pygame.draw.circle(surface, color, (timer_x, timer_y), r)

        # 内圈发光核心
        glow_color = (
            int(50 + pulse * 100),
            int(150 + pulse * 80),
            255
        )
        pygame.draw.circle(surface, glow_color, (timer_x, timer_y), timer_r - 3)
        pygame.draw.circle(surface, WHITE, (timer_x - 2, timer_y - 2), 3)

        # ===== 手臂 - 银红相间 =====
        arm_w, arm_h = 12, 28
        left_arm_x = int(x + w * 0.06)
        right_arm_x = int(x + w * 0.94)
        arm_y = int(body_y + 12)

        for ax in [left_arm_x, right_arm_x]:
            # 银色主体
            for i in range(arm_h):
                ratio = i / arm_h
                color = (
                    int(SILVER_DARK[0] + (SILVER_BASE[0] - SILVER_DARK[0]) * ratio),
                    int(SILVER_DARK[1] + (SILVER_BASE[1] - SILVER_DARK[1]) * ratio),
                    int(SILVER_DARK[2] + (SILVER_BASE[2] - SILVER_DARK[2]) * ratio)
                )
                pygame.draw.line(surface, color,
                               (ax - arm_w//2, arm_y + i),
                               (ax + arm_w//2, arm_y + i))

            # 红色条纹
            stripe_y = arm_y + arm_h * 0.3
            stripe_h = arm_h * 0.4
            for i in range(int(stripe_h)):
                ratio = i / stripe_h
                color = (
                    int(RED_DARK[0] + (RED_BASE[0] - RED_DARK[0]) * ratio),
                    int(RED_DARK[1] + (RED_BASE[1] - RED_DARK[1]) * ratio),
                    int(RED_DARK[2] + (RED_BASE[2] - RED_DARK[2]) * ratio)
                )
                pygame.draw.line(surface, color,
                               (ax - arm_w//2 + 2, stripe_y + i),
                               (ax + arm_w//2 - 2, stripe_y + i))

            # 拳头
            fist_y = arm_y + arm_h
            fist_r = 8
            for r in range(fist_r, 0, -2):
                ratio = r / fist_r
                color = (
                    int(SILVER_DARK[0] + (SILVER_BASE[0] - SILVER_DARK[0]) * ratio),
                    int(SILVER_DARK[1] + (SILVER_BASE[1] - SILVER_DARK[1]) * ratio),
                    int(SILVER_DARK[2] + (SILVER_BASE[2] - SILVER_DARK[2]) * ratio)
                )
                pygame.draw.circle(surface, color, (ax, fist_y), r)

        # ===== 头部 - 银色头盔 =====
        head_y = int(body_y - h * 0.12)
        head_r = int(w * 0.35)
        head_x = int(x + w * 0.5)

        # 头盔多层银色
        for i in range(3):
            offset = i * 2
            pygame.draw.circle(surface,
                             (SILVER_DARK[0] + i*15, SILVER_DARK[1] + i*15, SILVER_DARK[2] + i*10),
                             (head_x + 3 - offset, head_y + 3 - offset), head_r - i)

        # 头盔高光
        pygame.draw.ellipse(surface, SILVER_LIGHT,
                           (head_x - head_r//2, head_y - head_r//2, head_r, head_r//2))
        pygame.draw.circle(surface, SILVER_SHINE,
                         (head_x - head_r//3, head_y - head_r//3), head_r//3)

        # ===== 头顶水晶 =====
        crystal_points = [
            (head_x, head_y - head_r - 10),
            (head_x - 7, head_y - head_r + 3),
            (head_x + 7, head_y - head_r + 3)
        ]

        # 水晶发光效果
        glow_points = [
            (head_x, head_y - head_r - 8),
            (head_x - 4, head_y - head_r + 1),
            (head_x + 4, head_y - head_r + 1)
        ]
        pygame.draw.polygon(surface, (200, 240, 255), glow_points)
        pygame.draw.polygon(surface, BLUE_EYE, crystal_points)
        pygame.draw.polygon(surface, (50, 150, 200), crystal_points, 2)

        # ===== 眼部 - 发光效果 =====
        eye_y = head_y - 3
        eye_w, eye_h = int(w * 0.09), int(w * 0.06)
        left_eye_x = int(x + w * 0.38)
        right_eye_x = int(x + w * 0.62)

        # 眼睛发光
        eye_glow = (int(50 + pulse * 100), int(150 + pulse * 70), 255)

        for ex in [left_eye_x, right_eye_x]:
            # 眼白
            pygame.draw.ellipse(surface, SILVER_DARK,
                               (ex - eye_w - 1, eye_y - eye_h//2, eye_w*2 + 2, eye_h + 2))

            # 发光眼睛
            pygame.draw.ellipse(surface, eye_glow,
                               (ex - eye_w, eye_y - eye_h//2, eye_w*2, eye_h))

            # 眼睛高光
            pygame.draw.ellipse(surface, WHITE,
                               (ex - eye_w//2, eye_y - eye_h//3, eye_w, eye_h//2))

        # ===== 蓄力光环 =====
        if self.is_charging:
            ring_r = int(w * 0.6 + self.jump_power / 4)
            ring_color = (255, min(255, int(200 + self.jump_power)), min(255, int(150 + self.jump_power)))
            pygame.draw.circle(surface, ring_color,
                             (int(x + w * 0.5), int(y + h * 0.5)), ring_r, 3)
            pygame.draw.circle(surface, (255, 255, 200),
                             (int(x + w * 0.5), int(y + h * 0.5)), ring_r - 6, 2)

    def _draw_kun(self, surface):
        """绘制蔡徐坤Q版皮肤 - 细致3D质感"""
        # 动态参数
        time = pygame.time.get_ticks() * 0.001
        bob = math.sin(time * 2) * 2

        # 主体尺寸
        w = self.width * (2 - self.squash) * 1.05
        h = self.height * self.squash * 1.05
        x = self.x - w // 2
        y = self.y - h + bob

        # 颜色
        SKIN_BASE = (255, 210, 180)
        SKIN_SHADOW = (200, 150, 110)
        SKIN_LIGHT = (255, 235, 205)
        HAIR = (20, 20, 20)
        HAIR_HIGHLIGHT = (70, 70, 70)
        PANTONE = (20, 80, 170)
        PANTONE_SHADOW = (10, 40, 90)
        GOLD = (234, 190, 90)
        WHITE_ACC = (255, 255, 255)

        # 身体底座（立体渐变）
        body_rect = pygame.Rect(x + w*0.20, y + h*0.40, w*0.60, h*0.52)
        for i in range(10):
            ratio = i / 9
            color = (
                int(SKIN_SHADOW[0] + (SKIN_BASE[0] - SKIN_SHADOW[0]) * ratio),
                int(SKIN_SHADOW[1] + (SKIN_BASE[1] - SKIN_SHADOW[1]) * ratio),
                int(SKIN_SHADOW[2] + (SKIN_BASE[2] - SKIN_SHADOW[2]) * ratio)
            )
            pygame.draw.rect(surface,
                             color,
                             (body_rect.x, body_rect.y + i, body_rect.width, body_rect.height - i),
                             border_radius=8)

        # 身体边框高光
        pygame.draw.rect(surface, WHITE_ACC,
                         (body_rect.x, body_rect.y, body_rect.width, body_rect.height),
                         border_radius=8, width=2)

        # 头部
        head_center = (int(self.x), int(y + h * 0.22))
        head_r = int(w * 0.30)
        for r in range(head_r, 0, -3):
            ratio = r / head_r
            color = (
                int(SKIN_SHADOW[0] + (SKIN_BASE[0] - SKIN_SHADOW[0]) * ratio),
                int(SKIN_SHADOW[1] + (SKIN_BASE[1] - SKIN_SHADOW[1]) * ratio),
                int(SKIN_SHADOW[2] + (SKIN_BASE[2] - SKIN_SHADOW[2]) * ratio)
            )
            pygame.draw.circle(surface, color, head_center, r)
        pygame.draw.circle(surface, SKIN_LIGHT, (head_center[0]-head_r//3, head_center[1]-head_r//3), head_r//3)

        # 头发 (立体流线) + 头巾
        band_y = head_center[1] - head_r*0.55
        pygame.draw.rect(surface, PANTONE,
                         (head_center[0]-head_r, band_y, head_r*2, head_r*0.35),
                         border_radius=8)
        pygame.draw.rect(surface, PANTONE_SHADOW,
                         (head_center[0]-head_r, band_y+4, head_r*2, head_r*0.25),
                         border_radius=8)
        for i in range(7):
            offset = i * 6
            pygame.draw.arc(surface, HAIR_HIGHLIGHT,
                            (head_center[0]-head_r+offset, head_center[1]-head_r*0.8, head_r*2-offset*2, head_r*1.1),
                            math.pi*1.1, math.pi*1.95, 4)

        # 眉毛 + 眼睛
        eye_y = head_center[1] - head_r * 0.15 + self.face_offset
        left_eye = (head_center[0] - int(head_r * 0.2), eye_y)
        right_eye = (head_center[0] + int(head_r * 0.2), eye_y)
        for ex, ey in [left_eye, right_eye]:
            pygame.draw.ellipse(surface, WHITE_ACC,
                                (ex-9, ey-6, 18, 14))
            pygame.draw.circle(surface, (40, 40, 40), (ex, ey), 5)
            pygame.draw.circle(surface, (255, 255, 255), (ex-2, ey-2), 2)
        # 眉毛
        pygame.draw.line(surface, HAIR, (left_eye[0]-10, left_eye[1]-16), (left_eye[0]+10, left_eye[1]-14), 4)
        pygame.draw.line(surface, HAIR, (right_eye[0]-10, right_eye[1]-14), (right_eye[0]+10, right_eye[1]-16), 4)

        # 鼻子
        pygame.draw.polygon(surface, (220, 180, 160),
                            [(head_center[0], head_center[1]-2),
                             (head_center[0]-4, head_center[1]+10),
                             (head_center[0]+4, head_center[1]+10)])

        # 嘴巴
        mouth_y = head_center[1] + int(head_r*0.20)
        pygame.draw.arc(surface, (130, 40, 60),
                        (head_center[0]-head_r*0.15, mouth_y-5, head_r*0.3, head_r*0.2),
                        math.pi*0.1, math.pi*0.9, 3)
        pygame.draw.line(surface, (170, 40, 70), (head_center[0]-10, mouth_y+2), (head_center[0]+10, mouth_y+2), 2)

        # 耳环和耳塞（现代感）
        pygame.draw.circle(surface, GOLD, (head_center[0]-head_r+8, head_center[1]+4), 4)
        pygame.draw.circle(surface, GOLD, (head_center[0]+head_r-8, head_center[1]+4), 4)

        # 领口&麦克风
        collar_y = y + h*0.55
        pygame.draw.rect(surface, PANTONE,
                         (self.x - w*0.19, collar_y, w*0.38, h*0.12), border_radius=5)
        pygame.draw.circle(surface, GOLD, (int(self.x + w*0.24), int(collar_y + h*0.06)), 6)
        pygame.draw.line(surface, GOLD, (int(self.x + w*0.24), int(collar_y + h*0.06)), (int(self.x + w*0.35), int(collar_y + h*0.10)), 2)

        # 手臂（举麦克风姿势）
        left_arm_x = int(self.x - w * 0.32)
        right_arm_x = int(self.x + w * 0.32)
        arm_y = int(collar_y)
        pygame.draw.rect(surface, SKIN_BASE, (left_arm_x-6, arm_y, 12, int(h*0.20)), border_radius=5)
        pygame.draw.rect(surface, SKIN_BASE, (right_arm_x-6, arm_y, 12, int(h*0.20)), border_radius=5)
        pygame.draw.rect(surface, PANTONE, (right_arm_x-7, arm_y-1, 14, 4), border_radius=2)
        pygame.draw.circle(surface, (30, 30, 30), (right_arm_x+12, arm_y-2), 5)

        # 立体阴影
        pygame.draw.ellipse(surface, SKIN_SHADOW, (head_center[0]-head_r*0.85, head_center[1]-head_r*0.8, head_r*1.7, head_r*1.25), 3)

    def _draw_godzilla(self, surface):
        """绘制哥斯拉电影特效皮肤"""
        time = pygame.time.get_ticks() * 0.0015
        pulse = 1.0 + math.sin(time * 3.2) * 0.08
        w = int(self.width * 1.95)
        h = int(self.height * 1.8)
        x = int(self.x - w * 0.5)
        y = int(self.y - h)

        body_color = (18, 28, 24)
        body_shadow = (8, 12, 10)
        scale_mid = (28, 44, 38)
        scale_high = (95, 140, 150)
        plate_color = (60, 135, 215)
        plate_glow = (185, 245, 255)
        mouth_inner = (230, 250, 255)

        # 尾巴
        tail = [
            (x + w * 0.82, y + h * 0.52),
            (x + w * 1.12, y + h * 0.46),
            (x + w * 1.26, y + h * 0.62),
            (x + w * 0.98, y + h * 0.72)
        ]
        pygame.draw.polygon(surface, body_shadow, [(int(px), int(py)) for px, py in tail])
        pygame.draw.polygon(surface, body_color, [(int(px), int(py)) for px, py in tail])

        # 身体
        body_rect = pygame.Rect(int(x + w * 0.08), int(y + h * 0.18), int(w * 0.65), int(h * 0.56))
        pygame.draw.ellipse(surface, body_shadow, body_rect)
        pygame.draw.ellipse(surface, body_color, body_rect.inflate(-int(w * 0.03), -int(h * 0.03)))

        # 前腿与后腿
        left_leg = pygame.Rect(int(x + w * 0.16), int(y + h * 0.62), int(w * 0.20), int(h * 0.30))
        right_leg = pygame.Rect(int(x + w * 0.42), int(y + h * 0.68), int(w * 0.22), int(h * 0.27))
        pygame.draw.ellipse(surface, body_shadow, left_leg)
        pygame.draw.ellipse(surface, body_color, left_leg.inflate(int(w * 0.02), int(h * 0.04)))
        pygame.draw.ellipse(surface, body_shadow, right_leg)
        pygame.draw.ellipse(surface, body_color, right_leg.inflate(int(w * 0.02), int(h * 0.03)))

        # 胸部和肩部肌理
        for i in range(4):
            shade = int(body_color[0] + (body_shadow[0] - body_color[0]) * (i / 5))
            pygame.draw.ellipse(surface,
                               (shade, shade, shade),
                               (body_rect.x + int(w * 0.04) + i * 3,
                                body_rect.y + int(h * 0.03) + i * 2,
                                int(body_rect.width * 0.92) - i * 6,
                                int(body_rect.height * 0.34)))

        # 头部
        head_center = (int(x + w * 0.18), int(y + h * 0.30))
        head_r = int(w * 0.22)
        for r in range(head_r, 0, -4):
            shade = max(0, body_shadow[0] + int((head_r - r) * 0.8))
            pygame.draw.circle(surface, (shade, shade, shade), head_center, r)
        pygame.draw.circle(surface, body_color, head_center, int(head_r * 0.92))
        pygame.draw.circle(surface, scale_mid, (head_center[0] + int(head_r * 0.05), head_center[1] - int(head_r * 0.08)), int(head_r * 0.26))

        # 眼睛
        eye_x = head_center[0] + int(head_r * 0.05)
        eye_y = head_center[1] - int(head_r * 0.08)
        pygame.draw.circle(surface, (180, 250, 255), (eye_x, eye_y), int(head_r * 0.08))
        pygame.draw.circle(surface, (18, 30, 30), (eye_x, eye_y), int(head_r * 0.03))

        # 口鼻与牙齿
        mouth_y = head_center[1] + int(head_r * 0.18)
        pygame.draw.arc(surface, (90, 100, 120),
                        (head_center[0] - int(head_r * 0.28), mouth_y - int(head_r * 0.08), int(head_r * 0.56), int(head_r * 0.28)),
                        math.pi * 1.05, math.pi * 1.95, 3)
        teeth = [
            (head_center[0] + int(head_r * 0.06), mouth_y - int(head_r * 0.03)),
            (head_center[0] + int(head_r * 0.18), mouth_y + int(head_r * 0.02)),
            (head_center[0] + int(head_r * 0.28), mouth_y - int(head_r * 0.02))
        ]
        for i in range(4):
            tx = head_center[0] - int(head_r * 0.15) + i * int(head_r * 0.15)
            pygame.draw.polygon(surface, (240, 240, 235), [(tx, mouth_y), (tx + int(head_r * 0.05), mouth_y - int(head_r * 0.12)), (tx + int(head_r * 0.08), mouth_y)])

        # 背脊板与放射光
        plate_count = 8
        for i in range(plate_count):
            px = x + w * (0.18 + i * 0.095)
            py = y + h * (0.18 + i * 0.11)
            plate_h = int(h * (0.14 + 0.06 * math.sin(time * 3 + i)))
            plate = [(px, py), (px - int(w * 0.03), py + plate_h), (px + int(w * 0.03), py + plate_h)]
            pygame.draw.polygon(surface, plate_color, [(int(px), int(py)) for px, py in plate])
            glow_surf = pygame.Surface((int(w * 0.08), plate_h + 12), pygame.SRCALPHA)
            pygame.draw.polygon(glow_surf, (plate_glow[0], plate_glow[1], plate_glow[2], 170), [(int(w * 0.04), 6), (6, plate_h + 6), (int(w * 0.08) - 6, plate_h + 6)])
            surface.blit(glow_surf, (int(px - w * 0.04), int(py - 4)), special_flags=pygame.BLEND_RGBA_ADD)

        # 吐息特效
        breath_len = int(w * 1.4)
        breath_h = int(h * 0.18)
        breath_surf = pygame.Surface((breath_len, breath_h * 2), pygame.SRCALPHA)
        for by in range(breath_surf.get_height()):
            rel = by / float(breath_surf.get_height())
            width = int(breath_len * (0.55 + 0.45 * (1 - rel)))
            alpha = int(220 * (1 - rel ** 1.3))
            color = (
                int(mouth_inner[0] * (1 - rel) + 60 * rel),
                int(mouth_inner[1] * (1 - rel) + 150 * rel),
                int(mouth_inner[2] * (1 - rel) + 220 * rel),
                alpha)
            pygame.draw.line(breath_surf, color, (0, by), (width, by), max(1, int(breath_h * 0.24)))

        for i in range(5):
            sx = int(breath_len * (0.12 + i * 0.14) + math.sin(time * 4 + i) * 6)
            sy = int(breath_h * 0.8 + math.cos(time * 2 + i) * 4 + i * 2)
            pygame.draw.line(breath_surf, (200, 240, 255, 180), (sx, sy), (sx + int(breath_len * 0.18), sy - int(breath_h * 0.18)), 2)

        mouth_x = head_center[0] + int(head_r * 0.68)
        surface.blit(breath_surf, (mouth_x, mouth_y - int(breath_h * 0.8)), special_flags=pygame.BLEND_RGBA_ADD)
        glow_surf = pygame.Surface((int(breath_h * 2.3), int(breath_h * 2.3)), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (220, 255, 255, 140), (int(breath_h * 1.15), int(breath_h * 1.15)), int(breath_h * 1.1))
        surface.blit(glow_surf, (mouth_x - int(breath_h * 0.4), mouth_y - int(breath_h * 0.9)), special_flags=pygame.BLEND_RGBA_ADD)

        # 皮肤纹理和鳞片质感
        for i in range(8):
            sx = int(x + w * 0.12 + i * w * 0.11)
            sy = int(y + h * 0.30 + (i % 2) * h * 0.04)
            pygame.draw.line(surface, scale_mid, (sx, sy), (sx + int(w * 0.10), sy + int(h * 0.02)), 2)
            pygame.draw.circle(surface, scale_high, (sx + int(w * 0.03), sy + int(h * 0.01)), 2)

    def _draw_ultraman_jump_effect(self, surface):
        """绘制奥特曼跳跃飞行特效"""
        # 飞行轨迹光效
        trail_length = 15
        for i in range(trail_length):
            alpha = 255 - i * 15
            size = max(2, 8 - i // 3)
            offset_y = i * 8
            # 银白色光点轨迹
            color_val = min(255, max(0, int(200 + alpha * 0.2)))
            pygame.draw.circle(surface, (color_val, color_val, 255),
                             (int(self.x), int(self.y + offset_y)), size)

        # 奥特飞行姿势的光芒
        glow_radius = 25
        for r in range(glow_radius, 0, -5):
            intensity = int(50 + (glow_radius - r) * 3)
            pygame.draw.circle(surface, (intensity, intensity, 255),
                             (int(self.x), int(self.y - self.height // 2)), r, 1)

        # 飞行时的能量粒子
        time_ms = pygame.time.get_ticks()
        for i in range(6):
            angle = (time_ms * 0.005 + i * math.pi / 3) % (2 * math.pi)
            particle_x = self.x + math.cos(angle) * 20
            particle_y = self.y - self.height // 2 + math.sin(angle) * 15
            particle_size = int(3 + abs(math.sin(time_ms * 0.01 + i)) * 3)
            pygame.draw.circle(surface, (200, 220, 255),
                             (int(particle_x), int(particle_y)), particle_size)

    def _draw_3d_circle(self, surface, center, radius, base_color, shadow_color, highlight_color, border_width=0):
        """绘制3D立体圆形（球体效果）"""
        cx, cy = center
        # 阴影层（右下角）
        pygame.draw.circle(surface, shadow_color, (cx + 2, cy + 2), radius)
        # 主体
        pygame.draw.circle(surface, base_color, center, radius)
        # 高光（左上角）
        highlight_offset = radius // 3
        pygame.draw.circle(surface, highlight_color,
                          (cx - highlight_offset, cy - highlight_offset), radius // 2)
        # 边框
        if border_width > 0:
            pygame.draw.circle(surface, shadow_color, center, radius, border_width)

    def _draw_3d_ellipse(self, surface, rect, base_color, shadow_color, highlight_color, border_width=0):
        """绘制3D立体椭圆"""
        x, y, w, h = rect
        # 阴影
        pygame.draw.ellipse(surface, shadow_color, (x + 2, y + 2, w, h))
        # 主体
        pygame.draw.ellipse(surface, base_color, (x, y, w, h))
        # 高光
        pygame.draw.ellipse(surface, highlight_color,
                           (x + w//4, y + h//4, w//2, h//3))
        if border_width > 0:
            pygame.draw.ellipse(surface, shadow_color, (x, y, w, h), border_width)

    def _draw_3d_rect(self, surface, rect, base_color, shadow_color, highlight_color, border_radius=0):
        """绘制3D立体矩形"""
        x, y, w, h = rect if isinstance(rect, (list, tuple)) else (rect.x, rect.y, rect.w, rect.h)
        # 阴影层
        shadow_rect = pygame.Rect(x + 3, y + 3, w, h)
        pygame.draw.rect(surface, shadow_color, shadow_rect, border_radius=border_radius)
        # 主体
        main_rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(surface, base_color, main_rect, border_radius=border_radius)
        # 顶部高光
        highlight_rect = pygame.Rect(x + 2, y + 2, w - 4, h // 3)
        pygame.draw.rect(surface, highlight_color, highlight_rect, border_radius=max(0, border_radius - 2))
        # 边框
        pygame.draw.rect(surface, shadow_color, main_rect, border_radius=border_radius, width=2)

    def _draw_spongebob(self, surface):
        """绘制3D海绵宝宝皮肤 - 增强版"""
        w = self.width * (2 - self.squash)
        h = self.height * self.squash
        x = self.x - w // 2
        y = self.y - h

        # 动态光影 - 根据时间变化
        time = pygame.time.get_ticks() * 0.001
        light_intensity = abs(math.sin(time * 0.5))

        # 3D颜色定义 - 动态光影
        YELLOW_BASE = (255, 220, 50)
        YELLOW_DARK = (200, 170, 30)
        YELLOW_LIGHT = (255, 240, 100 + int(20 * light_intensity))
        YELLOW_HIGHLIGHT = (255, 250, 150)

        # 渐变孔洞颜色
        HOLE_COLORS = [(180, 150, 30), (160, 130, 25), (200, 170, 40)]

        # ===== 身体多层渐变效果 =====
        body_layers = 8
        for i in range(body_layers):
            ratio = i / body_layers
            layer_color = (
                int(YELLOW_DARK[0] + (YELLOW_BASE[0] - YELLOW_DARK[0]) * ratio),
                int(YELLOW_DARK[1] + (YELLOW_BASE[1] - YELLOW_DARK[1]) * ratio),
                int(YELLOW_DARK[2] + (YELLOW_BASE[2] - YELLOW_DARK[2]) * ratio)
            )
            layer_rect = pygame.Rect(
                int(x) + i, int(y) + i,
                int(w) - i * 2, int(h) - i * 2
            )
            pygame.draw.rect(surface, layer_color, layer_rect, border_radius=8-i)

        # 外边框
        pygame.draw.rect(surface, YELLOW_DARK,
                        (int(x), int(y), int(w), int(h)),
                        border_radius=8, width=2)

        # 海绵孔洞 - 3D凹陷效果
        holes = [
            (0.25, 0.15, 8, 0), (0.72, 0.12, 6, 1),
            (0.18, 0.35, 7, 2), (0.68, 0.38, 9, 0),
            (0.35, 0.55, 6, 1), (0.78, 0.52, 5, 2),
            (0.15, 0.70, 5, 0), (0.82, 0.72, 6, 1)
        ]
        for hx, hy, hr, color_idx in holes:
            hole_x = int(x + w * hx)
            hole_y = int(y + h * hy)
            hole_color = HOLE_COLORS[color_idx]

            # 孔洞阴影（内陷效果）
            pygame.draw.circle(surface, (max(0, hole_color[0]-30), max(0, hole_color[1]-30), max(0, hole_color[2]-30)),
                             (hole_x+2, hole_y+2), hr)
            # 孔洞主体
            pygame.draw.circle(surface, hole_color, (hole_x, hole_y), hr)
            # 孔洞高光边缘
            pygame.draw.circle(surface, YELLOW_HIGHLIGHT, (hole_x-1, hole_y-1), hr, 2)

        face_y = y + h * 0.15 + self.face_offset

        # ===== 高级3D眼睛系统 =====
        eye_y = int(face_y + h * 0.20)
        left_eye = (int(x + w * 0.35), eye_y)
        right_eye = (int(x + w * 0.65), eye_y)
        eye_radius = int(w * 0.15)

        # 眼睛外轮廓 - 玻璃质感
        for eye_pos in [left_eye, right_eye]:
            # 眼白阴影
            pygame.draw.circle(surface, (200, 200, 200), (eye_pos[0]+2, eye_pos[1]+2), eye_radius)
            # 眼白主体 - 渐变效果
            for r in range(eye_radius, 0, -2):
                ratio = r / eye_radius
                color = (int(255 - 10 * ratio), int(255 - 10 * ratio), int(255 - 5 * ratio))
                pygame.draw.circle(surface, color, eye_pos, r)
            # 眼白高光
            pygame.draw.ellipse(surface, (255, 255, 255),
                              (eye_pos[0]-eye_radius//2, eye_pos[1]-eye_radius//2,
                               eye_radius, eye_radius//2))

        # 眼球 - 跟随速度的偏移
        pupil_offset = min(self.vx * 0.3, 4)
        for ex, ey in [left_eye, right_eye]:
            # 虹膜
            iris_x = int(ex + pupil_offset)
            pygame.draw.circle(surface, EYE_BLUE, (iris_x, ey), eye_radius // 2)
            # 虹膜渐变
            for r in range(eye_radius // 2, 0, -1):
                ratio = r / (eye_radius // 2)
                color = (int(100 + 50 * ratio), int(180 + 40 * ratio), int(255))
                pygame.draw.circle(surface, color, (iris_x, ey), r)
            # 瞳孔
            pygame.draw.circle(surface, BLACK, (iris_x, ey), eye_radius // 4)
            # 眼睛反光（玻璃质感）
            pygame.draw.circle(surface, WHITE, (iris_x - 3, ey - 3), 4)
            pygame.draw.circle(surface, (200, 230, 255), (iris_x - 2, ey - 2), 2)

        # 睫毛 - 更精致的立体效果
        for ex, ey in [left_eye, right_eye]:
            for angle_offset in [-35, 0, 35]:
                angle_rad = math.radians(angle_offset - 90)
                start = (int(ex + math.cos(angle_rad) * eye_radius),
                        int(ey + math.sin(angle_rad) * eye_radius))
                end = (int(ex + math.cos(angle_rad) * (eye_radius + 12)),
                      int(ey + math.sin(angle_rad) * (eye_radius + 12)))
                # 多层睫毛效果
                pygame.draw.line(surface, (30, 30, 30),
                               (start[0]+1, start[1]+1), (end[0]+1, end[1]+1), 4)
                pygame.draw.line(surface, BLACK, start, end, 2)
                pygame.draw.line(surface, (80, 80, 80), start, end, 1)

        # ===== 3D鼻子 - 球体效果 =====
        nose_x = int(x + w * 0.5)
        nose_y = int(face_y + h * 0.35)
        nose_w, nose_h = 14, 18

        # 鼻子阴影
        pygame.draw.ellipse(surface, YELLOW_DARK, (nose_x-nose_w//2+2, nose_y-nose_h//2+2, nose_w, nose_h))
        # 鼻子主体 - 立体渐变
        for i in range(3):
            offset = i
            color = (
                min(255, max(0, YELLOW_BASE[0] + i * 10)),
                min(255, max(0, YELLOW_BASE[1] + i * 10)),
                min(255, max(0, YELLOW_BASE[2] + i * 5))
            )
            pygame.draw.ellipse(surface, color,
                              (nose_x-nose_w//2-offset, nose_y-nose_h//2-offset, nose_w+offset*2, nose_h+offset*2))
        # 鼻子高光
        pygame.draw.ellipse(surface, YELLOW_HIGHLIGHT,
                          (nose_x-nose_w//4, nose_y-nose_h//3, nose_w//2, nose_h//3))

        # ===== 微笑嘴巴 - 贝塞尔曲线效果 =====
        mouth_y = int(face_y + h * 0.50)
        mouth_width = int(w * 0.45)

        # 嘴巴阴影
        points = []
        for t in range(0, 101, 5):
            t = t / 100
            mx = int(x + w * 0.275 + mouth_width * t)
            my = int(mouth_y + 8 * math.sin(t * math.pi))
            points.append((mx+2, my+2))
        if len(points) > 1:
            pygame.draw.lines(surface, (100, 80, 0), False, points, 5)

        # 嘴巴主体
        points = []
        for t in range(0, 101, 5):
            t = t / 100
            mx = int(x + w * 0.275 + mouth_width * t)
            my = int(mouth_y + 8 * math.sin(t * math.pi))
            points.append((mx, my))
        if len(points) > 1:
            pygame.draw.lines(surface, (80, 40, 20), False, points, 3)

        # ===== 立体腮红 =====
        cheek_y = int(face_y + h * 0.40)
        for cx in [int(x + w * 0.15), int(x + w * 0.85)]:
            # 腮红阴影
            pygame.draw.circle(surface, (220, 120, 120), (cx+1, cheek_y+1), 8)
            # 腮红渐变
            for r in range(8, 3, -1):
                ratio = r / 8
                color = (int(255 * ratio + 200 * (1-ratio)),
                        int(150 * ratio + 100 * (1-ratio)),
                        int(150 * ratio + 100 * (1-ratio)))
                pygame.draw.circle(surface, color, (cx, cheek_y), r)
            # 腮红高光
            pygame.draw.circle(surface, (255, 200, 200), (cx-2, cheek_y-2), 3)

        # ===== 3D牙齿系统 =====
        tooth_w, tooth_h = 10, 14
        tooth_y = mouth_y + 8

        for offset in [-tooth_w-2, 2]:
            tx = nose_x + offset
            # 牙齿阴影
            pygame.draw.rect(surface, (180, 180, 180),
                           (tx+1, tooth_y+1, tooth_w, tooth_h), border_radius=2)
            # 牙齿主体 - 渐变白色
            for i in range(tooth_h):
                ratio = i / tooth_h
                color = (int(255 - 20 * ratio), int(255 - 15 * ratio), int(255 - 10 * ratio))
                pygame.draw.line(surface, color,
                               (tx, tooth_y + i), (tx + tooth_w - 1, tooth_y + i))
            # 牙齿边框
            pygame.draw.rect(surface, (100, 100, 100),
                           (tx, tooth_y, tooth_w, tooth_h), 1, border_radius=2)
            # 牙齿高光
            pygame.draw.line(surface, WHITE, (tx+2, tooth_y+2), (tx+tooth_w-3, tooth_y+2), 2)

        # ===== 3D裤子 - 纹理细节 =====
        pants_h = h * 0.30
        pants_y = y + h - pants_h

        # 裤子主体 - 渐变棕色
        for i in range(int(pants_h)):
            ratio = i / pants_h
            color = (
                int(139 - 30 * ratio),
                int(69 - 20 * ratio),
                int(19 - 10 * ratio)
            )
            pygame.draw.line(surface, color,
                           (int(x), int(pants_y + i)),
                           (int(x + w), int(pants_y + i)))

        # 裤子边框
        pygame.draw.rect(surface, (100, 50, 10),
                        (int(x), int(pants_y), int(w), int(pants_h)),
                        border_radius=5, width=2)

        # 裤腰带 - 金属质感
        belt_y = int(pants_y + pants_h * 0.25)
        for i in range(4):
            belt_x = int(x + w * 0.15 + i * w * 0.23)
            # 腰带阴影
            pygame.draw.rect(surface, (20, 20, 20),
                           (belt_x+1, belt_y+1, 12, 10), border_radius=3)
            # 腰带金属渐变
            for j in range(10):
                ratio = j / 10
                color = (int(40 + 20 * abs(0.5 - ratio) * 2),) * 3
                pygame.draw.line(surface, color,
                               (belt_x, belt_y + j), (belt_x + 11, belt_y + j))
            pygame.draw.rect(surface, (20, 20, 20),
                           (belt_x, belt_y, 12, 10), 1, border_radius=3)

        # ===== 3D衬衫 =====
        shirt_h = h * 0.10
        shirt_y = pants_y - shirt_h

        # 衬衫渐变
        for i in range(int(shirt_h)):
            ratio = i / shirt_h
            color = (
                int(255 - 30 * ratio),
                int(255 - 30 * ratio),
                int(255 - 20 * ratio)
            )
            pygame.draw.line(surface, color,
                           (int(x), int(shirt_y + i)),
                           (int(x + w), int(shirt_y + i)))

        pygame.draw.rect(surface, (200, 200, 200),
                        (int(x), int(shirt_y), int(w), int(shirt_h)),
                        border_radius=2, width=1)

        # ===== 3D领带 - 丝绸质感 =====
        tie_points = [
            (nose_x, int(shirt_y) + 1),
            (nose_x - 8, int(shirt_y + shirt_h * 0.5)),
            (nose_x, int(shirt_y + shirt_h) - 2),
            (nose_x + 8, int(shirt_y + shirt_h * 0.5))
        ]
        # 领带阴影
        shadow_pts = [(p[0]+2, p[1]+2) for p in tie_points]
        pygame.draw.polygon(surface, (150, 30, 30), shadow_pts)
        # 领带主体 - 渐变红色
        pygame.draw.polygon(surface, (200, 50, 50), tie_points)
        # 领带高光（丝绸反光）
        pygame.draw.polygon(surface, (255, 100, 100),
                          [tie_points[0], (nose_x-4, tie_points[1][1]),
                           (nose_x, tie_points[2][1]-2)])

        # ===== 3D腿和脚 =====
        leg_w, leg_h = 8, 20
        left_leg_x = int(x + w * 0.30)
        right_leg_x = int(x + w * 0.70)
        leg_y = int(y + h)

        for lx in [left_leg_x, right_leg_x]:
            # 腿部阴影
            pygame.draw.rect(surface, YELLOW_DARK,
                            (lx - leg_w//2 + 2, leg_y + 2, leg_w, leg_h), border_radius=3)
            # 腿部主体 - 圆柱效果
            for i in range(leg_w):
                ratio = abs(i - leg_w//2) / (leg_w//2)
                color = (
                    int(YELLOW_BASE[0] - 30 * ratio),
                    int(YELLOW_BASE[1] - 30 * ratio),
                    int(YELLOW_BASE[2] - 20 * ratio)
                )
                pygame.draw.line(surface, color,
                               (lx - leg_w//2 + i, leg_y),
                               (lx - leg_w//2 + i, leg_y + leg_h))

        # ===== 3D袜子 =====
        sock_h = 12
        for lx in [left_leg_x, right_leg_x]:
            sock_y = leg_y + leg_h - sock_h
            # 袜子主体
            pygame.draw.rect(surface, WHITE,
                            (lx - leg_w//2 - 1, sock_y, leg_w + 2, sock_h), border_radius=2)
            # 条纹
            for stripe_y in [sock_y + 3, sock_y + 7]:
                pygame.draw.rect(surface, (255, 80, 80),
                                (lx - leg_w//2 - 1, stripe_y, leg_w + 2, 3))
            # 袜子边缘
            pygame.draw.rect(surface, (200, 200, 200),
                            (lx - leg_w//2 - 1, sock_y, leg_w + 2, sock_h), 1, border_radius=2)

        # ===== 3D鞋子 =====
        for lx in [left_leg_x, right_leg_x]:
            shoe_y = leg_y + leg_h
            # 鞋子阴影
            pygame.draw.ellipse(surface, (15, 15, 15),
                               (lx - 13, shoe_y + 3, 26, 16))
            # 鞋子主体 - 皮革质感
            for i in range(12):
                ratio = i / 12
                color = (int(40 + 20 * ratio), int(40 + 20 * ratio), int(40 + 20 * ratio))
                pygame.draw.ellipse(surface, color,
                                  (lx - 12 + i//3, shoe_y + i//4, 24 - i//2, 12 - i//4))
            # 鞋子高光
            pygame.draw.ellipse(surface, (80, 80, 80),
                               (lx - 8, shoe_y + 2, 10, 5))

    def get_feet_pos(self):
        return (self.x, self.y)


# ========== 6. 平台与移动平台 ==========
# 平台类、移动平台、季节特效与碰撞检测

class Platform:
    """季节主题平台"""
    def __init__(self, x, y, width=120, height=40, season=None):
        self.x = float(x)
        self.y = float(y)
        self.width = float(width)
        self.height = float(height)

        # 随机分配季节（如果未指定）
        self.season = season if season else random.choice(SEASONS)

        # 季节特效粒子
        self.particles = []
        self._init_season_particles()

        # 碰撞箱与表面纹理（用于更可靠的碰撞检测与更高颗粒度视觉）
        # collision_padding 以像素为单位（按 UI 缩放）
        self.collision_padding = s(8)
        self.update_collision_rect()
        self._init_surface_texture()

        # 非洲之星钻石标记
        self.has_african_star = False

        # 动画时间
        self.anim_time = random.random() * 6.28

    def _init_season_particles(self):
        """初始化季节特效粒子"""
        if self.season == SEASON_SPRING:
            # 春天 - 樱花花瓣
            for _ in range(random.randint(4, 8)):
                self.particles.append({
                    'x': random.randint(0, int(self.width)),
                    'y': random.randint(-s(20), 0),
                    'size': int(random.randint(3, 6) * UI_SCALE),
                    'speed_y': random.uniform(0.3, 0.8) * UI_SCALE,
                    'sway': random.uniform(0, 6.28),
                    'sway_speed': random.uniform(0.02, 0.05),
                    'color': random.choice([(255, 192, 203), (255, 218, 224), (255, 160, 180)])
                })
        elif self.season == SEASON_SUMMER:
            # 夏天 - 萤火虫/光点
            for _ in range(random.randint(5, 10)):
                self.particles.append({
                    'x': random.randint(0, int(self.width)),
                    'y': random.randint(-s(15), s(5)),
                    'size': int(random.randint(2, 4) * UI_SCALE),
                    'phase': random.uniform(0, 6.28),
                    'speed': random.uniform(0.02, 0.04) * UI_SCALE
                })
        elif self.season == SEASON_AUTUMN:
            # 秋天 - 落叶
            for _ in range(random.randint(3, 6)):
                self.particles.append({
                    'x': random.randint(0, int(self.width)),
                    'y': random.randint(-s(20), 0),
                    'size': int(random.randint(5, 8) * UI_SCALE),
                    'rotation': random.uniform(0, 6.28),
                    'rot_speed': random.uniform(-0.05, 0.05),
                    'speed_y': random.uniform(0.5, 1.0) * UI_SCALE,
                    'drift': random.uniform(-0.5, 0.5) * UI_SCALE,
                    'color': random.choice([(205, 133, 63), (210, 105, 30), (180, 120, 40), (220, 160, 60)])
                })
        elif self.season == SEASON_WINTER:
            # 冬天 - 雪花
            for _ in range(random.randint(6, 12)):
                self.particles.append({
                    'x': random.randint(0, int(self.width)),
                    'y': random.randint(-s(25), 0),
                    'size': int(random.randint(2, 5) * UI_SCALE),
                    'speed_y': random.uniform(0.8, 1.5) * UI_SCALE,
                    'sway': random.uniform(0, 6.28),
                    'sway_speed': random.uniform(0.03, 0.08),
                    'crystal_shape': random.choice([0, 1, 2])  # 不同雪花形状
                })

    def update_collision_rect(self):
        """更新平台的碰撞矩形（在平台移动或尺寸变化时调用）"""
        pad = int(self.collision_padding)
        try:
            self.collision_rect = pygame.Rect(int(self.x - pad), int(self.y - pad), int(self.width + pad * 2), int(self.height + pad * 2))
        except Exception:
            # 保底值，避免未初始化时崩溃
            self.collision_rect = pygame.Rect(int(self.x), int(self.y), int(self.width), int(self.height))

    def _init_surface_texture(self):
        """初始化平台表面的小颗粒（可用于表现沙粒/草丛/雪粒等）"""
        rnd = random.Random(int(self.x) ^ int(self.y) ^ int(self.width))
        self.texture_points = []
        count = max(4, int(self.width // 12))
        for _ in range(count):
            tx = int(rnd.uniform(0, max(1, self.width)))
            ty = int(rnd.uniform(0, max(1, self.height * 0.5)))
            size = max(1, int(rnd.uniform(1, 3) * max(1.0, UI_SCALE)))
            color_map = {
                SEASON_SPRING: [(255,192,203), (255,218,224)],
                SEASON_SUMMER: [(200,255,180), (170,230,140)],
                SEASON_AUTUMN: [(210,160,100), (180,130,80)],
                SEASON_WINTER: [(240,250,255), (220,240,250)]
            }
            color = rnd.choice(color_map.get(self.season, [(200,200,200)]))
            self.texture_points.append({'x': tx, 'y': ty, 'r': size, 'color': color})

    def update(self, time_ms):
        """更新季节动画"""
        self.anim_time += 0.016

        if self.season == SEASON_SPRING:
            # 樱花飘落动画
            for p in self.particles:
                p['y'] += p['speed_y']
                p['sway'] += p['sway_speed']
                p['x'] += math.sin(p['sway']) * 0.5
                if p['y'] > self.height + s(10):
                    p['y'] = -s(10)
                    p['x'] = random.randint(0, int(self.width))

        elif self.season == SEASON_SUMMER:
            # 萤火虫闪烁
            for p in self.particles:
                p['phase'] += p['speed']

        elif self.season == SEASON_AUTUMN:
            # 落叶飘落旋转
            for p in self.particles:
                p['y'] += p['speed_y']
                p['x'] += p['drift']
                p['rotation'] += p['rot_speed']
                if p['y'] > self.height + s(10):
                    p['y'] = -s(10)
                    p['x'] = random.randint(0, int(self.width))

        elif self.season == SEASON_WINTER:
            # 雪花飘落
            for p in self.particles:
                p['y'] += p['speed_y']
                p['sway'] += p['sway_speed']
                p['x'] += math.sin(p['sway']) * 0.8
                if p['y'] > self.height + s(10):
                    p['y'] = -s(10)
                    p['x'] = random.randint(0, int(self.width))

        # 确保碰撞箱与当前平台位置保持一致
        try:
            self.update_collision_rect()
        except Exception:
            pass

    def draw(self, surface, is_target=False, time_ms=0):
        """绘制季节主题平台"""
        # 根据季节选择颜色
        if AFRICAN_HELL_MODE:
            base_color = (180, 30, 20) if not is_target else (220, 70, 40)
            dark_color = (120, 10, 10)
            border_color = (100, 0, 0)
            highlight_color = (255, 140, 80)
        elif self.season == SEASON_SPRING:
            # 春天 - 粉色草地
            base_color = (144, 238, 144) if not is_target else (255, 182, 193)
            dark_color = (100, 180, 100)
            border_color = (85, 150, 85)
            highlight_color = (200, 255, 200)
        elif self.season == SEASON_SUMMER:
            # 夏天 - 翠绿草地
            base_color = (34, 139, 34) if not is_target else (50, 205, 50)
            dark_color = (20, 100, 20)
            border_color = (15, 80, 15)
            highlight_color = (100, 200, 100)
        elif self.season == SEASON_AUTUMN:
            # 秋天 - 金黄色落叶
            base_color = (205, 133, 63) if not is_target else (218, 165, 32)
            dark_color = (160, 100, 40)
            border_color = (130, 80, 30)
            highlight_color = (255, 200, 100)
        elif self.season == SEASON_WINTER:
            # 冬天 - 冰雪蓝白
            base_color = (176, 224, 230) if not is_target else (200, 240, 255)
            dark_color = (120, 180, 200)
            border_color = (100, 160, 180)
            highlight_color = (230, 250, 255)
        else:
            base_color = (100, 180, 255)
            dark_color = (60, 140, 200)
            border_color = (50, 130, 180)
            highlight_color = (180, 220, 255)

        # 平台主体
        pygame.draw.rect(surface, base_color,
                        (int(self.x), int(self.y), int(self.width), int(self.height)),
                        border_radius=8)
        pygame.draw.rect(surface, border_color,
                        (int(self.x), int(self.y), int(self.width), int(self.height)),
                        border_radius=8, width=2)

        # 表面颗粒 - 提高平台颗粒度与视觉细节
        try:
            for t in self.texture_points:
                px = int(self.x + t['x'])
                py = int(self.y + t['y'])
                pygame.draw.circle(surface, t['color'], (px, py), max(1, int(t['r'])))
        except Exception:
            pass

        # 季节特效绘制
        if self.season == SEASON_SPRING:
            self._draw_spring_effect(surface, dark_color, highlight_color)
        elif self.season == SEASON_SUMMER:
            self._draw_summer_effect(surface, highlight_color)
        elif self.season == SEASON_AUTUMN:
            self._draw_autumn_effect(surface)
        elif self.season == SEASON_WINTER:
            self._draw_winter_effect(surface)

        # 高光
        pygame.draw.rect(surface, highlight_color,
                        (self.x + 5, self.y + 5, self.width - 10, 6),
                        border_radius=3)

        # 地狱模式时的岩浆层
        if AFRICAN_HELL_MODE:
            magma_top = pygame.Rect(int(self.x), int(self.y - s(8)), int(self.width), s(10))
            pygame.draw.rect(surface, (210, 50, 30), magma_top, border_radius=5)
            pygame.draw.rect(surface, (255, 150, 60), (int(self.x + s(4)), int(self.y - s(6)), int(self.width - s(8)), s(4)), border_radius=4)
            for drip_offset in (s(16), self.width / 2, self.width - s(18)):
                dx = int(self.x + drip_offset)
                start_y = int(self.y - s(4))
                end_y = int(self.y + s(10) + random.randint(0, 6))
                pygame.draw.line(surface, (255, 160, 80), (dx, start_y), (dx, end_y), max(1, s(2)))

            # 在平台前缘加入流动岩浆细线
            flow_count = 4
            for i in range(flow_count):
                px = int(self.x + s(10) + i * (self.width - s(20)) / max(1, flow_count - 1))
                flow_len = int(s(10) + abs(math.sin(self.anim_time + i * 1.3)) * s(8))
                flow_end = int(self.y + flow_len)
                color_mid = (255, 170, 90)
                pygame.draw.line(surface, (240, 120, 40), (px, int(self.y)), (px, flow_end), max(1, s(2)))
                pygame.draw.line(surface, color_mid, (px + 1, int(self.y + s(2))), (px + 1, flow_end - s(2)), max(1, s(1)))
                if random.random() < 0.3:
                    drip_y = int(self.y + flow_len - s(4))
                    pygame.draw.circle(surface, (255, 190, 110), (px, drip_y), max(1, s(2)))

        # 非洲之星钻石实体
        if getattr(self, 'has_african_star', False):
            cx = int(self.x + self.width / 2)
            cy = int(self.y - s(10))
            diamond_color = (80, 170, 255)
            outer = [(cx, cy - s(10)), (cx + s(8), cy), (cx, cy + s(10)), (cx - s(8), cy)]
            pygame.draw.polygon(surface, diamond_color, outer)
            pygame.draw.polygon(surface, (140, 210, 255), [(cx, cy - s(7)), (cx + s(5), cy), (cx, cy + s(7)), (cx - s(5), cy)])
            pygame.draw.line(surface, (255, 255, 255), (cx, cy - s(10)), (cx, cy + s(10)), 1)
            pygame.draw.line(surface, (255, 255, 255), (cx - s(8), cy), (cx + s(8), cy), 1)
            pygame.draw.circle(surface, (220, 240, 255), (cx, cy - s(2)), 3)

    def _draw_spring_effect(self, surface, dark_color, highlight_color):
        """绘制春天樱花特效"""
        # 草地纹理
        for i in range(0, int(self.width), 8):
            grass_h = 3 + int(math.sin(self.anim_time * 2 + i * 0.1) * 2)
            pygame.draw.line(surface, dark_color,
                           (self.x + i, self.y + self.height),
                           (self.x + i, self.y + self.height + grass_h), 2)

        # 飘落的樱花花瓣
        for p in self.particles:
            px = self.x + p['x']
            py = self.y + p['y']
            # 花瓣形状（椭圆）
            pygame.draw.ellipse(surface, p['color'],
                              (int(px - p['size']), int(py - p['size']//2),
                               p['size'] * 2, p['size']))

    def _draw_summer_effect(self, surface, highlight_color):
        """绘制夏天萤火虫特效"""
        # 草地纹理（更浓密）
        for i in range(0, int(self.width), 5):
            grass_h = 4 + int(math.sin(self.anim_time * 3 + i * 0.15) * 2)
            pygame.draw.line(surface, (20, 100, 20),
                           (self.x + i, self.y + self.height),
                           (self.x + i + 2, self.y + self.height + grass_h), 2)

        # 萤火虫闪烁光点
        for p in self.particles:
            glow = abs(math.sin(p['phase']))
            px = self.x + p['x']
            py = self.y + p['y']
            size = int(p['size'] + glow * 2)
            alpha_val = int(150 + glow * 105)

            # 发光效果
            pygame.draw.circle(surface, (alpha_val, 255, alpha_val),
                             (int(px), int(py)), size)
            pygame.draw.circle(surface, (200, 255, 200),
                             (int(px - 1), int(py - 1)), size // 2)

    def _draw_autumn_effect(self, surface):
        """绘制秋天落叶特效"""
        # 落叶堆纹理
        for i in range(0, int(self.width), 12):
            pile_y = self.y + self.height - 5 + int(math.sin(i * 0.2) * 3)
            pygame.draw.ellipse(surface, (180, 120, 40),
                              (self.x + i, pile_y, 8, 5))

        # 飘落的枫叶
        for p in self.particles:
            px = self.x + p['x']
            py = self.y + p['y']

            # 旋转的枫叶形状
            rot = p['rotation']
            points = []
            for angle in [0, 2.09, 4.18]:  # 三等分（三叶枫叶）
                rad = rot + angle
                # 叶片尖端
                tip_x = px + math.cos(rad) * p['size']
                tip_y = py + math.sin(rad) * p['size']
                # 叶片两侧
                side1_x = px + math.cos(rad - 0.5) * p['size'] * 0.5
                side1_y = py + math.sin(rad - 0.5) * p['size'] * 0.5
                side2_x = px + math.cos(rad + 0.5) * p['size'] * 0.5
                side2_y = py + math.sin(rad + 0.5) * p['size'] * 0.5

                points.extend([(side1_x, side1_y), (tip_x, tip_y), (side2_x, side2_y)])

            if len(points) >= 3:
                pygame.draw.polygon(surface, p['color'], points)
                pygame.draw.polygon(surface, (150, 100, 30), points, 1)

    def _draw_winter_effect(self, surface):
        """绘制冬天冰雪特效"""
        # 冰霜覆盖效果
        ice_color = (220, 240, 255)
        for i in range(0, int(self.width), 15):
            ice_y = self.y + int(math.sin(i * 0.1 + self.anim_time) * 2)
            pygame.draw.ellipse(surface, ice_color,
                              (self.x + i, ice_y, 10, 4))

        # 飘落的雪花
        for p in self.particles:
            px = self.x + p['x']
            py = self.y + p['y']
            size = p['size']

            # 不同形状的雪花
            if p['crystal_shape'] == 0:
                # 六边形雪花
                points = []
                for i in range(6):
                    angle = math.radians(i * 60)
                    points.append((px + math.cos(angle) * size, py + math.sin(angle) * size))
                pygame.draw.polygon(surface, (255, 255, 255), points)
            elif p['crystal_shape'] == 1:
                # 十字雪花
                pygame.draw.line(surface, (255, 255, 255),
                               (px - size, py), (px + size, py), 2)
                pygame.draw.line(surface, (255, 255, 255),
                               (px, py - size), (px, py + size), 2)
            else:
                # 圆点雪花
                pygame.draw.circle(surface, (255, 255, 255), (int(px), int(py)), size)

            # 雪花闪光
            if random.random() < 0.1:
                pygame.draw.circle(surface, (200, 240, 255), (int(px), int(py)), size + 2, 1)

    def get_center(self):
        return (self.x + self.width // 2, self.y)

    def contains_point(self, px, py, padding=8):
        """优化碰撞检测 - 使用预计算的碰撞矩形并支持额外宽松度（像素）"""
        try:
            pad = s(padding)
            rect = self.collision_rect.inflate(pad * 2, pad * 2)
            return rect.collidepoint(int(px), int(py))
        except Exception:
            # 回退到旧版逻辑，避免因碰撞箱异常导致崩溃
            return (self.x - padding <= px <= self.x + self.width + padding and
                    self.y - padding * 2 <= py <= self.y + self.height + padding)


class MovingPlatform(Platform):
    """可移动平台 - 跳上去增加蓄力点数"""
    def __init__(self, x, y, width=120, height=40, season=None, speed_multiplier=1.0):
        super().__init__(x, y, width, height, season)
        self.start_x = x
        # 按像素缩放移动范围与速度
        self.move_range = s(random.randint(50, 150))  # 移动范围
        self.speed = random.uniform(1, 3) * UI_SCALE * speed_multiplier  # 移动速度
        self.direction = 1  # 移动方向
        self.bonus_power = random.randint(10, 30)  # 奖励蓄力点数
        self.collected = False  # 是否已经收集过奖励

    def update(self, time_ms):
        """更新移动平台位置"""
        super().update(time_ms)

        # 左右移动
        self.x += self.speed * self.direction

        # 边界检测，改变方向
        if self.x > self.start_x + self.move_range:
            self.direction = -1
        elif self.x < self.start_x - self.move_range:
            self.direction = 1

        # 同步碰撞箱
        try:
            self.update_collision_rect()
        except Exception:
            pass

    def draw(self, surface, is_target=False, time_ms=0):
        """绘制移动平台 - 带有特殊标识"""
        # 调用父类绘制基础平台
        super().draw(surface, is_target, time_ms)

        # 绘制移动平台的特殊标识（闪烁的能量核心）
        if not self.collected:
            center_x = self.x + self.width // 2
            center_y = self.y + self.height // 2

            # 闪烁效果
            glow = abs(math.sin(time_ms * 0.005)) * 255
            color = (int(255 - glow * 0.5), int(200 + glow * 0.2), 50)

            # 能量核心
            pygame.draw.circle(surface, color, (int(center_x), int(center_y)), 6)
            pygame.draw.circle(surface, (255, 255, 200), (int(center_x - 2), int(center_y - 2)), 3)

            # 绘制蓄力点数提示
            font = scaled_font(20)
            bonus_text = font.render(f"+{self.bonus_power}", True, (255, 255, 100))
            text_x = int(center_x - bonus_text.get_width() // 2)
            text_y = int(self.y - 15)
            surface.blit(bonus_text, (text_x, text_y))

        # 绘制移动方向箭头
        arrow_y = self.y + self.height // 2
        if self.direction > 0:
            # 向右箭头
            pygame.draw.polygon(surface, (255, 255, 255), [
                (self.x + self.width - 15, arrow_y - 3),
                (self.x + self.width - 10, arrow_y),
                (self.x + self.width - 15, arrow_y + 3)
            ])
        else:
            # 向左箭头
            pygame.draw.polygon(surface, (255, 255, 255), [
                (self.x + 15, arrow_y - 3),
                (self.x + 10, arrow_y),
                (self.x + 15, arrow_y + 3)
            ])

class VerticalMovingPlatform(Platform):
    """上下浮动平台 - 行为类似 MovingPlatform，但在 Y 方向移动"""
    def __init__(self, x, y, width=120, height=40, season=None, speed_multiplier=1.0):
        super().__init__(x, y, width, height, season)
        self.start_y = y
        self.move_range = s(random.randint(30, 150))
        self.speed = random.uniform(0.8, 2.5) * UI_SCALE * speed_multiplier
        self.direction = 1
        self.bonus_power = random.randint(10, 30)
        self.collected = False

    def update(self, time_ms):
        super().update(time_ms)
        # 上下移动
        self.y += self.speed * self.direction
        if self.y > self.start_y + self.move_range:
            self.direction = -1
        elif self.y < self.start_y - self.move_range:
            self.direction = 1
        try:
            self.update_collision_rect()
        except Exception:
            pass

    def draw(self, surface, is_target=False, time_ms=0):
        super().draw(surface, is_target, time_ms)

        # 能量核心与蓄力提示（若未被收集）
        if not self.collected:
            center_x = self.x + self.width // 2
            center_y = self.y + self.height // 2
            glow = abs(math.sin(time_ms * 0.005)) * 255
            color = (int(255 - glow * 0.5), int(200 + glow * 0.2), 50)
            pygame.draw.circle(surface, color, (int(center_x), int(center_y)), 6)
            pygame.draw.circle(surface, (255, 255, 200), (int(center_x - 2), int(center_y - 2)), 3)
            font = scaled_font(20)
            bonus_text = font.render(f"+{self.bonus_power}", True, (255, 255, 100))
            text_x = int(center_x - bonus_text.get_width() // 2)
            text_y = int(self.y - 15)
            surface.blit(bonus_text, (text_x, text_y))

        # 绘制上下箭头指示移动方向
        cx = int(self.x + self.width // 2)
        if self.direction > 0:
            # 向下箭头（在平台下方）
            pygame.draw.polygon(surface, (255, 255, 255), [
                (cx - 6, int(self.y + self.height - 12)),
                (cx + 6, int(self.y + self.height - 12)),
                (cx, int(self.y + self.height - 6))
            ])
        else:
            # 向上箭头（在平台上方）
            pygame.draw.polygon(surface, (255, 255, 255), [
                (cx - 6, int(self.y + 12)),
                (cx + 6, int(self.y + 12)),
                (cx, int(self.y + 6))
            ])


# ========== 7. 平台与关卡生成 ==========
# 随机平台与固定关卡平台生成逻辑

def generate_platform(last_platform, min_distance=150, max_distance=260, force_moving=False, speed_multiplier=1.0):
    """生成新的平台 - 考虑多方向跳跃
    
    Args:
        last_platform: 上一个平台
        min_distance: 最小距离
        max_distance: 最大距离
        force_moving: 是否强制使用移动平台（困难模式）
        speed_multiplier: 移动平台速度倍数
    """
    last_x = last_platform.x + last_platform.width // 2
    last_y = last_platform.y

    # 随机距离（按像素缩放）
    distance = s(random.randint(min_distance, max_distance))

    # 生成各个方向的平台（右上、正右、右下）
    directions = [
        (0.5, -1),   # 右上
        (0.8, -0.5), # 偏右
        (0.3, -1.2), # 更上
    ]
    dx, dy = random.choice(directions)

    new_x = last_x + distance * dx
    new_y = last_y + distance * dy

    # 限制在合理范围内（按像素缩放，避免过远导致无尽模式前方平台不可见）
    # 根据难度调整最大距离
    max_x_dist = s(max_distance)
    new_x = max(last_x + s(80), min(new_x, last_x + max_x_dist))
    new_y = max(last_y - s(200), min(new_y, last_y - s(60)))

    new_width = s(random.randint(80, 130))

    # 随机决定是否生成移动平台（含左右移动与上下浮动）
    # 困难模式强制使用移动平台
    if force_moving:
        r = random.random()
        if r < 0.3:
            pf = VerticalMovingPlatform(new_x, new_y, new_width, s(40), speed_multiplier=speed_multiplier)
        else:
            pf = MovingPlatform(new_x, new_y, new_width, s(40), speed_multiplier=speed_multiplier)
    else:
        r = random.random()
        if r < 0.15:
            pf = VerticalMovingPlatform(new_x, new_y, new_width, s(40))
        elif r < 0.35:
            pf = MovingPlatform(new_x, new_y, new_width, s(40))
        else:
            pf = Platform(new_x, new_y, new_width, s(40))

    global endless_platforms_since_star
    if random.random() < AFRICAN_STAR_CHANCE or endless_platforms_since_star >= AFRICAN_STAR_PITY:
        pf.has_african_star = True
        endless_platforms_since_star = 0
    else:
        endless_platforms_since_star += 1

    return pf


def generate_level_platforms(level_idx):
    """生成固定关卡平台，保证同一关每次打开相同且永远有下一个平台。

    难度设计：每一关都有不同平台间距、窄度、移动平台比例和高度变化，越往后越难。
    """
    seed = 1000 + int(level_idx)
    rnd = random.Random(seed)

    start_platform = Platform(s(50), HEIGHT - s(150), s(120), s(40))
    platforms = [start_platform]
    current = start_platform

    total_platforms = 25 + min(level_idx * 2, 15)
    if level_idx == 1:
        # 关卡1：最简单的线性上坡平台
        for i in range(total_platforms):
            dx = s(180 + i * 4)
            dy = -s(50 - min(25, i * 1))
            new_x = current.x + dx
            new_y = max(current.y - s(120), min(current.y + s(20), current.y + dy))
            new_width = s(120 - min(40, i * 2))
            new_plat = Platform(new_x, new_y, new_width, s(40))
            platforms.append(new_plat)
            current = new_plat
        return platforms

    # 其他关卡：更高的平台、窄的平台、更多移动平台和更不规则间距
    for i in range(total_platforms):
        base_gap = 180 + level_idx * 6
        gap_variation = max(10, 35 - level_idx * 2)
        distance = s(int(base_gap + rnd.randint(-gap_variation, gap_variation)))

        # 更高关卡使用更难的水平/垂直组合
        dx = 0.55 + rnd.random() * 0.3
        if level_idx >= 7:
            dx = 0.45 + rnd.random() * 0.35

        new_x = current.x + distance * dx
        vertical_bias = -s(60 + level_idx * 2 + rnd.randint(-15, 15))
        if i % 5 == 0:
            vertical_bias -= s(10 + level_idx)
        new_y = current.y + vertical_bias

        new_x = max(current.x + s(90), min(new_x, current.x + s(320)))
        new_y = max(current.y - s(220), min(new_y, current.y - s(50)))

        min_width = max(70, 120 - level_idx * 4)
        new_width = s(rnd.randint(min_width, min_width + 18))

        # 第三关后引入上下浮动平台，第五关后再引入左右移动平台
        if level_idx >= 5 and i % 5 == 0:
            new_plat = MovingPlatform(new_x, new_y, new_width, s(40))
        elif level_idx >= 3 and i % 6 == 0:
            new_plat = VerticalMovingPlatform(new_x, new_y, new_width, s(40))
        else:
            new_plat = Platform(new_x, new_y, new_width, s(40))

        platforms.append(new_plat)
        current = new_plat

    return platforms


def ensure_endless_screen_platform(platforms, current_platform_idx, camera_x, camera_y, min_distance=150, max_distance=260, force_moving=False, speed_multiplier=1.0):
    """确保无尽模式中有一个后续平台至少出现在屏幕内。"""
    def visible(pf):
        sx = pf.x - camera_x
        sy = pf.y - camera_y
        return sx + pf.width >= 0 and sx <= WIDTH and sy + pf.height >= 0 and sy <= HEIGHT

    # 只检测当前平台之后的目标平台
    future_platforms = platforms[current_platform_idx + 1:]
    if any(visible(pf) for pf in future_platforms):
        return platforms

    # 若当前已有后续平台没有可见目标，则从当前平台开始插入近距离的新平台
    seed_platform = platforms[current_platform_idx]
    attempts = 0
    while attempts < 8:
        new_pf = generate_platform(seed_platform, min_distance=min_distance, max_distance=max_distance, 
                                   force_moving=force_moving, speed_multiplier=speed_multiplier)
        platforms.insert(current_platform_idx + 1 + attempts, new_pf)
        if visible(new_pf):
            break
        seed_platform = new_pf
        attempts += 1
    return platforms


# ========== 8. 绘制与界面渲染函数 ==========
# 界面绘制、背景渲染、菜单、选择界面、结束画面、彩蛋等显示逻辑

def draw_power_bar(surface, player):
    """绘制蓄力条"""
    if player.is_charging:
        bar_width = s(100)
        bar_height = s(12)
        x = player.x - bar_width // 2
        y = player.y - player.height - s(30)

        # 背景
        pygame.draw.rect(surface, (200, 200, 200),
                (x, y, bar_width, bar_height), border_radius=max(1, s(6)))
        # 填充 - 颜色随蓄力变化
        fill_width = int(bar_width * (player.jump_power / 100))
        color = (min(255, int(50 + player.jump_power * 2)), max(0, 200 - int(player.jump_power)), 50)
        pygame.draw.rect(surface, color,
                (x, y, fill_width, bar_height), border_radius=max(1, s(6)))
        # 边框
        pygame.draw.rect(surface, (100, 100, 100),
                (x, y, bar_width, bar_height), border_radius=max(1, s(6)), width=max(1, s(2)))


def draw_aim_line(surface, player):
    """绘制瞄准线 - 跟随鼠标方向"""
    if player.is_charging:
        # 估算释放时的初速度（与 release_jump 保持一致，并按 UI_SCALE 缩放）
        power = player.jump_power / 100 * 18 + 10
        # 应用皮肤的力量修正
        try:
            power = power * getattr(player, 'skin_power_mod', 1.0)
        except Exception:
            pass
        sim_vx = power * math.cos(player.aim_angle) * UI_SCALE
        sim_vy = power * math.sin(player.aim_angle) * UI_SCALE

        points = []
        sim_x, sim_y = player.x, player.y

        # 使用玩家的重力配置（若皮肤调整了重力则反映在瞄准线）
        gravity = getattr(player, 'gravity', 0.42 * UI_SCALE) * getattr(player, 'skin_gravity_mod', 1.0)

        # 使用 25 帧的离散步进，保持与原来弧度一致但按像素等比例放大
        for _ in range(25):
            sim_vy += gravity
            sim_x += sim_vx
            sim_y += sim_vy
            points.append((int(sim_x), int(sim_y)))
            if sim_y > HEIGHT or sim_x < -1000 or sim_x > WIDTH + 1000:
                break

        if len(points) >= 2:
            line_width = max(1, s(2))
            for i in range(len(points) - 1):
                pygame.draw.line(surface, (255, 150, 150), points[i], points[i + 1], line_width)
            if points:
                pygame.draw.circle(surface, (255, 80, 80), points[-1], max(2, s(6)))


# 背景动画参数
stars = []
for _ in range(200):
    stars.append({
        'x': random.randint(0, 900),
        'y': random.randint(0, 500),
        'size': random.randint(1, 3),
        'twinkle': random.random() * 0.1,
        'phase': random.random() * 6.28,
        'speed': random.uniform(0.1, 0.5)  # 添加移动速度
    })

waves_offset = 0
wind_particles = []
for _ in range(50):
    wind_particles.append({
        'x': random.randint(0, 900),
        'y': random.randint(400, 700),
        'speed': random.uniform(0.5, 2),
        'length': random.randint(10, 30)
    })

def draw_background(surface, time_ms=0, bg=BG_DEFAULT):
    """绘制背景（改为相对布局，改善上下部分比例与层次）"""
    global waves_offset
    # 自适应地平线高度（相对于屏幕高度），用于保证上下部分比例在不同分辨率下合理
    aspect = WIDTH / HEIGHT if HEIGHT else 1.0
    # 基准地平线位置，按宽高比进行小幅度调整（宽屏时海面略微下移，窄高屏时上移）
    horizon_base = 0.56
    horizon_adj = max(-0.06, min(0.06, (1.5 - aspect) * 0.04))
    horizon_y = int(HEIGHT * (horizon_base + horizon_adj))

    # 统一预计算海洋层级高度，供各子背景使用（保持相对布局）
    far_y = horizon_y + int(HEIGHT * 0.02)
    mid_y = horizon_y + int(HEIGHT * 0.06)
    near_y = horizon_y + int(HEIGHT * 0.12)
    amp_base = max(6, int(HEIGHT * 0.02))

    if bg == BG_DEFAULT:
        # ===== 星空渐变背景（到地平线处结束） =====
        for y in range(0, horizon_y):
            ratio = y / HEIGHT
            # 从深蓝到紫蓝色的夜空渐变
            r = int(10 + ratio * 30)
            g = int(15 + ratio * 40)
            b = int(40 + ratio * 60)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))

        # ===== 绘制星星（带闪烁效果和移动）=====
        for star in stars:
            # 星星缓慢移动
            star['x'] = (star['x'] + star['speed'] * 0.1) % WIDTH
            star['y'] += math.sin(time_ms * 0.0005 + star['phase']) * 0.05
            # 仅在天空区域绘制星星，避免出现在海面或地面
            if int(star['y']) > horizon_y - int(HEIGHT * 0.06):
                continue

            twinkle = abs(math.sin(time_ms * 0.001 + star['phase']))
            alpha = int(150 + twinkle * 105)
            color = (alpha, alpha, min(255, alpha + 30))
            pygame.draw.circle(surface, color, (int(star['x']), int(star['y'])), star['size'])
            # 星星光晕
            if star['size'] >= 2:
                pygame.draw.circle(surface, (color[0]//3, color[1]//3, color[2]//3),
                                 (int(star['x']), int(star['y'])), star['size'] + 1, 1)
            # 星星星环
            if star['size'] >= 3:
                ring_alpha = int(50 + twinkle * 50)
                pygame.draw.circle(surface, (ring_alpha, ring_alpha, ring_alpha + 20),
                                 (int(star['x']), int(star['y'])), star['size'] + 3, 1)

        # ===== 流星动态 =====
        if not hasattr(draw_background, 'meteor_trails'):
            draw_background.meteor_trails = [
                {
                    'x': random.uniform(0, WIDTH),
                    'y': random.uniform(0, horizon_y * 0.75),
                    'length': random.randint(max(30, s(24)), max(50, s(40))),
                    'speed': random.uniform(2.5, 4.5),
                    'angle': math.radians(random.uniform(-42, -18)),
                    'alpha': random.randint(90, 150)
                }
                for _ in range(4)
            ]
        for meteor in draw_background.meteor_trails:
            meteor['x'] += math.cos(meteor['angle']) * meteor['speed']
            meteor['y'] += math.sin(meteor['angle']) * meteor['speed']
            if meteor['x'] > WIDTH + meteor['length'] or meteor['y'] > horizon_y:
                meteor['x'] = random.uniform(-WIDTH * 0.2, 0)
                meteor['y'] = random.uniform(0, horizon_y * 0.5)
                meteor['angle'] = math.radians(random.uniform(-42, -18))
                meteor['speed'] = random.uniform(2.5, 4.5)
            end_x = meteor['x'] + math.cos(meteor['angle']) * meteor['length']
            end_y = meteor['y'] + math.sin(meteor['angle']) * meteor['length']
            pygame.draw.line(surface, (255, 240, 180, meteor['alpha']), (int(meteor['x']), int(meteor['y'])), (int(end_x), int(end_y)), 2)

        # ===== 绘制月亮（位置与大小使用相对布局） =====
        moon_x = int(WIDTH * 0.78)
        moon_y = int(horizon_y * 0.25)
        moon_radius = int(max(18, WIDTH * 0.03))
        # 月晕层
        for r in (int(moon_radius*2.2), int(moon_radius*1.4), int(moon_radius*1.0)):
            alpha = max(6, 26 - (int(moon_radius*2.2) - r) // 2)
            pygame.draw.circle(surface, (alpha, alpha, alpha + 10), (moon_x, moon_y), max(1, r))
        # 月亮本体与纹理
        pygame.draw.circle(surface, (255, 255, 230), (moon_x, moon_y), moon_radius)
        pygame.draw.circle(surface, (240, 240, 220), (moon_x, moon_y), moon_radius, max(1, int(moon_radius*0.08)))
        pygame.draw.circle(surface, (220, 220, 200), (moon_x - max(1, moon_radius//5), moon_y - max(1, moon_radius//6)), max(1, moon_radius//6))

        # ===== 绘制海洋（多层波浪，使用统一预计算的层级，增加参数化步进以适配不同分辨率） =====
        waves_offset = (waves_offset + 0.5) % 100

        step = int(max(6, WIDTH / 150))
        def _draw_wave(y_base, color, phase_mul):
            pts = []
            for x in range(0, WIDTH + 20, step):
                y = y_base + math.sin((x + waves_offset * phase_mul) * 0.01) * (amp_base + 4) + math.sin((x + waves_offset * 2 * phase_mul) * 0.02) * (amp_base // 2)
                pts.append((x, y))
            pts.extend([(WIDTH, HEIGHT), (0, HEIGHT)])
            pygame.draw.polygon(surface, color, pts)

        _draw_wave(far_y, (20, 40, 80), 1.0)
        _draw_wave(mid_y, (30, 60, 110), 1.5)
        _draw_wave(near_y, (45, 85, 140), 2.0)

        # 海面上的月光反射（相对定位并使用半透明流光）
        for i in range(5):
            reflect_x = moon_x + math.sin(time_ms * 0.001 + i) * max(10, int(WIDTH * 0.03))
            reflect_y = mid_y + i * int(HEIGHT * 0.03)
            reflect_width = int(max(20, WIDTH * 0.04) - i * 3)
            reflect_surf = pygame.Surface((reflect_width * 2, max(6, int(HEIGHT * 0.02))), pygame.SRCALPHA)
            pygame.draw.ellipse(reflect_surf, (100, 120, 150, max(10, 60 - i * 8)), (0, 0, reflect_surf.get_width(), reflect_surf.get_height()))
            surface.blit(reflect_surf, (reflect_x - reflect_width // 2, reflect_y), special_flags=pygame.BLEND_RGBA_ADD)

        # ===== 增强层：轻微星云 / 渐变光晕（不改变星星粒子数量） =====
        try:
            nebula_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            t = time_ms * 0.00018
            # 两层大尺寸半透明光斑，颜色与夜空协调
            colors = [ (120, 80, 180, 28), (80, 160, 220, 18) ]
            for i, col in enumerate(colors):
                nx = int(WIDTH * (0.3 + 0.18 * math.cos(t + i)))
                ny = int(HEIGHT * (0.22 + 0.12 * math.sin(t * 1.3 + i)))
                radius = int(max(WIDTH, HEIGHT) * (0.5 - i * 0.12))
                pygame.draw.circle(nebula_surf, col, (nx, ny), radius)
            # 月亮辉光加强（轻微 add 混合）
            moon_glow = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            mg_r = int(max(WIDTH, HEIGHT) * 0.12)
            pygame.draw.circle(moon_glow, (255, 240, 190, 30), (moon_x, moon_y), mg_r)
            nebula_surf.blit(moon_glow, (0,0), special_flags=pygame.BLEND_RGBA_ADD)
            surface.blit(nebula_surf, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
        except Exception:
            pass

        # ===== 绘制沙滩 =====
        # 沙滩曲线（使用相对高度，避免固定像素导致在不同分辨率下比例失衡）
        beach_top = min(HEIGHT - int(HEIGHT * 0.16), near_y + int(HEIGHT * 0.06))
        beach_points = [(0, HEIGHT)]
        for x in range(0, WIDTH + 50, int(max(12, WIDTH / 140))):
            y = beach_top + math.sin(x * 0.005) * int(HEIGHT * 0.02) + math.sin(x * 0.01) * int(HEIGHT * 0.005)
            beach_points.append((x, int(y)))
        beach_points.append((WIDTH, HEIGHT))
        pygame.draw.polygon(surface, (60, 55, 45), beach_points)

        # 沙滩高光/泡沫层，打破单调
        for i in range(3):
            line_y = beach_top + int(HEIGHT * 0.02) + i * int(HEIGHT * 0.015)
            pts = []
            for x in range(0, WIDTH + 20, int(max(10, WIDTH / 150))):
                py = line_y + math.sin((x + time_ms * 0.002 + i * 10) * 0.01) * (6 + i * 2)
                pts.append((x, py))
            pygame.draw.lines(surface, (90, 90, 80), False, pts, max(1, s(2 - i)))

        # ===== 小元素：灯塔、船只、房屋与火箭 =====
        boat_x = int(WIDTH * 0.42 + math.sin(time_ms * 0.0011) * 18)
        boat_y = int(mid_y + int(HEIGHT * 0.045))
        pygame.draw.polygon(surface, (18, 18, 28), [(boat_x, boat_y), (boat_x + 28, boat_y + 6), (boat_x + 24, boat_y + 16), (boat_x - 4, boat_y + 14)])
        pygame.draw.rect(surface, (18, 18, 28), (boat_x + 14, boat_y - 10, 3, 12))
        pygame.draw.polygon(surface, (230, 230, 235), [(boat_x + 16, boat_y - 10), (boat_x + 16, boat_y + 1), (boat_x + 26, boat_y - 4)])

        lighthouse_x = int(WIDTH * 0.88)
        lighthouse_base = int(beach_top - int(HEIGHT * 0.08))
        lighthouse_w = max(6, s(12))
        lighthouse_h = int(HEIGHT * 0.12)
        pygame.draw.rect(surface, (55, 55, 70), (lighthouse_x, lighthouse_base, lighthouse_w, lighthouse_h))
        pygame.draw.polygon(surface, (70, 70, 90), [(lighthouse_x - 6, lighthouse_base), (lighthouse_x + lighthouse_w + 6, lighthouse_base), (lighthouse_x + lighthouse_w // 2, lighthouse_base - int(HEIGHT * 0.03))])
        pygame.draw.circle(surface, (255, 235, 150), (lighthouse_x + lighthouse_w // 2, lighthouse_base - int(HEIGHT * 0.03)), int(HEIGHT * 0.01))
        pygame.draw.line(surface, (255, 235, 150), (lighthouse_x + lighthouse_w // 2, lighthouse_base - int(HEIGHT * 0.03)), (lighthouse_x + lighthouse_w // 2, lighthouse_base + lighthouse_h), 2)

        house_x = int(WIDTH * 0.12)
        house_y = int(beach_top - int(HEIGHT * 0.08))
        house_w = int(WIDTH * 0.1)
        house_h = int(HEIGHT * 0.065)
        pygame.draw.rect(surface, (30, 28, 35), (house_x, house_y, house_w, house_h))
        pygame.draw.polygon(surface, (58, 48, 58), [(house_x, house_y), (house_x + house_w // 2, house_y - int(HEIGHT * 0.04)), (house_x + house_w, house_y)])
        pygame.draw.rect(surface, (210, 190, 150), (house_x + int(house_w * 0.12), house_y + int(house_h * 0.4), int(house_w * 0.18), int(house_h * 0.2)))
        pygame.draw.rect(surface, (210, 190, 150), (house_x + int(house_w * 0.55), house_y + int(house_h * 0.35), int(house_w * 0.22), int(house_h * 0.25)))

        rocket_x = int(WIDTH * 0.5 + math.sin(time_ms * 0.0013) * 16)
        rocket_y = int(HEIGHT * 0.18 + math.cos(time_ms * 0.0017) * 10)
        pygame.draw.polygon(surface, (230, 230, 230), [(rocket_x, rocket_y), (rocket_x - 8, rocket_y + 22), (rocket_x + 8, rocket_y + 22)])
        pygame.draw.polygon(surface, (180, 50, 50), [(rocket_x, rocket_y + 22), (rocket_x - 5, rocket_y + 34), (rocket_x + 5, rocket_y + 34)])
        pygame.draw.circle(surface, (90, 90, 110), (rocket_x, rocket_y + 10), 4)
        flame = pygame.Surface((14, 18), pygame.SRCALPHA)
        pygame.draw.polygon(flame, (255, 120, 40, 180), [(7, 0), (0, 18), (14, 18)])
        surface.blit(flame, (rocket_x - 7, rocket_y + 24), special_flags=pygame.BLEND_RGBA_ADD)

    # 沙滩高光（月光下的沙滩）——基于 beach_top（若未定义则使用合理默认）
    try:
        top = beach_top
    except NameError:
        top = HEIGHT - int(HEIGHT * 0.22)
    beach_highlight = []
    for x in range(0, WIDTH + 50, 25):
        y = top + math.sin(x * 0.005) * int(HEIGHT * 0.02) + math.sin(x * 0.01) * int(HEIGHT * 0.005)
        beach_highlight.append((x, int(y)))
    # ===== 绘制少女剪影 =====
    girl_x = int(WIDTH * 0.08)
    girl_y = top - int(HEIGHT * 0.08)

    # 身体轮廓
    body_points = [
        (girl_x - 15, girl_y + 80),  # 裙摆左
        (girl_x - 25, girl_y + 20),  # 腰左
        (girl_x - 20, girl_y - 10),  # 肩左
        (girl_x - 8, girl_y - 35),   # 颈
        (girl_x - 12, girl_y - 55),  # 头左
        (girl_x, girl_y - 60),       # 头顶
        (girl_x + 12, girl_y - 55),  # 头右
        (girl_x + 8, girl_y - 35),   # 颈右
        (girl_x + 20, girl_y - 10),  # 肩右
        (girl_x + 25, girl_y + 20),  # 腰右
        (girl_x + 15, girl_y + 80),  # 裙摆右
    ]
    pygame.draw.polygon(surface, (30, 30, 35), body_points)

    # 飘动的长发（动画）
    hair_sway = math.sin(time_ms * 0.002) * 10
    hair_points = [
        (girl_x - 8, girl_y - 45),
        (girl_x - 25 + hair_sway * 0.5, girl_y - 20),
        (girl_x - 35 + hair_sway, girl_y + 20),
        (girl_x - 25 + hair_sway, girl_y + 50),
        (girl_x - 15, girl_y + 30),
        (girl_x - 10, girl_y - 10),
    ]
    pygame.draw.polygon(surface, (25, 25, 30), hair_points)

    # 飘动的裙摆
    skirt_sway = math.sin(time_ms * 0.003 + 1) * 5
    skirt_points = [
        (girl_x - 15, girl_y + 20),
        (girl_x - 20 + skirt_sway, girl_y + 80),
        (girl_x, girl_y + 85),
        (girl_x + 20 + skirt_sway, girl_y + 80),
        (girl_x + 15, girl_y + 20),
    ]
    pygame.draw.polygon(surface, (35, 35, 40), skirt_points)

    # 手臂（向着海风）
    arm_wave = math.sin(time_ms * 0.0015) * 3
    # 左臂（垂下）
    pygame.draw.line(surface, (35, 35, 40),
                    (girl_x - 18, girl_y - 5),
                    (girl_x - 22, girl_y + 25), 4)
    # 右臂（伸向海风）
    pygame.draw.line(surface, (35, 35, 40),
                    (girl_x + 18, girl_y - 5),
                    (girl_x + 35 + arm_wave, girl_y - 25 + arm_wave), 4)
    pygame.draw.line(surface, (35, 35, 40),
                    (girl_x + 35 + arm_wave, girl_y - 25 + arm_wave),
                    (girl_x + 45 + arm_wave * 1.5, girl_y - 15 + arm_wave), 3)

    # ===== 夜风效果 =====
    for particle in wind_particles:
        # 风吹的粒子
        particle['x'] += particle['speed']
        if particle['x'] > WIDTH + 50:
            particle['x'] = -50
            # 重置 y 到接近前景区域（相对化）
            particle['y'] = random.randint(int(HEIGHT * 0.6), int(HEIGHT * 0.95))

        # 绘制风的流线
        wind_alpha = int(30 + math.sin(time_ms * 0.002 + particle['x'] * 0.01) * 20)
        color = (200, 220, 255)
        end_x = particle['x'] + particle['length'] + math.sin(time_ms * 0.003) * 10
        end_y = particle['y'] + math.sin(time_ms * 0.002) * 5

        # 风的线条
        pygame.draw.line(surface, color,
                        (particle['x'], particle['y']),
                        (end_x, end_y), 1)

    # ===== 萤火虫/光点 =====
    for i in range(10):
        firefly_x = (i * 100 + time_ms * 0.02) % WIDTH
        base_firefly_y = int(HEIGHT * 0.72)
        firefly_y = base_firefly_y + math.sin(time_ms * 0.001 + i) * int(HEIGHT * 0.07) + math.sin(time_ms * 0.003 + i * 2) * int(HEIGHT * 0.03)
        glow = abs(math.sin(time_ms * 0.002 + i))
        size = int(2 + glow * 2)
        color_val = min(255, max(0, int(150 + glow * 105)))
        pygame.draw.circle(surface, (color_val//2, color_val//2, 25), (int(firefly_x), int(firefly_y)), size + 2, 1)

    if bg == BG_BEACH:
        # 天空渐变（白天）
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(135 + ratio * 120)
            g = int(206 + ratio * 49)
            b = int(235 - ratio * 135)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))

        # ===== 绘制太阳（相对定位并动态缩放） =====
        sun_x = int(WIDTH * 0.15)
        sun_y = int(horizon_y * 0.25)
        sun_r = int(max(28, WIDTH * 0.04))
        pygame.draw.circle(surface, (255, 255, 160), (sun_x, sun_y), sun_r)
        # 太阳光线
        ray_len = int(max(sun_r * 1.6, WIDTH * 0.07))
        for i in range(10):
            angle = i * math.pi * 2 / 10
            ray_x = sun_x + math.cos(angle) * ray_len
            ray_y = sun_y + math.sin(angle) * ray_len
            pygame.draw.line(surface, (255, 240, 160), (sun_x, sun_y), (ray_x, ray_y), max(2, s(2)))

        # 轻薄云朵（增加天际层次）
        cloud_w = int(WIDTH * 0.18)
        cloud_h = int(sun_r * 0.6)
        cloud_x = sun_x + int(sun_r * 1.6)
        cloud_y = sun_y - int(sun_r * 0.2)
        pygame.draw.ellipse(surface, (255, 255, 255, 80), (cloud_x, cloud_y, cloud_w, cloud_h))
        pygame.draw.ellipse(surface, (250, 250, 250, 60), (cloud_x - 40, cloud_y + 6, cloud_w - 30, cloud_h))

        # 海鸟飞翔
        for i in range(3):
            bird_x = int(WIDTH * (0.42 + i * 0.12) + math.sin(time_ms * 0.002 + i) * 8)
            bird_y = int(sun_y - int(HEIGHT * 0.08) + i * int(HEIGHT * 0.04))
            wing_span = int(HEIGHT * 0.015)
            pygame.draw.lines(surface, (255, 255, 255), False, [
                (bird_x - wing_span, bird_y),
                (bird_x, bird_y - wing_span // 2),
                (bird_x + wing_span, bird_y)
            ], 2)

        # ===== 绘制海洋波浪 =====
        waves_offset = (waves_offset + 1) % 200

        # 多层波浪（使用统一的 far_y/mid_y/near_y 基线，避免硬编码 450）
        for layer in range(3):
            wave_points = []
            base_y = far_y + layer * int(HEIGHT * 0.03)
            amp = int(max(8, HEIGHT * (0.018 - layer * 0.002)))
            phase_mul = 1.0 + layer * 0.4
            for x in range(0, WIDTH + 20, int(max(8, WIDTH / 150))):
                y = base_y + math.sin((x + waves_offset * phase_mul) * 0.02) * (amp - layer * 3) + math.sin((x + waves_offset * (1.5 + layer)) * 0.03) * (max(4, amp//3) - layer * 2)
                wave_points.append((x, int(y)))
            wave_points.extend([(WIDTH, HEIGHT), (0, HEIGHT)])
            color = (max(10, 90 - layer * 10), max(80, 140 - layer * 20), max(140, 200 - layer * 20))
            pygame.draw.polygon(surface, color, wave_points)



        # ===== 绘制沙滩 =====
        beach_top = min(HEIGHT - int(HEIGHT * 0.12), near_y + int(HEIGHT * 0.06))
        beach_points = [(0, HEIGHT)]
        step_x = int(max(12, WIDTH / 140))
        for x in range(0, WIDTH + 50, step_x):
            y = beach_top + math.sin(x * 0.01) * int(HEIGHT * 0.02)
            beach_points.append((x, int(y)))
        beach_points.append((WIDTH, HEIGHT))
        pygame.draw.polygon(surface, (238, 203, 173), beach_points)  # 沙滩色

        # 小贝壳散落（打破沙滩单调）——基于 beach_top，确保在沙滩上
        for i in range(6):
            bx = int(WIDTH * (0.12 + i * 0.13) + math.sin(time_ms * 0.001 + i) * 8)
            by = int(beach_top + int(HEIGHT * 0.03) + (i % 3) * 6)
            pygame.draw.ellipse(surface, (210, 160, 120), (bx, by, s(8), s(5)))

        # ===== 椰子树（相对位置，基于沙滩顶点 beach_top，让树的底座落在沙滩上） =====
        tree_x = int(WIDTH * 0.78)
        trunk_w = max(6, s(10))
        trunk_h = int(HEIGHT * 0.12)
        trunk_base_y = int(beach_top)
        trunk_top = trunk_base_y - trunk_h
        pygame.draw.rect(surface, (139, 69, 19), (tree_x - trunk_w // 2, trunk_top, trunk_w, trunk_h))
        # 叶子（相对 trunk_top）
        leaf_center_y = trunk_top - int(HEIGHT * 0.06)
        leaf_radius = max(10, int(HEIGHT * 0.08))
        pygame.draw.circle(surface, (34, 139, 34), (tree_x, leaf_center_y), leaf_radius)
        pygame.draw.circle(surface, (34, 139, 34), (tree_x - max(8, s(20)), leaf_center_y + int(HEIGHT * 0.02)), max(8, int(HEIGHT * 0.06)))
        pygame.draw.circle(surface, (34, 139, 34), (tree_x + max(8, s(20)), leaf_center_y + int(HEIGHT * 0.02)), max(8, int(HEIGHT * 0.06)))
        # 椰果
        pygame.draw.circle(surface, (101, 67, 33), (tree_x - max(4, s(10)), leaf_center_y - int(HEIGHT * 0.02)), max(3, s(8)))
        pygame.draw.circle(surface, (101, 67, 33), (tree_x + max(6, s(15)), leaf_center_y - int(HEIGHT * 0.02)), max(3, s(8)))

        # ===== 小螃蟹 =====
        crab_x = int(WIDTH * 0.33)
        crab_y = beach_top + int(HEIGHT * 0.06)
        # 蟹壳
        pygame.draw.ellipse(surface, (255, 0, 0), (crab_x - 15, crab_y - 10, 30, 20))
        # 眼睛
        pygame.draw.circle(surface, (0, 0, 0), (crab_x - 8, crab_y - 5), 2)
        pygame.draw.circle(surface, (0, 0, 0), (crab_x + 8, crab_y - 5), 2)
        # 钳子
        pygame.draw.ellipse(surface, (255, 0, 0), (crab_x - 25, crab_y - 8, 12, 8))
        pygame.draw.ellipse(surface, (255, 0, 0), (crab_x + 13, crab_y - 8, 12, 8))
        # 腿
        for i in range(4):
            pygame.draw.line(surface, (255, 0, 0), (crab_x - 10 + i*5, crab_y + 5), (crab_x - 15 + i*5, crab_y + 15), 2)

        # 冲浪板
        board_x = crab_x + int(WIDTH * 0.08)
        board_y = crab_y + int(HEIGHT * 0.015)
        pygame.draw.ellipse(surface, (255, 170, 50), (board_x - int(WIDTH * 0.06), board_y, int(WIDTH * 0.12), int(HEIGHT * 0.015)))
        pygame.draw.line(surface, (180, 90, 35), (board_x - int(WIDTH * 0.04), board_y + int(HEIGHT * 0.008)), (board_x - int(WIDTH * 0.02), board_y - int(HEIGHT * 0.01)), 3)

        # ===== 海星 =====
        star_x = int(WIDTH * 0.56)
        star_y = int(beach_top + HEIGHT * 0.06)
        # 海星主体
        pygame.draw.circle(surface, (255, 215, 0), (star_x, star_y), int(max(12, WIDTH * 0.018)))
        # 触手
        for i in range(5):
            angle = i * math.pi * 2 / 5
            end_x = star_x + math.cos(angle) * int(WIDTH * 0.03)
            end_y = star_y + math.sin(angle) * int(WIDTH * 0.03)
            pygame.draw.line(surface, (255, 215, 0), (star_x, star_y), (end_x, end_y), 4)

        # ===== 小屋、灯塔与冲浪者 =====
        house_x = int(WIDTH * 0.18)
        house_y = int(beach_top - HEIGHT * 0.075)
        house_w = int(WIDTH * 0.12)
        house_h = int(HEIGHT * 0.07)
        pygame.draw.rect(surface, (145, 110, 80), (house_x, house_y, house_w, house_h))
        pygame.draw.polygon(surface, (185, 155, 110), [(house_x, house_y), (house_x + house_w // 2, house_y - int(HEIGHT * 0.04)), (house_x + house_w, house_y)])
        pygame.draw.rect(surface, (250, 230, 190), (house_x + int(house_w * 0.12), house_y + int(house_h * 0.35), int(house_w * 0.18), int(house_h * 0.25)))
        pygame.draw.rect(surface, (210, 180, 140), (house_x + int(house_w * 0.58), house_y + int(house_h * 0.3), int(house_w * 0.22), int(house_h * 0.24)))

        lighthouse_x = int(WIDTH * 0.88)
        lighthouse_y = int(beach_top - HEIGHT * 0.1)
        lighthouse_w = max(6, s(10))
        lighthouse_h = int(HEIGHT * 0.14)
        pygame.draw.rect(surface, (55, 55, 70), (lighthouse_x, lighthouse_y, lighthouse_w, lighthouse_h))
        pygame.draw.polygon(surface, (80, 80, 100), [(lighthouse_x - 5, lighthouse_y), (lighthouse_x + lighthouse_w + 5, lighthouse_y), (lighthouse_x + lighthouse_w // 2, lighthouse_y - int(HEIGHT * 0.035))])
        pygame.draw.circle(surface, (255, 245, 160), (lighthouse_x + lighthouse_w // 2, lighthouse_y - int(HEIGHT * 0.035)), int(HEIGHT * 0.01))
        pygame.draw.line(surface, (255, 245, 160), (lighthouse_x + lighthouse_w // 2, lighthouse_y - int(HEIGHT * 0.035)), (lighthouse_x + lighthouse_w // 2, lighthouse_y + lighthouse_h), 2)

        surf_x = int(WIDTH * 0.42 + math.sin(time_ms * 0.0015) * 14)
        surf_y = int(far_y + HEIGHT * 0.06)
        pygame.draw.ellipse(surface, (180, 50, 40), (surf_x - int(WIDTH * 0.035), surf_y, int(WIDTH * 0.12), int(HEIGHT * 0.02)))
        pygame.draw.circle(surface, (20, 20, 30), (surf_x, surf_y), int(WIDTH * 0.014))
        pygame.draw.line(surface, (20, 20, 30), (surf_x, surf_y), (surf_x + int(WIDTH * 0.02), surf_y - int(HEIGHT * 0.04)), 3)
        pygame.draw.line(surface, (20, 20, 30), (surf_x, surf_y), (surf_x - int(WIDTH * 0.02), surf_y - int(HEIGHT * 0.03)), 3)

        # 小船与远帆
        boat_x = int(WIDTH * 0.68)
        boat_y = int(far_y + HEIGHT * 0.05)
        pygame.draw.polygon(surface, (30, 30, 40), [(boat_x, boat_y), (boat_x + int(WIDTH * 0.08), boat_y + int(HEIGHT * 0.03)), (boat_x + int(WIDTH * 0.07), boat_y + int(HEIGHT * 0.05)), (boat_x - int(WIDTH * 0.01), boat_y + int(HEIGHT * 0.04))])
        pygame.draw.rect(surface, (30, 30, 40), (boat_x + int(WIDTH * 0.04), boat_y - int(HEIGHT * 0.035), int(WIDTH * 0.01), int(HEIGHT * 0.035)))
        pygame.draw.polygon(surface, (255, 255, 255), [(boat_x + int(WIDTH * 0.045), boat_y - int(HEIGHT * 0.035)), (boat_x + int(WIDTH * 0.06), boat_y - int(HEIGHT * 0.02)), (boat_x + int(WIDTH * 0.04), boat_y - int(HEIGHT * 0.02))])

    if bg == BG_BAMBOO:
        # 竹林雨夜背景：青绿色天空、远处竹林层次、竹笋与雨滴
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(48 + ratio * 40)
            g = int(130 + ratio * 70)
            b = int(95 + ratio * 80)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))

        # 远处月亮光晕
        moon_x = int(WIDTH * 0.8)
        moon_y = int(HEIGHT * 0.18)
        moon_radius = int(max(18, WIDTH * 0.03))
        moon_glow = pygame.Surface((moon_radius * 6, moon_radius * 6), pygame.SRCALPHA)
        pygame.draw.circle(moon_glow, (200, 245, 235, 40), (moon_radius * 3, moon_radius * 3), moon_radius * 3)
        surface.blit(moon_glow, (moon_x - moon_radius * 3, moon_y - moon_radius * 3), special_flags=pygame.BLEND_RGBA_ADD)
        pygame.draw.circle(surface, (220, 250, 240), (moon_x, moon_y), moon_radius)

        # 远处竹林剪影
        stalk_y = int(HEIGHT * 0.52)
        for i, px in enumerate((0.08, 0.22, 0.34, 0.5, 0.64, 0.78, 0.92)):
            tx = int(WIDTH * px)
            trunk_w = max(4, s(10))
            trunk_h = int(HEIGHT * (0.4 + (i % 3) * 0.04))
            pygame.draw.rect(surface, (26, 68, 50), (tx - trunk_w // 2, stalk_y - trunk_h, trunk_w, trunk_h))
            for j in range(3):
                leaf_y = stalk_y - trunk_h + int(j * trunk_h * 0.28)
                sway = math.sin(time_ms * 0.002 + tx * 0.03 + j) * int(WIDTH * 0.01)
                pygame.draw.polygon(surface, (80, 175, 110), [
                    (tx, leaf_y),
                    (tx + trunk_w // 2 + sway, leaf_y - int(HEIGHT * 0.02)),
                    (tx + trunk_w // 2 + sway + int(WIDTH * 0.02), leaf_y - int(HEIGHT * 0.025)),
                    (tx + trunk_w // 2, leaf_y - int(HEIGHT * 0.01))
                ])

        # 地面与竹笋
        ground_y = int(HEIGHT * 0.75)
        pygame.draw.rect(surface, (34, 90, 70), (0, ground_y, WIDTH, HEIGHT - ground_y))
        for i in range(10):
            sx = int(WIDTH * (0.08 + i * 0.09) + math.sin(time_ms * 0.001 + i) * 8)
            shoot_height = int(HEIGHT * (0.14 + (i % 3) * 0.03))
            base_y = ground_y + int(HEIGHT * 0.02) - (i % 2) * int(HEIGHT * 0.01)
            shoot_w = max(4, s(8))
            shoot_color = (110, 210, 170) if i % 2 == 0 else (95, 190, 155)
            pygame.draw.polygon(surface, shoot_color, [
                (sx, base_y),
                (sx + shoot_w, base_y),
                (sx + shoot_w // 2, base_y - shoot_height),
            ])
            pygame.draw.line(surface, (65, 120, 80), (sx + shoot_w // 2, base_y - shoot_height // 3), (sx + shoot_w // 2, base_y - shoot_height), 2)

        # 小竹屋和纸灯笼
        hut_x = int(WIDTH * 0.16)
        hut_y = ground_y - int(HEIGHT * 0.13)
        hut_w = int(WIDTH * 0.16)
        hut_h = int(HEIGHT * 0.10)
        pygame.draw.rect(surface, (40, 70, 55), (hut_x, hut_y, hut_w, hut_h))
        pygame.draw.polygon(surface, (65, 90, 80), [
            (hut_x - int(HEIGHT * 0.01), hut_y),
            (hut_x + hut_w // 2, hut_y - int(HEIGHT * 0.05)),
            (hut_x + hut_w + int(HEIGHT * 0.01), hut_y)
        ])
        for i in range(3):
            lantern_x = hut_x + int(hut_w * 0.2) + i * int(hut_w * 0.25)
            lantern_y = hut_y + hut_h - int(HEIGHT * 0.02)
            pygame.draw.line(surface, (230, 170, 100), (lantern_x, lantern_y - int(HEIGHT * 0.02)), (lantern_x, lantern_y), 2)
            pygame.draw.ellipse(surface, (255, 195, 120), (lantern_x - int(HEIGHT * 0.01), lantern_y, int(HEIGHT * 0.02), int(HEIGHT * 0.03)))

        # 竹林中静候的行人
        person_x = int(WIDTH * 0.24)
        person_y = ground_y - int(HEIGHT * 0.04)
        pygame.draw.circle(surface, (24, 28, 24), (person_x, person_y - int(HEIGHT * 0.08)), int(HEIGHT * 0.015))
        pygame.draw.line(surface, (24, 28, 24), (person_x, person_y - int(HEIGHT * 0.065)), (person_x, person_y - int(HEIGHT * 0.02)), 3)
        pygame.draw.line(surface, (24, 28, 24), (person_x, person_y - int(HEIGHT * 0.05)), (person_x - int(WIDTH * 0.01), person_y - int(HEIGHT * 0.03)), 2)
        pygame.draw.line(surface, (24, 28, 24), (person_x, person_y - int(HEIGHT * 0.05)), (person_x + int(WIDTH * 0.01), person_y - int(HEIGHT * 0.03)), 2)

        # 竹叶随风飘动粒子
        if not hasattr(draw_background, 'bamboo_leaf_particles'):
            draw_background.bamboo_leaf_particles = [
                {
                    'x': random.uniform(0, WIDTH),
                    'y': random.uniform(ground_y - int(HEIGHT * 0.22), ground_y),
                    'dx': random.uniform(-1.4, -0.6),
                    'dy': random.uniform(-0.2, 0.2),
                    'phase': random.uniform(0, math.pi * 2)
                }
                for _ in range(24)
            ]

        # 雨滴效果
        if not hasattr(draw_background, 'bamboo_rain'):
            draw_background.bamboo_rain = [
                {
                    'x': random.uniform(0, WIDTH),
                    'y': random.uniform(-HEIGHT, 0),
                    'length': random.randint(s(10), s(18)),
                    'speed': random.uniform(4.2, 6.8)
                }
                for _ in range(80)
            ]

        rain_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        for drop in draw_background.bamboo_rain:
            drop['y'] += drop['speed']
            drop['x'] += math.sin(time_ms * 0.005 + drop['y'] * 0.01) * 0.3
            if drop['y'] > HEIGHT:
                drop['y'] = random.uniform(-HEIGHT * 0.22, 0)
                drop['x'] = random.uniform(0, WIDTH)
            pygame.draw.line(rain_surface, (180, 235, 255, 120), (int(drop['x']), int(drop['y'])), (int(drop['x'] + 2), int(drop['y'] + drop['length'])), 1)
        surface.blit(rain_surface, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)

        for leaf in draw_background.bamboo_leaf_particles:
            leaf['x'] += leaf['dx'] + math.sin(time_ms * 0.002 + leaf['phase']) * 0.3
            leaf['y'] += leaf['dy']
            if leaf['x'] < -30 or leaf['x'] > WIDTH + 30 or leaf['y'] < ground_y - int(HEIGHT * 0.25) or leaf['y'] > ground_y + int(HEIGHT * 0.05):
                leaf['x'] = random.uniform(0, WIDTH)
                leaf['y'] = random.uniform(ground_y - int(HEIGHT * 0.22), ground_y)
                leaf['dx'] = random.uniform(-1.4, -0.6)
                leaf['dy'] = random.uniform(-0.2, 0.2)
                leaf['phase'] = random.uniform(0, math.pi * 2)
            lp = (int(leaf['x']), int(leaf['y']))
            sway = math.sin(time_ms * 0.003 + leaf['phase']) * 10
            pygame.draw.polygon(surface, (100, 195, 130), [
                (lp[0], lp[1]),
                (lp[0] + 6, lp[1] + 2),
                (lp[0] + 4 + int(sway), lp[1] + 10),
                (lp[0] - 2 + int(sway), lp[1] + 8)
            ])
            pygame.draw.line(surface, (60, 110, 70), (lp[0] + 2, lp[1] + 4), (lp[0] + 4 + int(sway*0.6), lp[1] + 8), 1)

    if bg == BG_MAPLE:
        # 秋夜枫树林与长椅：更精细的渐变天空、层次远山、街灯、枫树与落叶
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(40 + ratio * 75)
            g = int(20 + ratio * 40)
            b = int(28 + ratio * 55)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))

        # 雾气带
        fog_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        for i in range(4):
            alpha = int(20 + i * 10)
            fog_y = int(HEIGHT * (0.2 + i * 0.12))
            pygame.draw.ellipse(fog_surf, (90, 50, 45, alpha), (-int(WIDTH * 0.2), fog_y, int(WIDTH * 1.4), int(HEIGHT * 0.18)))
        surface.blit(fog_surf, (0, 0))

        # 远山层
        hill_base = int(HEIGHT * 0.62)
        hill_colors = [(70, 35, 35), (85, 45, 45), (110, 60, 50)]
        hill_shapes = [
            [(0, hill_base), (WIDTH * 0.18, hill_base - 90), (WIDTH * 0.34, hill_base), (WIDTH * 0.46, hill_base - 70), (WIDTH * 0.62, hill_base)],
            [(WIDTH * 0.1, hill_base + 10), (WIDTH * 0.28, hill_base - 80), (WIDTH * 0.45, hill_base + 10), (WIDTH * 0.62, hill_base - 50), (WIDTH * 0.8, hill_base + 20), (WIDTH, hill_base + 10)],
            [(0, hill_base + 30), (WIDTH * 0.22, hill_base - 20), (WIDTH * 0.4, hill_base + 30), (WIDTH * 0.55, hill_base - 40), (WIDTH * 0.78, hill_base + 30), (WIDTH, hill_base + 20)]
        ]
        for color, shape in zip(hill_colors, hill_shapes):
            pygame.draw.polygon(surface, color, [(int(px), int(py)) for px, py in shape])

        # 远处建筑剪影
        house_silhouettes = [int(WIDTH * px) for px in (0.14, 0.38, 0.74)]
        for hx in house_silhouettes:
            hw = int(WIDTH * 0.05)
            hh = int(HEIGHT * 0.09)
            pygame.draw.rect(surface, (40, 24, 24), (hx, hill_base - hh - int(HEIGHT * 0.02), hw, hh))
            pygame.draw.rect(surface, (50, 30, 28), (hx + int(hw * 0.2), hill_base - hh - int(HEIGHT * 0.04), int(hw * 0.6), int(HEIGHT * 0.04)))

        # 近处地面与石板路
        ground_y = int(HEIGHT * 0.78)
        pygame.draw.rect(surface, (42, 24, 20), (0, ground_y, WIDTH, HEIGHT - ground_y))
        path_y = ground_y + int(HEIGHT * 0.04)
        pygame.draw.rect(surface, (60, 34, 28), (0, path_y, WIDTH, int(HEIGHT * 0.06)))
        inner_path_y = path_y + int(HEIGHT * 0.01)
        pygame.draw.rect(surface, (76, 45, 35), (0, inner_path_y, WIDTH, int(HEIGHT * 0.02)))
        for i in range(12):
            px = int(i * WIDTH * 0.08)
            pygame.draw.line(surface, (90, 55, 42), (px, path_y), (px, path_y + int(HEIGHT * 0.08)), 1)
        for i in range(8):
            py = int(path_y + i * HEIGHT * 0.01)
            pygame.draw.line(surface, (90, 55, 42), (0, py), (WIDTH, py), 1)

        # 街灯
        lamp_x = int(WIDTH * 0.72)
        lamp_y = bench_y = int(ground_y + HEIGHT * 0.03)
        lamp_h = int(HEIGHT * 0.25)
        pygame.draw.line(surface, (55, 40, 35), (lamp_x, lamp_y), (lamp_x, lamp_y - lamp_h), 4)
        pygame.draw.circle(surface, (150, 120, 90), (lamp_x, lamp_y - lamp_h), int(HEIGHT * 0.02))
        glow = pygame.Surface((int(HEIGHT * 0.12), int(HEIGHT * 0.12)), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 210, 170, 80), (glow.get_width()//2, glow.get_height()//2), glow.get_width()//2)
        surface.blit(glow, (lamp_x - glow.get_width()//2, lamp_y - lamp_h - glow.get_height()//2), special_flags=pygame.BLEND_RGBA_ADD)

        # 长椅与人物
        bench_x = int(WIDTH * 0.58)
        bench_y = int(ground_y + HEIGHT * 0.03)
        bench_w = int(WIDTH * 0.22)
        bench_h = int(HEIGHT * 0.03)
        pygame.draw.rect(surface, (96, 62, 46), (bench_x, bench_y, bench_w, bench_h), border_radius=10)
        pygame.draw.rect(surface, (116, 79, 57), (bench_x, bench_y - int(HEIGHT * 0.02), bench_w, int(HEIGHT * 0.015)), border_radius=8)
        pygame.draw.rect(surface, (104, 82, 60), (bench_x - int(HEIGHT * 0.01), bench_y - int(HEIGHT * 0.01), int(HEIGHT * 0.01), bench_h + int(HEIGHT * 0.01)))
        pygame.draw.rect(surface, (104, 82, 60), (bench_x + bench_w, bench_y - int(HEIGHT * 0.01), int(HEIGHT * 0.01), bench_h + int(HEIGHT * 0.01)))
        for i in range(4):
            slat_x = bench_x + int(i * bench_w * 0.2)
            pygame.draw.rect(surface, (108, 72, 53), (slat_x, bench_y - int(HEIGHT * 0.02), int(bench_w * 0.16), int(HEIGHT * 0.015)))

        # 坐着的女孩
        head_cx = bench_x + int(bench_w * 0.35)
        head_cy = bench_y - int(HEIGHT * 0.05)
        pygame.draw.circle(surface, (28, 22, 20), (head_cx, head_cy), int(HEIGHT * 0.032))
        pygame.draw.polygon(surface, (28, 22, 20), [(head_cx, head_cy), (head_cx - int(HEIGHT * 0.036), head_cy + int(HEIGHT * 0.08)), (head_cx + int(HEIGHT * 0.036), head_cy + int(HEIGHT * 0.08))])
        pygame.draw.line(surface, (28, 22, 20), (head_cx, head_cy + int(HEIGHT * 0.03)), (head_cx, head_cy + int(HEIGHT * 0.12)), 6)
        pygame.draw.polygon(surface, (40, 30, 30), [(head_cx + int(HEIGHT * 0.02), head_cy - int(HEIGHT * 0.01)), (head_cx + int(HEIGHT * 0.14), head_cy + int(HEIGHT * 0.08)), (head_cx + int(HEIGHT * 0.12), head_cy + int(HEIGHT * 0.10)), (head_cx + int(HEIGHT * 0.02), head_cy + int(HEIGHT * 0.02))])
        pygame.draw.line(surface, (28, 22, 20), (head_cx - int(HEIGHT * 0.03), head_cy + int(HEIGHT * 0.04)), (head_cx - int(HEIGHT * 0.05), head_cy + int(HEIGHT * 0.09)), 4)
        pygame.draw.line(surface, (28, 22, 20), (head_cx + int(HEIGHT * 0.03), head_cy + int(HEIGHT * 0.04)), (head_cx + int(HEIGHT * 0.05), head_cy + int(HEIGHT * 0.09)), 4)

        # 奔跑的行人剪影
        runner_x = int(WIDTH * 0.3 + math.sin(time_ms * 0.008) * 8)
        runner_y = path_y - int(HEIGHT * 0.02)
        pygame.draw.circle(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.08)), int(HEIGHT * 0.012))
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.065)), (runner_x, runner_y - int(HEIGHT * 0.02)), 3)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.055)), (runner_x + int(WIDTH * 0.025), runner_y - int(HEIGHT * 0.04)), 2)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.055)), (runner_x - int(WIDTH * 0.018), runner_y - int(HEIGHT * 0.03)), 2)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.03)), (runner_x + int(WIDTH * 0.02), runner_y + int(HEIGHT * 0.015)), 3)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.03)), (runner_x - int(WIDTH * 0.018), runner_y + int(HEIGHT * 0.01)), 3)

        # 枫树群与层次前景
        leaf_colors = [(210, 80, 40), (190, 45, 35), (235, 140, 60), (175, 55, 30)]
        tree_positions = [int(WIDTH * p) for p in (0.15, 0.28, 0.4, 0.55, 0.72, 0.9)]
        for tx in tree_positions:
            trunk_h = int(HEIGHT * (0.20 + (0.02 if tx > WIDTH * 0.5 else 0)))
            trunk_w = int(HEIGHT * 0.01)
            base_x = tx
            base_y = ground_y
            pygame.draw.rect(surface, (80, 40, 30), (base_x, base_y - trunk_h, trunk_w, trunk_h))
            pygame.draw.line(surface, (110, 70, 50), (base_x + trunk_w // 2, base_y - trunk_h), (base_x + trunk_w // 2, base_y - trunk_h - int(HEIGHT * 0.05)), 3)
            leaves = int(HEIGHT * 0.08)
            for layer in range(4):
                radius = leaves - layer * int(HEIGHT * 0.015)
                color = leaf_colors[layer % len(leaf_colors)]
                pygame.draw.circle(surface, color, (base_x + trunk_w // 2, base_y - trunk_h + layer * int(HEIGHT * 0.05)), radius)
                pygame.draw.circle(surface, (35, 15, 15), (base_x + trunk_w // 2, base_y - trunk_h + layer * int(HEIGHT * 0.05)), int(radius * 0.18), 2)

        # 飘落枫叶群
        for i in range(22):
            lx = int((i * 52 + time_ms * 0.018 + (i % 4) * 10) % WIDTH)
            ly = int(ground_y - int(HEIGHT * 0.12) + math.sin(time_ms * 0.012 + i) * int(HEIGHT * 0.03) + i * int(HEIGHT * 0.01))
            leaf_color = leaf_colors[i % len(leaf_colors)]
            anchor = (lx, ly)
            pygame.draw.line(surface, (80, 30, 20), (lx, ly - 8), (lx - 4, ly - 4), 1)
            pygame.draw.polygon(surface, leaf_color, [
                (lx, ly),
                (lx + 6, ly + 2),
                (lx + 3, ly + 10),
                (lx - 3, ly + 12),
                (lx - 8, ly + 6)
            ])

        # 地面落叶堆
        for i in range(12):
            fx = int(WIDTH * 0.05 + i * WIDTH * 0.08 + math.cos(time_ms * 0.005 + i) * 8)
            fy = int(ground_y - int(HEIGHT * 0.02) + (i % 3) * int(HEIGHT * 0.01))
            color = leaf_colors[(i + 2) % len(leaf_colors)]
            pygame.draw.polygon(surface, color, [
                (fx, fy),
                (fx + 10, fy + 3),
                (fx + 7, fy + 12),
                (fx - 4, fy + 10),
                (fx - 8, fy + 5)
            ])

        # 底部前景暗色遮罩
        grad_h = int(HEIGHT * 0.18)
        front_surf = pygame.Surface((WIDTH, grad_h), pygame.SRCALPHA)
        for i in range(grad_h):
            alpha = int(120 * (i / grad_h))
            pygame.draw.line(front_surf, (20, 12, 10, alpha), (0, i), (WIDTH, i))
        surface.blit(front_surf, (0, ground_y - grad_h))

    if bg == BG_ICE:
        # ===== 冰雪夜晚童话场景：基础骨架 =====
        # 1. 夜空渐变（保留整屏渐变但颜色略微偏冷）
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(8 + ratio * 28)
            g = int(18 + ratio * 36)
            b = int(50 + ratio * 90)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))

        # 2. 月亮（相对定位并微光）
        moon_x = int(WIDTH * 0.18)
        moon_y = int(HEIGHT * 0.18)
        moon_radius = int(max(14, WIDTH * 0.03))
        pygame.draw.circle(surface, (220, 220, 255), (moon_x, moon_y), moon_radius)
        # 月亮光晕
        for i in range(1, 5):
            alpha = max(8, 56 - i * 10)
            glow_surf = pygame.Surface((moon_radius*4, moon_radius*4), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (220, 220, 255, alpha), (moon_radius*2, moon_radius*2), moon_radius + i*int(moon_radius*0.6))
            surface.blit(glow_surf, (moon_x - moon_radius*2, moon_y - moon_radius*2), special_flags=pygame.BLEND_RGBA_ADD)

        # 3. 地面积雪（不规则多边形+渐变，使用相对高度）
        snow_top = min(HEIGHT - int(HEIGHT * 0.10), near_y + int(HEIGHT * 0.06))
        snow_poly = [(0, HEIGHT), (0, snow_top), (WIDTH//4, snow_top - int(HEIGHT * 0.02)), (WIDTH//2, snow_top - int(HEIGHT * 0.015)), (WIDTH*3//4, snow_top - int(HEIGHT * 0.03)), (WIDTH, snow_top), (WIDTH, HEIGHT)]
        pygame.draw.polygon(surface, (235, 245, 255), snow_poly)
        for i in range(30):
            alpha = int(120 * (1 - i/30))
            # 使用半透明渐变线条增强地面过渡
            line_surf = pygame.Surface((WIDTH, 1), pygame.SRCALPHA)
            line_surf.fill((220, 230, 255, max(8, alpha)))
            surface.blit(line_surf, (0, snow_top + i))

        # 3.5 冰面前景：僵尸与奔跑的人类剪影
        humans = [0.18, 0.32, 0.53, 0.68, 0.82]
        for i, px in enumerate(humans):
            base_x = int(WIDTH * px + math.sin(time_ms * 0.002 + i) * 8)
            body_y = snow_top + int(HEIGHT * 0.04)
            leg_offset = int(math.sin(time_ms * 0.004 + i * 1.4) * 4)
            if i % 2 == 0:
                # 僵尸：双臂张开，缓慢前行
                head_y = body_y - int(HEIGHT * 0.11)
                pygame.draw.circle(surface, (32, 32, 38), (base_x, head_y), int(HEIGHT * 0.015))
                pygame.draw.line(surface, (32, 32, 38), (base_x, head_y + int(HEIGHT * 0.015)), (base_x, body_y - int(HEIGHT * 0.04)), 4)
                arm_y = body_y - int(HEIGHT * 0.08)
                pygame.draw.line(surface, (32, 32, 38), (base_x, arm_y), (base_x - int(WIDTH * 0.04), arm_y - int(HEIGHT * 0.01)), 4)
                pygame.draw.line(surface, (32, 32, 38), (base_x, arm_y), (base_x + int(WIDTH * 0.04), arm_y + int(HEIGHT * 0.01)), 4)
                pygame.draw.line(surface, (32, 32, 38), (base_x, body_y - int(HEIGHT * 0.04)), (base_x - int(WIDTH * 0.02), body_y + int(HEIGHT * 0.02) + leg_offset), 4)
                pygame.draw.line(surface, (32, 32, 38), (base_x, body_y - int(HEIGHT * 0.04)), (base_x + int(WIDTH * 0.02), body_y + int(HEIGHT * 0.025) - leg_offset), 4)
                eye_y = head_y - int(HEIGHT * 0.02)
                pygame.draw.circle(surface, (140, 235, 200), (base_x - int(WIDTH * 0.01), eye_y), 2)
                pygame.draw.circle(surface, (140, 235, 200), (base_x + int(WIDTH * 0.01), eye_y), 2)
                # 僵尸脚下的瘀伤圆点
                pygame.draw.circle(surface, (80, 100, 110), (base_x, body_y - int(HEIGHT * 0.03)), 2)
            else:
                # 奔跑的人类：前倾挥臂，快速逃离
                head_y = body_y - int(HEIGHT * 0.12)
                pygame.draw.circle(surface, (20, 20, 20), (base_x, head_y), int(HEIGHT * 0.014))
                torso_top = head_y + int(HEIGHT * 0.02)
                pygame.draw.line(surface, (20, 20, 20), (base_x, torso_top), (base_x, body_y - int(HEIGHT * 0.04)), 4)
                arm_swing = int(math.sin(time_ms * 0.008 + i * 1.2) * int(WIDTH * 0.02))
                pygame.draw.line(surface, (20, 20, 20), (base_x, torso_top + int(HEIGHT * 0.02)), (base_x - arm_swing, torso_top + int(HEIGHT * 0.07)), 3)
                pygame.draw.line(surface, (20, 20, 20), (base_x, torso_top + int(HEIGHT * 0.02)), (base_x + arm_swing, torso_top + int(HEIGHT * 0.07)), 3)
                pygame.draw.line(surface, (20, 20, 20), (base_x, body_y - int(HEIGHT * 0.04)), (base_x - int(WIDTH * 0.03), body_y + int(HEIGHT * 0.02) + leg_offset), 4)
                pygame.draw.line(surface, (20, 20, 20), (base_x, body_y - int(HEIGHT * 0.04)), (base_x + int(WIDTH * 0.04), body_y + int(HEIGHT * 0.01) - leg_offset), 4)
                pygame.draw.line(surface, (20, 20, 20), (base_x, body_y - int(HEIGHT * 0.06)), (base_x + int(WIDTH * 0.02), body_y - int(HEIGHT * 0.02)), 3)
                pygame.draw.line(surface, (20, 20, 20), (base_x, body_y - int(HEIGHT * 0.06)), (base_x - int(WIDTH * 0.02), body_y - int(HEIGHT * 0.02)), 3)
                # 奔跑时的风吹发型
                pygame.draw.line(surface, (20, 20, 20), (base_x - int(WIDTH * 0.01), head_y - int(HEIGHT * 0.01)), (base_x - int(WIDTH * 0.035), head_y - int(HEIGHT * 0.02)), 2)
                pygame.draw.line(surface, (20, 20, 20), (base_x + int(WIDTH * 0.01), head_y - int(HEIGHT * 0.01)), (base_x + int(WIDTH * 0.03), head_y - int(HEIGHT * 0.025)), 2)

        # 额外的脚印与雪地动态
        for i in range(5):
            fx = int(WIDTH * (0.12 + i * 0.16))
            fy = snow_top + int(HEIGHT * 0.03) + int(math.sin(time_ms * 0.004 + i) * 4)
            pygame.draw.circle(surface, (200, 230, 245), (fx, fy), 3)
            pygame.draw.circle(surface, (170, 210, 235), (fx + 6, fy + 4), 2)

        # 4. 雪花粒子系统（67个）
        if not hasattr(draw_background, "ice_snow_particles"):
            draw_background.ice_snow_particles = [
                {
                    "x": random.uniform(0, WIDTH),
                    "y": random.uniform(0, HEIGHT),
                    "r": random.randint(1, 3),
                    "speed": random.uniform(0.5, 1.5),
                    "drift": random.uniform(-0.3, 0.3)
                }
                for _ in range(67)
            ]
        # 更新并绘制雪花
        for p in draw_background.ice_snow_particles:
            p["y"] += p["speed"]
            p["x"] += p["drift"]
            if p["y"] > HEIGHT:
                p["y"] = -5
                p["x"] = random.uniform(0, WIDTH)
            if p["x"] < 0:
                p["x"] = WIDTH
            if p["x"] > WIDTH:
                p["x"] = 0
            pygame.draw.circle(surface, (255, 255, 255), (int(p["x"]), int(p["y"])), p["r"])

        # ===== 增强层：冰雪环境的微光与色偏（不改变雪花数量） =====
        try:
            ice_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            t = time_ms * 0.00025
            # 冰蓝色调光斑，随时间轻微移动
            for i, col in enumerate([(180, 210, 255, 18), (160, 230, 255, 12)]):
                cx = int(WIDTH * (0.25 + 0.12 * math.cos(t * (1 + i))))
                cy = int(HEIGHT * (0.2 + 0.1 * math.sin(t * (1.2 + i))))
                radius = int(max(WIDTH, HEIGHT) * (0.4 - i * 0.1))
                pygame.draw.circle(ice_surf, col, (cx, cy), radius)
            # 轻微光晕叠加
            surface.blit(ice_surf, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
        except Exception:
            pass

        # 冰面裂缝（若分辨率较高则增强） — 视觉上打破单调
        try:
            crack_count = 4
            for i in range(crack_count):
                start_x = random.randint(int(WIDTH * 0.15), int(WIDTH * 0.85))
                start_y = snow_top + random.randint(4, int(HEIGHT * 0.02))
                segs = random.randint(3, 6)
                pts = [(start_x, start_y)]
                for s_i in range(segs):
                    nx = pts[-1][0] + random.randint(-40, 40)
                    ny = pts[-1][1] + random.randint(8, 24)
                    pts.append((nx, ny))
                pygame.draw.lines(surface, (200, 220, 235), False, pts, max(1, s(1)))
                # 细微光线高光
                highlight = [(x, y - 1) for (x, y) in pts]
                pygame.draw.lines(surface, (240, 250, 255), False, highlight, max(1, s(1)))
        except Exception:
            pass


def draw_lava_overlay(surface, time_ms=0):
    """绘制钻石触发后的岩浆滴落与平台岩浆效果"""
    global lava_drops
    if not AFRICAN_HELL_MODE:
        return

    if not lava_drops:
        lava_drops = [
            {
                'x': random.uniform(0, WIDTH),
                'y': random.uniform(-HEIGHT * 0.5, 0),
                'speed': random.uniform(2.4, 4.0) * UI_SCALE,
                'r': random.randint(2, 4),
                'phase': random.uniform(0, math.pi * 2)
            }
            for _ in range(20)
        ]

    if not hasattr(draw_lava_overlay, 'lava_surface'):
        draw_lava_overlay.lava_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    lava_surface = draw_lava_overlay.lava_surface
    lava_surface.fill((0, 0, 0, 0))

    for drop in lava_drops:
        drop['y'] += drop['speed']
        drop['x'] += math.sin(time_ms * 0.004 + drop['phase']) * 0.6
        if drop['y'] > HEIGHT + s(24):
            drop['y'] = random.uniform(-HEIGHT * 0.3, 0)
            drop['x'] = random.uniform(0, WIDTH)
            drop['speed'] = random.uniform(2.4, 4.0) * UI_SCALE
            drop['phase'] = random.uniform(0, math.pi * 2)

        color = (255, 140, 0, 220)
        pygame.draw.circle(lava_surface, color, (int(drop['x']), int(drop['y'])), drop['r'])
        pygame.draw.circle(lava_surface, (255, 220, 120, 180), (int(drop['x']), int(drop['y'])), max(1, drop['r']//2))

    # シ岩浆流线效果
    if not hasattr(draw_lava_overlay, 'lava_streams'):
        draw_lava_overlay.lava_streams = [
            {
                'x': random.uniform(0, WIDTH),
                'y': random.uniform(-HEIGHT * 0.6, HEIGHT),
                'length': random.randint(s(40), s(80)),
                'speed': random.uniform(1.8, 3.2) * UI_SCALE,
                'thickness': random.randint(3, 6)
            }
            for _ in range(8)
        ]

    for stream in draw_lava_overlay.lava_streams:
        stream['y'] += stream['speed']
        if stream['y'] > HEIGHT + stream['length']:
            stream['y'] = random.uniform(-HEIGHT * 0.4, 0)
            stream['x'] = random.uniform(0, WIDTH)
            stream['speed'] = random.uniform(1.8, 3.2) * UI_SCALE
            stream['length'] = random.randint(s(40), s(80))
            stream['thickness'] = random.randint(3, 6)

        x = int(stream['x'])
        y0 = int(stream['y'])
        y1 = int(stream['y'] + stream['length'])
        alpha = int(120 + 80 * math.sin(time_ms * 0.003 + x * 0.05))
        color = (255, 120, 60, max(80, min(220, alpha)))
        pygame.draw.line(lava_surface, color, (x, y0), (x, y1), stream['thickness'])
        pygame.draw.line(lava_surface, (255, 190, 100, max(80, min(150, alpha))), (x + 1, y0), (x + 1, y1), 1)

    surface.blit(lava_surface, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)


def draw_menu(surface, buttons, ai_controller, time_ms=0, current_bg=BG_DEFAULT):
    """绘制开始菜单"""
    draw_background(surface, time_ms, current_bg)

    # 背景光粒子(漂浮)
    for i in range(22):
        px = int(WIDTH * 0.5 + math.sin(time_ms * 0.003 + i * 0.7) * WIDTH * 0.35)
        py = int(HEIGHT * 0.28 + math.cos(time_ms * 0.0025 + i * 0.9) * HEIGHT * 0.08)
        r = 2 + (math.sin(time_ms * 0.008 + i) + 1) * 1.2
        glow_s = pygame.Surface((int(r*3), int(r*3)), pygame.SRCALPHA)
        pygame.draw.circle(glow_s, (255, 255, 255, 55), (int(r*1.5), int(r*1.5)), int(r))
        surface.blit(glow_s, (px - r*1.5, py - r*1.5))

    # 立体渐变标题框
    rect_w, rect_h = 560, 120
    title_box = pygame.Rect(WIDTH // 2 - rect_w // 2, HEIGHT // 4 - 90, rect_w, rect_h)
    title_surf = pygame.Surface((rect_w, rect_h), pygame.SRCALPHA)
    for y in range(rect_h):
        ratio = y / rect_h
        grad = (
            int(12 + ratio * 170),
            int(65 + ratio * 90),
            int(160 + ratio * 80),
            200
        )
        pygame.draw.line(title_surf, grad, (0, y), (rect_w, y))
    pygame.draw.rect(title_surf, (255, 255, 255, 45), title_surf.get_rect(), border_radius=20)
    surface.blit(title_surf, title_box.topleft)
    pygame.draw.rect(surface, (255, 220, 130), title_box, border_radius=20, width=4)
    pygame.draw.rect(surface, (40, 45, 90), title_box, border_radius=20, width=2)

    # 标题文字
    font_big = scaled_font(42)
    font_small = scaled_font(18)

    title = font_big.render("SPONGE JUMP", True, (255, 255, 195))
    title_rect = title.get_rect(center=(WIDTH // 2, HEIGHT // 4 - 25))
    shadow = font_big.render("SPONGE JUMP", True, (20, 20, 40))
    surface.blit(shadow, (title_rect.x + 4, title_rect.y + 4))
    surface.blit(title, title_rect)

    # 子标题
    subtitle = font_small.render("Summer King Challenge, Master the Rhythm!", True, (220, 240, 255))
    subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, HEIGHT // 4 + 25))
    surface.blit(subtitle, subtitle_rect)

    # AI 状态指示（清晰显示当前开关）
    try:
        status_text = "AI托管: 开" if getattr(ai_controller, 'enabled', False) else "AI托管: 关"
        status_surf = font_small.render(status_text, True, (240, 240, 200))
        status_rect = status_surf.get_rect(center=(WIDTH // 2, subtitle_rect.bottom + s(18)))
        surface.blit(status_surf, status_rect)

        # GPU 使用模式提示（CUDA 可用显示模式二，否则显示模式一）
        mode_text = f"渲染模式: {GPU_MODE_LABEL}"
        mode_surf = font_small.render(mode_text, True, (220, 220, 180))
        mode_rect = mode_surf.get_rect(center=(WIDTH // 2, status_rect.bottom + s(18)))
        surface.blit(mode_surf, mode_rect)
    except Exception:
        pass

    # 按钮阴影与发光
    for button in buttons:
        button.draw(surface, font_small)

    # 音乐音量滑条（音乐开关下方）
    try:
        music_button = None
        for b in buttons:
            if isinstance(getattr(b, 'text', None), str) and b.text.startswith('音乐'):
                music_button = b
                break
        if music_button is not None:
            slider_w = music_button.rect.w
            slider_h = max(6, s(10))
            slider_x = music_button.rect.x
            slider_y = music_button.rect.y + music_button.rect.h + s(12)
            # 滑条背景
            pygame.draw.rect(surface, (70, 70, 90), (slider_x, slider_y, slider_w, slider_h), border_radius=slider_h // 2)
            # 滑条填充
            fill_w = int(slider_w * max(0.0, min(1.0, MUSIC_VOLUME)))
            pygame.draw.rect(surface, (120, 200, 255), (slider_x, slider_y, fill_w, slider_h), border_radius=slider_h // 2)
            # 拖拽按钮
            knob_x = slider_x + fill_w
            knob_r = max(s(7), 8)
            pygame.draw.circle(surface, (240, 240, 240), (knob_x, slider_y + slider_h // 2), knob_r)
            pygame.draw.circle(surface, (90, 90, 110), (knob_x, slider_y + slider_h // 2), knob_r, 2)
            tiny_font = scaled_font(6)
            vol_label = tiny_font.render(f'背景音量: {int(MUSIC_VOLUME * 100)}%', True, (240, 240, 220))
            surface.blit(vol_label, (slider_x, slider_y - s(24)))
    except Exception:
        pass

    # AI 灵敏度滑条（居中显示，仅在 AI 开启或 AI 按钮悬停时显示）
    try:
        slider_w = int(WIDTH * 0.45)
        slider_h = max(6, s(8))
        slider_x = WIDTH // 2 - slider_w // 2
        slider_y = HEIGHT // 2 + 120

        min_s = 0.5
        max_s = 2.0
        cur = getattr(ai_controller, 'dynamic_sensitivity', 1.0)
        cur = max(min_s, min(max_s, cur))

        # 仅在 AI 已开启或 AI 按钮被悬停时展示滑条，避免启动界面出现迷惑进度条
        ai_btn = None
        for b in buttons:
            t = getattr(b, 'text', '')
            if 'AI' in t or '托管' in t:
                ai_btn = b
                break
        show_slider = ai_controller.enabled or (ai_btn is not None and getattr(ai_btn, 'hovered', False))
        if show_slider:
            # 轨道
            pygame.draw.rect(surface, (80, 80, 110), (slider_x, slider_y, slider_w, slider_h), border_radius=4)
            # 填充部分
            fill_w = int((cur - min_s) / (max_s - min_s) * slider_w)
            pygame.draw.rect(surface, (120, 200, 255), (slider_x, slider_y, fill_w, slider_h), border_radius=4)

            # 拖拽按钮
            knob_x = slider_x + fill_w
            knob_r = s(10)
            pygame.draw.circle(surface, (230, 230, 230), (knob_x, slider_y + slider_h // 2), knob_r)
            pygame.draw.circle(surface, (100, 100, 120), (knob_x, slider_y + slider_h // 2), knob_r, 2)

            # 标签（中文）
            label = font_small.render(f'AI 灵敏度: {cur:.2f}', True, (240, 240, 240))
            surface.blit(label, (slider_x, slider_y - s(28)))
    except Exception:
        pass
    # 右下角小提示
    tip_font = scaled_font(22)
    tip = tip_font.render("Press ESC to Exit | Hover for Effects", True, (220, 220, 220))
    surface.blit(tip, (WIDTH - tip.get_width() - 20, HEIGHT - 40))

    # AI 状态提示已移除（该状态由菜单中的 AI 按钮直接显示，避免重复）

    # 绘制示例海绵宝宝 - 移到右上角不挡按钮
    demo = SpongeBob()
    demo.x = WIDTH - 100
    demo.y = HEIGHT - 150
    demo.draw(surface)


def draw_skin_select(surface, buttons, current_skin, time_ms=0, milestone_score=0, scroll_x=0):
    """绘制皮肤选择界面（支持水平滚动）"""
    draw_background(surface, time_ms)

    font_big = scaled_font(72)
    font_medium = scaled_font(48)
    font_small = scaled_font(24)

    # 如果是里程碑触发的皮肤选择，显示祝贺信息
    if milestone_score > 0:
        congrats_text = font_medium.render(f"Congratulations! Reached {milestone_score} points!", True, (255, 215, 0))
        congrats_rect = congrats_text.get_rect(center=(WIDTH // 2, 40))
        shadow = font_medium.render(f"Congratulations! Reached {milestone_score} points!", True, (150, 120, 0))
        surface.blit(shadow, (congrats_rect.x + 2, congrats_rect.y + 2))
        surface.blit(congrats_text, congrats_rect)
        title_y = 100
    else:
        title_y = 80

    # 标题
    title = font_big.render("Skin Selection", True, SPONGE_YELLOW)
    title_rect = title.get_rect(center=(WIDTH // 2, title_y))
    shadow = font_big.render("皮肤选择", True, (100, 80, 0))
    surface.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
    surface.blit(title, title_rect)

    # 可视区及内容参数
    box_width = 160
    box_height = 180
    box_y = HEIGHT // 2 - 80
    viewport_x = WIDTH // 2 - 310
    viewport_w = 620
    viewport_h = box_height + 10
    content_start_x = viewport_x + 10
    skin_items = [
        ("SpongeBob", SKIN_SPONGEBOB, "_draw_spongebob"),
        ("Bear Big", SKIN_XIONGDA, "_draw_xiongda"),
        ("Diga", SKIN_ULTRAMAN, "_draw_ultraman"),
        ("Kun Q Version", SKIN_KUN, "_draw_kun"),
        ("Godzilla", SKIN_GODZILLA, "_draw_godzilla")
    ]
    content_width = (box_width + 30) * len(skin_items) - 30

    # 滚动范围
    max_scroll_left = 0
    max_scroll_right = min(0, viewport_w - 20 - content_width)
    scroll_x = max(max_scroll_right, min(max_scroll_left, scroll_x))

    # 滚动箭头
    left_arrow = pygame.Rect(viewport_x - 48, box_y + 70, 36, 40)
    right_arrow = pygame.Rect(viewport_x + viewport_w + 12, box_y + 70, 36, 40)
    pygame.draw.rect(surface, (80, 80, 80), left_arrow, border_radius=6)
    pygame.draw.rect(surface, (80, 80, 80), right_arrow, border_radius=6)
    # 箭头符号
    pygame.draw.polygon(surface, (230, 230, 230), [(left_arrow.centerx + 7, left_arrow.centery-10), (left_arrow.centerx - 5, left_arrow.centery), (left_arrow.centerx + 7, left_arrow.centery+10)])
    pygame.draw.polygon(surface, (230, 230, 230), [(right_arrow.centerx - 7, right_arrow.centery-10), (right_arrow.centerx + 5, right_arrow.centery), (right_arrow.centerx - 7, right_arrow.centery+10)])

    # 范围裁剪，超出部分不显示
    old_clip = surface.get_clip()
    surface.set_clip(pygame.Rect(viewport_x, box_y, viewport_w, viewport_h))

    # 皮肤选项坐标生成
    slot_positions = []
    skin_items = [
        ("SpongeBob", SKIN_SPONGEBOB, "_draw_spongebob"),
        ("Bear Big", SKIN_XIONGDA, "_draw_xiongda"),
        ("Diga", SKIN_ULTRAMAN, "_draw_ultraman"),
        ("Kun Q Version", SKIN_KUN, "_draw_kun"),
        ("Godzilla", SKIN_GODZILLA, "_draw_godzilla")
    ]

    for i, (label, skin_key, draw_method) in enumerate(skin_items):
        x = int(content_start_x + i * (box_width + 30) + scroll_x)
        box = pygame.Rect(x, box_y, box_width, box_height)
        selected = current_skin == skin_key
        box_color = (100, 200, 100) if selected else (100, 100, 100)
        pygame.draw.rect(surface, box_color, box, border_radius=15, width=4 if selected else 2)
        pygame.draw.rect(surface, (255, 255, 255), box, border_radius=15)

        avatar = SpongeBob(skin_key)
        avatar.x = box.centerx
        avatar.y = box_y + 90
        avatar.squash = 1.0
        getattr(avatar, draw_method)(surface)

        name_text = font_small.render(label, True, BLACK)
        surface.blit(name_text, (box.centerx - name_text.get_width()//2, box_y + 130))

        if selected:
            selected_text = font_small.render("Currently Using", True, (0, 150, 0))
            surface.blit(selected_text, (box.centerx - selected_text.get_width()//2, box_y + 155))

        slot_positions.append(box)

    surface.set_clip(old_clip)

    # 绘制按钮
    for button in buttons:
        button.draw(surface, font_small)

    # 返回每个皮肤选项的区域，用于点击检测
    return slot_positions[0], slot_positions[1], slot_positions[2], slot_positions[3], slot_positions[4], left_arrow, right_arrow, max_scroll_right


def draw_bg_select(surface, buttons, current_bg, time_ms=0, scroll_x=0):
    """绘制背景选择界面（支持水平滚动）"""
    draw_background(surface, time_ms, current_bg)  # 使用当前背景

    font_big = scaled_font(72)
    font_medium = scaled_font(48)
    font_small = scaled_font(24)

    # 标题
    title = font_big.render("Background Selection", True, SPONGE_YELLOW)
    title_rect = title.get_rect(center=(WIDTH // 2, 80))
    shadow = font_big.render("Background Selection", True, (100, 80, 0))
    surface.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
    surface.blit(title, title_rect)

    # 可视区及内容参数
    box_width = 200
    box_height = 150
    box_y = HEIGHT // 2 - 60
    viewport_x = WIDTH // 2 - 310
    viewport_w = 620
    viewport_h = box_height + 10
    content_start_x = viewport_x + 10
    bg_items = [
        ("Starry Night", BG_DEFAULT),
        ("Beach Paradise", BG_BEACH),
        ("Bamboo Grove", BG_BAMBOO),
        ("Maple Bench", BG_MAPLE),
        ("Ice World Alliance", BG_ICE)
    ]
    content_width = (box_width + 30) * len(bg_items) - 30

    # 滚动范围
    max_scroll_left = 0
    max_scroll_right = min(0, viewport_w - 20 - content_width)
    scroll_x = max(max_scroll_right, min(max_scroll_left, scroll_x))

    # 滚动箭头
    left_arrow = pygame.Rect(viewport_x - 48, box_y + 60, 36, 40)
    right_arrow = pygame.Rect(viewport_x + viewport_w + 12, box_y + 60, 36, 40)
    pygame.draw.rect(surface, (80, 80, 80), left_arrow, border_radius=6)
    pygame.draw.rect(surface, (80, 80, 80), right_arrow, border_radius=6)
    # 箭头符号
    pygame.draw.polygon(surface, (230, 230, 230), [(left_arrow.centerx + 7, left_arrow.centery-10), (left_arrow.centerx - 5, left_arrow.centery), (left_arrow.centerx + 7, left_arrow.centery+10)])
    pygame.draw.polygon(surface, (230, 230, 230), [(right_arrow.centerx - 7, right_arrow.centery-10), (right_arrow.centerx + 5, right_arrow.centery), (right_arrow.centerx - 7, right_arrow.centery+10)])

    # 范围裁剪，超出部分不显示
    old_clip = surface.get_clip()
    surface.set_clip(pygame.Rect(viewport_x, box_y, viewport_w, viewport_h))

    # 背景选项
    slot_positions = []
    for i, (label, bg_key) in enumerate(bg_items):
        x = int(content_start_x + i * (box_width + 30) + scroll_x)
        box = pygame.Rect(x, box_y, box_width, box_height)
        selected = current_bg == bg_key
        box_color = (100, 200, 100) if selected else (100, 100, 100)
        pygame.draw.rect(surface, box_color, box, border_radius=15, width=4 if selected else 2)
        pygame.draw.rect(surface, (255, 255, 255), box, border_radius=15)

        # 绘制背景预览
        preview_surface = pygame.Surface((box_width - 20, box_height - 40))
        preview_surface.fill((35, 35, 40))
        draw_background(preview_surface, time_ms, bg_key)
        surface.blit(preview_surface, (x + 10, box_y + 10))

        name_text = font_small.render(label, True, BLACK)
        surface.blit(name_text, (box.centerx - name_text.get_width()//2, box_y + box_height - 25))

        if selected:
            selected_text = font_small.render("当前使用", True, (0, 150, 0))
            surface.blit(selected_text, (box.centerx - selected_text.get_width()//2, box_y + box_height - 5))

        slot_positions.append(box)

    surface.set_clip(old_clip)

    # 绘制按钮
    for button in buttons:
        button.draw(surface, font_small)

    default_bg_box = slot_positions[0] if len(slot_positions) > 0 else None
    beach_bg_box = slot_positions[1] if len(slot_positions) > 1 else None
    bamboo_bg_box = slot_positions[2] if len(slot_positions) > 2 else None
    maple_bg_box = slot_positions[3] if len(slot_positions) > 3 else None
    ice_bg_box = slot_positions[4] if len(slot_positions) > 4 else None
    return default_bg_box, beach_bg_box, bamboo_bg_box, maple_bg_box, ice_bg_box, left_arrow, right_arrow, max_scroll_right


def draw_endless_difficulty(surface, time_ms=0):
    """绘制无尽模式难度选择界面"""
    # 背景
    draw_background(surface, time_ms, BG_DEFAULT)
    
    # 半透明遮罩
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((10, 10, 30, 160))
    surface.blit(overlay, (0, 0))
    
    font_big = scaled_font(56)
    font_medium = scaled_font(36)
    font_small = scaled_font(24)
    
    # 标题
    title = font_big.render("选择难度", True, SPONGE_YELLOW)
    title_rect = title.get_rect(center=(WIDTH // 2, 120))
    shadow = font_big.render("选择难度", True, (100, 80, 0))
    surface.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
    surface.blit(title, title_rect)
    
    # 副标题
    subtitle = font_small.render("无尽模式", True, (200, 220, 255))
    surface.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 180))
    
    # 按钮尺寸
    btn_w, btn_h = s(200), s(80)
    gap = s(60)
    
    # 简单模式按钮
    easy_btn_x = WIDTH // 2 - gap // 2 - btn_w
    easy_btn_y = HEIGHT // 2
    
    # 困难模式按钮
    hard_btn_x = WIDTH // 2 + gap // 2
    hard_btn_y = HEIGHT // 2
    
    # 鼠标检测
    mouse_pos = pygame.mouse.get_pos()
    scale_x = WIDTH / BASE_WIDTH
    scale_y = HEIGHT / BASE_HEIGHT
    scaled_mouse_x = mouse_pos[0] / scale_x
    scaled_mouse_y = mouse_pos[1] / scale_y
    
    # 简单模式按钮
    easy_hover = (easy_btn_x <= scaled_mouse_x <= easy_btn_x + btn_w and 
                  easy_btn_y <= scaled_mouse_y <= easy_btn_y + btn_h)
    easy_color = (80, 180, 80) if easy_hover else (60, 150, 60)
    pygame.draw.rect(surface, easy_color, (easy_btn_x, easy_btn_y, btn_w, btn_h), border_radius=s(15))
    pygame.draw.rect(surface, (255, 255, 255), (easy_btn_x, easy_btn_y, btn_w, btn_h), border_radius=s(15), width=3)
    
    easy_text = font_medium.render("简单模式", True, (255, 255, 255))
    surface.blit(easy_text, (easy_btn_x + btn_w // 2 - easy_text.get_width() // 2, 
                            easy_btn_y + btn_h // 2 - easy_text.get_height() // 2))
    
    # 困难模式按钮
    hard_hover = (hard_btn_x <= scaled_mouse_x <= hard_btn_x + btn_w and 
                  hard_btn_y <= scaled_mouse_y <= hard_btn_y + btn_h)
    hard_color = (180, 80, 80) if hard_hover else (150, 60, 60)
    pygame.draw.rect(surface, hard_color, (hard_btn_x, hard_btn_y, btn_w, btn_h), border_radius=s(15))
    pygame.draw.rect(surface, (255, 255, 255), (hard_btn_x, hard_btn_y, btn_w, btn_h), border_radius=s(15), width=3)
    
    hard_text = font_medium.render("困难模式", True, (255, 255, 255))
    surface.blit(hard_text, (hard_btn_x + btn_w // 2 - hard_text.get_width() // 2, 
                            hard_btn_y + btn_h // 2 - hard_text.get_height() // 2))
    
    # 难度说明
    easy_desc = font_small.render("适合练习和休闲", True, (180, 220, 180))
    surface.blit(easy_desc, (easy_btn_x + btn_w // 2 - easy_desc.get_width() // 2, easy_btn_y + btn_h + s(20)))
    
    hard_desc = font_small.render("更具挑战性", True, (220, 180, 180))
    surface.blit(hard_desc, (hard_btn_x + btn_w // 2 - hard_desc.get_width() // 2, hard_btn_y + btn_h + s(20)))
    
    # 返回按钮
    back_btn_w, back_btn_h = s(140), s(50)
    back_btn_x = WIDTH // 2 - back_btn_w // 2
    back_btn_y = HEIGHT - s(100)
    
    back_hover = (back_btn_x <= scaled_mouse_x <= back_btn_x + back_btn_w and 
                  back_btn_y <= scaled_mouse_y <= back_btn_y + back_btn_h)
    back_color = (100, 150, 200) if back_hover else (80, 120, 160)
    pygame.draw.rect(surface, back_color, (back_btn_x, back_btn_y, back_btn_w, back_btn_h), border_radius=s(10))
    pygame.draw.rect(surface, (255, 255, 255), (back_btn_x, back_btn_y, back_btn_w, back_btn_h), border_radius=s(10), width=2)
    
    back_text = font_small.render("返回", True, (255, 255, 255))
    surface.blit(back_text, (back_btn_x + back_btn_w // 2 - back_text.get_width() // 2, 
                            back_btn_y + back_btn_h // 2 - back_text.get_height() // 2))
    
    # 返回按钮区域
    return pygame.Rect(easy_btn_x, easy_btn_y, btn_w, btn_h), pygame.Rect(hard_btn_x, hard_btn_y, btn_w, btn_h), pygame.Rect(back_btn_x, back_btn_y, back_btn_w, back_btn_h)


def draw_collection(surface, collection, time_ms=0, show_new_animation=False, new_star_time=0):
    """绘制收藏室界面 - 展示收集的非洲之星"""
    # 背景
    draw_background(surface, time_ms, BG_DEFAULT)
    
    # 半透明遮罩
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((10, 10, 30, 160))
    surface.blit(overlay, (0, 0))
    
    font_big = scaled_font(72)
    font_medium = scaled_font(48)
    font_small = scaled_font(24)
    font_tiny = scaled_font(18)
    
    # 标题
    title = font_big.render("收藏室", True, SPONGE_YELLOW)
    title_rect = title.get_rect(center=(WIDTH // 2, 80))
    shadow = font_big.render("收藏室", True, (100, 80, 0))
    surface.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
    surface.blit(title, title_rect)
    
    # 副标题
    subtitle = font_small.render("非洲之星收藏展示", True, (200, 220, 255))
    surface.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 130))
    
    # 收藏数量
    count_text = font_medium.render(f"共 {len(collection)} 颗", True, (255, 230, 150))
    surface.blit(count_text, (WIDTH // 2 - count_text.get_width() // 2, 170))
    
    # 收藏展示区域
    if len(collection) == 0:
        # 空收藏提示
        empty_text = font_small.render("还没有收藏品，快去收集非洲之星吧！", True, (180, 180, 180))
        surface.blit(empty_text, (WIDTH // 2 - empty_text.get_width() // 2, HEIGHT // 2))
    else:
        # 计算每行显示数量
        cols = 6  # 每行6个
        rows = (len(collection) + cols - 1) // cols
        
        start_x = WIDTH // 2 - (cols * 100) // 2
        start_y = 240
        
        for idx, star in enumerate(collection):
            row = idx // cols
            col = idx % cols
            
            x = start_x + col * 100
            y = start_y + row * 120
            
            # 检查是否是最新获得的（用于动画）
            is_new = show_new_animation and idx == len(collection) - 1
            
            # 绘制钻石
            diamond_color = (80, 170, 255)
            outer = [(x + 40, y), (x + 60, y + 25), (x + 40, y + 50), (x + 20, y + 25)]
            pygame.draw.polygon(surface, diamond_color, outer)
            pygame.draw.polygon(surface, (140, 210, 255), [(x + 40, y + 5), (x + 55, y + 25), (x + 40, y + 45), (x + 25, y + 25)])
            pygame.draw.line(surface, (255, 255, 255), (x + 40, y), (x + 40, y + 50), 1)
            pygame.draw.line(surface, (255, 255, 255), (x + 20, y + 25), (x + 60, y + 25), 1)
            pygame.draw.circle(surface, (220, 240, 255), (x + 40, y + 22), 3)
            
            # 新获得动画 - 闪烁光效
            if is_new:
                pulse = abs(math.sin(time_ms * 0.01))
                glow_surf = pygame.Surface((80, 80), pygame.SRCALPHA)
                alpha = int(100 + pulse * 100)
                pygame.draw.circle(glow_surf, (255, 230, 100, alpha), (40, 40), 35)
                surface.blit(glow_surf, (x, y - 15), special_flags=pygame.BLEND_RGBA_ADD)
                
                # "NEW" 标签
                new_text = font_tiny.render("NEW", True, (255, 100, 100))
                surface.blit(new_text, (x + 25, y - 20))
            
            # 显示获取时的分数
            score_text = font_tiny.render(f"{star.get('score', 0)}分", True, (200, 200, 200))
            surface.blit(score_text, (x + 15, y + 55))
    
    # 小二检视动画 - 如果有新获得的钻石
    if show_new_animation:
        # 计算动画持续时间（3秒）
        if pygame.time.get_ticks() - new_star_time < 3000:
            # 小二从右侧滑入
            xiaoer_x = WIDTH + 100
            slide_progress = min(1.0, (pygame.time.get_ticks() - new_star_time) / 500)
            xiaoer_x = int(WIDTH + 100 - slide_progress * 250)
            
            # 小二身体
            xiaoer_y = HEIGHT // 2 + 50
            pygame.draw.circle(surface, (139, 90, 43), (xiaoer_x, xiaoer_y), 40)  # 熊头
            pygame.draw.rect(surface, (139, 90, 43), (xiaoer_x - 25, xiaoer_y + 35, 50, 60), border_radius=10)  # 身体
            
            # 小二眼睛 - 好奇的表情
            eye_offset = math.sin(time_ms * 0.005) * 3
            pygame.draw.circle(surface, (255, 255, 255), (xiaoer_x - 12, xiaoer_y - 5), 12)
            pygame.draw.circle(surface, (255, 255, 255), (xiaoer_x + 12, xiaoer_y - 5), 12)
            pygame.draw.circle(surface, (0, 0, 0), (xiaoer_x - 12 + eye_offset, xiaoer_y - 5), 6)
            pygame.draw.circle(surface, (0, 0, 0), (xiaoer_x + 12 + eye_offset, xiaoer_y - 5), 6)
            
            # 小二鼻子
            pygame.draw.circle(surface, (100, 60, 30), (xiaoer_x, xiaoer_y + 8), 8)
            
            # 小二嘴巴 - 惊讶的O型
            pygame.draw.ellipse(surface, (80, 40, 20), (xiaoer_x - 8, xiaoer_y + 18, 16, 20))
            
            # 小二手臂 - 指向钻石
            arm_angle = math.sin(time_ms * 0.008) * 0.3
            pygame.draw.line(surface, (139, 90, 43), (xiaoer_x - 20, xiaoer_y + 40), 
                           (xiaoer_x - 60, xiaoer_y + 20 + int(math.sin(arm_angle) * 20)), 8)
            pygame.draw.line(surface, (139, 90, 43), (xiaoer_x + 20, xiaoer_y + 40), 
                           (xiaoer_x + 50, xiaoer_y + 30), 8)
            
            # 对话气泡
            bubble_x = xiaoer_x - 120
            bubble_y = xiaoer_y - 60
            bubble_w = 150
            bubble_h = 50
            
            # 气泡背景
            bubble_surf = pygame.Surface((bubble_w, bubble_h), pygame.SRCALPHA)
            pygame.draw.rect(bubble_surf, (255, 255, 255, 230), (0, 0, bubble_w, bubble_h), border_radius=10)
            surface.blit(bubble_surf, (bubble_x, bubble_y))
            pygame.draw.rect(surface, (100, 100, 100), (bubble_x, bubble_y, bubble_w, bubble_h), border_radius=10, width=2)
            
            # 气泡文字
            bubble_text = font_small.render("哇！钻石！", True, (50, 50, 50))
            surface.blit(bubble_text, (bubble_x + bubble_w // 2 - bubble_text.get_width() // 2, 
                                       bubble_y + bubble_h // 2 - bubble_text.get_height() // 2))
            
            # 气泡尾巴
            pygame.draw.polygon(surface, (255, 255, 255), [
                (xiaoer_x - 30, xiaoer_y + 10),
                (xiaoer_x - 50, bubble_y + bubble_h),
                (xiaoer_x - 10, bubble_y + bubble_h - 10)
            ])
    
    # 返回按钮
    btn_w, btn_h = s(160), s(50)
    btn_x = WIDTH // 2 - btn_w // 2
    btn_y = HEIGHT - s(80)
    
    # 按钮绘制
    mouse_pos = pygame.mouse.get_pos()
    scale_x = WIDTH / BASE_WIDTH
    scale_y = HEIGHT / BASE_HEIGHT
    scaled_mouse_x = mouse_pos[0] / scale_x
    scaled_mouse_y = mouse_pos[1] / scale_y
    
    is_hover = (btn_x <= scaled_mouse_x <= btn_x + btn_w and 
                btn_y <= scaled_mouse_y <= btn_y + btn_h)
    
    btn_color = (100, 150, 200) if is_hover else (80, 120, 160)
    pygame.draw.rect(surface, btn_color, (btn_x, btn_y, btn_w, btn_h), border_radius=s(10))
    pygame.draw.rect(surface, (255, 255, 255), (btn_x, btn_y, btn_w, btn_h), border_radius=s(10), width=2)
    
    btn_text = font_small.render("返回菜单", True, (255, 255, 255))
    surface.blit(btn_text, (btn_x + btn_w // 2 - btn_text.get_width() // 2, 
                           btn_y + btn_h // 2 - btn_text.get_height() // 2))
    
    # 返回按钮区域
    return pygame.Rect(btn_x, btn_y, btn_w, btn_h)


def draw_game_over(surface, score, best_score, mouse_pos):
    """绘制游戏结束画面，返回按钮区域"""
    # 使用 SRCALPHA 的半透明覆盖层，保证在不同平台上透明度一致
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 50, 180))
    surface.blit(overlay, (0, 0))
    """绘制游戏结束画面，返回按钮区域（改进版：居中、阴影、按钮样式）"""
    # 半透明遮罩
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((6, 8, 30, 200))
    surface.blit(overlay, (0, 0))

    # 对话框自适应尺寸（相对于屏幕）
    box_w = min(int(WIDTH * 0.72), s(760))
    box_h = min(int(HEIGHT * 0.58), s(520))
    box_x = (WIDTH - box_w) // 2
    box_y = (HEIGHT - box_h) // 2 - s(20)

    # 投影
    shadow = pygame.Surface((box_w + s(28), box_h + s(28)), pygame.SRCALPHA)
    pygame.draw.rect(shadow, (0, 0, 0, 120), (s(12), s(12), box_w, box_h), border_radius=max(8, s(20)))
    surface.blit(shadow, (box_x - s(12), box_y - s(12)))

    # 对话框（主体 + 边框）
    pygame.draw.rect(surface, (255, 255, 255), (box_x, box_y, box_w, box_h), border_radius=max(8, s(20)))
    pygame.draw.rect(surface, (255, 230, 120), (box_x, box_y, box_w, box_h), border_radius=max(8, s(20)), width=max(1, s(6)))

    # 顶部细条作为视觉重心
    stripe_h = s(26)
    pygame.draw.rect(surface, (255, 245, 200), (box_x, box_y, box_w, stripe_h), border_radius=max(6, s(20)))

    # 标题
    font_title = scaled_font(72)
    title = font_title.render("GAME OVER!", True, (200, 50, 50))
    title_rect = title.get_rect(center=(box_x + box_w // 2, box_y + stripe_h + s(36)))
    surface.blit(title, title_rect)

    # 分数显示（更靠近标题，留白更合理）
    font_score = scaled_font(36)
    score_text = font_score.render(f"Score: {score}", True, (50, 50, 50))
    best_text = font_score.render(f"Best: {best_score}", True, (200, 150, 0))
    surface.blit(score_text, (box_x + box_w // 2 - score_text.get_width() // 2, box_y + stripe_h + s(100)))
    surface.blit(best_text, (box_x + box_w // 2 - best_text.get_width() // 2, box_y + stripe_h + s(140)))

    # 按钮尺寸与位置（缩小以避免遮挡提示）
    btn_w = int(box_w * 0.5)
    btn_h = s(44)
    btn_x = box_x + box_w // 2 - btn_w // 2
    # 适当上移按钮，避免与底部提示重叠
    restart_rect = pygame.Rect(btn_x, box_y + box_h - s(170), btn_w, btn_h)
    home_rect = pygame.Rect(btn_x, box_y + box_h - s(110), btn_w, btn_h)

    # 按钮绘制函数（带 hover 发光）
    def _draw_button(rect, base_color, text):
        hovered = rect.collidepoint(mouse_pos)
        # 阴影
        pygame.draw.rect(surface, (20, 20, 20), (rect.x + s(4), rect.y + s(6), rect.w, rect.h), border_radius=max(6, s(12)))
        # 发光（hover）
        if hovered:
            glow = pygame.Surface((rect.w + s(16), rect.h + s(12)), pygame.SRCALPHA)
            pygame.draw.rect(glow, (255, 255, 220, 60), (0, 0, glow.get_width(), glow.get_height()), border_radius=max(8, s(14)))
            surface.blit(glow, (rect.x - s(8), rect.y - s(6)))
        # 主体与边框
        face = tuple(min(255, c + 18) for c in base_color) if hovered else base_color
        pygame.draw.rect(surface, face, rect, border_radius=max(6, s(12)))
        pygame.draw.rect(surface, (12, 12, 12), rect, border_radius=max(6, s(12)), width=max(1, s(3)))
        # 文字
        btn_font = scaled_font(24)
        txt = btn_font.render(text, True, WHITE)
        surface.blit(txt, txt.get_rect(center=rect.center))

    _draw_button(restart_rect, (34, 139, 34), "重新开始")
    _draw_button(home_rect, (70, 70, 160), "返回菜单")

    # 键盘提示（位于对话框底部）
    hint_font = scaled_font(26)
    hint = hint_font.render("按 R 重新开始", True, (100, 100, 100))
    surface.blit(hint, (box_x + box_w // 2 - hint.get_width() // 2, box_y + box_h - s(28)))

    return restart_rect, home_rect


# ========== 9. 游戏重置与主循环 ==========
# 游戏状态初始化、场景重置、主循环与事件处理


def reset_game(skin=SKIN_SPONGEBOB, mode=MODE_ENDLESS, level=1):
    """重置并返回新的 player 与初始平台链。"""
    global AFRICAN_HELL_MODE, lava_drops, endless_platforms_since_star
    AFRICAN_HELL_MODE = False
    lava_drops = []
    endless_platforms_since_star = 0
    if mode == MODE_LEVEL:
        platforms = generate_level_platforms(level)
    else:
        # 初始平台按像素缩放并作为起点
        start_platform = Platform(s(50), HEIGHT - s(150), s(120), s(40))
        platforms = [start_platform]

        # 生成初始平台链
        current = start_platform
        for _ in range(5):
            new_platform = generate_platform(current)
            platforms.append(new_platform)
            current = new_platform

    # 统一取起始平台对象
    if platforms:
        start_platform = platforms[0]
    else:
        start_platform = Platform(s(50), HEIGHT - s(150), s(120), s(40))
        platforms = [start_platform]

    # 创建玩家并放置在起始平台上（脚位于平台上方一点）
    player = SpongeBob(skin)
    player.x = start_platform.x + start_platform.width // 2
    player.y = start_platform.y + s(2)
    player.is_jumping = False
    player.is_charging = False
    player.vx = 0
    player.vy = 0
    player.score = 0

    # 尝试保留模块级别记录的最高分（如果存在）
    try:
        player.best_score = globals().get('GLOBAL_BEST_SCORE', 0)
    except Exception:
        player.best_score = 0

    return player, platforms


def draw_easter_egg(surface, time_ms):
    """绘制100分彩蛋 - 中间界面特效升级版"""
    center_x, center_y = WIDTH // 2, HEIGHT // 2

    # 背景渐变，昼夜交替
    for i in range(0, HEIGHT, 2):
        inter = i / HEIGHT
        base_color = (
            int(20 + inter * 40),
            int(30 + inter * 70),
            int(80 + (1-inter) * 120)
        )
        pygame.draw.line(surface, base_color, (0, i), (WIDTH, i), 2)

    # 旋转光束 + 中心速度线
    for angle in range(0, 360, 8):
        rad = math.radians(angle + time_ms * 0.1)
        start_r = 50
        end_r = 450
        start_x = center_x + math.cos(rad) * start_r
        start_y = center_y + math.sin(rad) * start_r
        end_x = center_x + math.cos(rad) * end_r
        end_y = center_y + math.sin(rad) * end_r

        intensity = int(140 + 115 * math.sin(time_ms * 0.006 + angle * 0.2))
        color = (min(255, intensity), min(255, intensity), min(255, 255 - intensity // 2))
        pygame.draw.line(surface, color, (start_x, start_y), (end_x, end_y), 3)

    # 中心能量脉冲圈
    pulse_base = abs(math.sin(time_ms * 0.005))
    for r in range(30, 210, 30):
        alpha = int(160 * (1 - r / 260) * (0.5 + pulse_base * 0.5))
        glow_val = int(255 * (0.6 + pulse_base * 0.4))
        pygame.draw.circle(surface, (glow_val, glow_val, 200), (center_x, center_y), int(r + pulse_base * 16), 4)

    # 彩带粒子
    random.seed(42)
    for i in range(45):
        tx = (time_ms * 0.2 + i * 60) % WIDTH
        ty = (i * 14 + math.sin(time_ms * 0.008 + i) * 18) % HEIGHT
        size = int(3 + abs(math.sin(time_ms * 0.015 + i)) * 3)
        col = (255, 220, random.randint(40, 80))
        pygame.draw.circle(surface, col, (int(tx), int(ty)), size)

    # 进阶运动粒子 (流星)
    for i in range(8):
        shift = (time_ms * 0.16 + i * 80) % (WIDTH * 2)
        px = int((shift) - WIDTH)
        py = int(HEIGHT * 0.2 + i * 60 + math.sin(time_ms * 0.007 + i) * 40)
        pygame.draw.line(surface, (255, 230, 120), (px, py), (px + 26, py + 8), 4)

    # 大字特效：100分成就
    font_title = scaled_font(96)
    font_subtitle = scaled_font(48)

    # 抖动量用于魔性动效
    shake_x = math.sin(time_ms * 0.02) * 3
    shake_y = math.cos(time_ms * 0.015) * 3

    title_text = "100分Achievement"
    title_shadow = font_title.render(title_text, True, (20, 20, 20))
    for dx, dy in [(-3, -3), (3, -3), (-3, 3), (3, 3)]:
        rect = title_shadow.get_rect(center=(center_x + dx + shake_x, center_y - 80 + dy + shake_y))
        surface.blit(title_shadow, rect)

    title = font_title.render(title_text, True, (255, 255, 160))
    title_rect = title.get_rect(center=(center_x + shake_x, center_y - 80 + shake_y))
    surface.blit(title, title_rect)

    # 中午字样（突出显示需求）
    mid_text = "中午成就：月下精英"
    mid = font_subtitle.render(mid_text, True, (255, 180, 90))
    mid_rect = mid.get_rect(center=(center_x, center_y - 25))
    surface.blit(mid, mid_rect)

    # 中午成就徽章与粒子（渲染更精致）
    badge_radius = 40
    for ring in range(1, 5):
        ring_alpha = max(0, 120 - ring * 20)
        ring_color = (255, 235, 150, ring_alpha)
        ring_surf = pygame.Surface((badge_radius * 4, badge_radius * 4), pygame.SRCALPHA)
        pygame.draw.circle(ring_surf, ring_color, (badge_radius * 2, badge_radius * 2), badge_radius + ring * 8, 3)
        surface.blit(ring_surf, (center_x - badge_radius * 2, center_y + 40 - badge_radius * 2))

    # 中午皇冠
    crown_points = [
        (center_x - 38, center_y + 35), (center_x - 20, center_y + 15),
        (center_x - 10, center_y + 37), (center_x, center_y + 15),
        (center_x + 10, center_y + 37), (center_x + 20, center_y + 15),
        (center_x + 38, center_y + 35)
    ]
    pygame.draw.polygon(surface, (255, 235, 80), crown_points)
    pygame.draw.polygon(surface, (190, 150, 30), crown_points, 2)

    # 徽章文字说明
    badge_font = scaled_font(30)
    badge_text = badge_font.render("中午王者", True, (255, 220, 90))
    badge_text_rect = badge_text.get_rect(center=(center_x, center_y + 50))
    surface.blit(badge_text, badge_text_rect)

    # 徽章周围闪烁粒子
    for i in range(20):
        angle = i * (2 * math.pi / 20) + time_ms * 0.004
        rad = badge_radius + 16 + math.sin(time_ms * 0.02 + i) * 6
        px = center_x + math.cos(angle) * rad
        py = center_y + 40 + math.sin(angle) * rad
        glow_size = 2 + (math.sin(time_ms * 0.03 + i) + 1) / 2 * 2
        glow_color = (255, 230, 180)
        pygame.draw.circle(surface, glow_color, (int(px), int(py)), int(glow_size))

    # 强化副标题变换
    subtitle_text = "跳跃到 100 分! 继续冲刺!"
    bob = math.sin(time_ms * 0.012) * 6
    subtitle = font_subtitle.render(subtitle_text, True, (180, 250, 255))
    subtitle_rect = subtitle.get_rect(center=(center_x, center_y + 35 + bob))
    pygame.draw.rect(surface, (0, 0, 0, 80), (subtitle_rect.x - 12, subtitle_rect.y - 6, subtitle_rect.width + 24, subtitle_rect.height + 12), border_radius=8)
    surface.blit(subtitle, subtitle_rect)

    # 强制提示操作
    hint_font = scaled_font(28)
    hint = hint_font.render("按 空格键/点击继续游戏", True, (240, 240, 240))
    hint_rect = hint.get_rect(center=(center_x, center_y + 110))
    surface.blit(hint, hint_rect)

    # 副标题 - "还在跳吗"
    subtitle_text = "还在跳吗！！"
    subtitle_y = 280 + math.sin(time_ms * 0.008) * 5  # 上下浮动

    # 副标题描边
    for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3), (-3, -3), (3, 3)]:
        outline = font_subtitle.render(subtitle_text, True, (0, 0, 0))
        outline_rect = outline.get_rect(center=(center_x + dx, subtitle_y + dy))
        surface.blit(outline, outline_rect)

    # 副标题主体 - 渐变蓝色
    subtitle = font_subtitle.render(subtitle_text, True, (100, 200, 255))
    subtitle_rect = subtitle.get_rect(center=(center_x, subtitle_y))
    surface.blit(subtitle, subtitle_rect)

    # 惊叹号特效
    exclamation_color = (255, 200, 0)
    for i, offset in enumerate([-30, 0, 30]):
        ex_y = subtitle_y - 40 + math.sin(time_ms * 0.01 + i) * 10
        pygame.draw.polygon(surface, exclamation_color, [
            (center_x + 120 + offset, ex_y),
            (center_x + 130 + offset, ex_y - 40),
            (center_x + 125 + offset, ex_y - 50),
            (center_x + 115 + offset, ex_y - 50),
            (center_x + 110 + offset, ex_y - 40)
        ])
        pygame.draw.circle(surface, exclamation_color, (int(center_x + 120 + offset), int(ex_y + 10)), 5)

    # 动漫风格对话框
    box_width, box_height = 500, 150
    box_x, box_y = center_x - box_width // 2, 360

    # 对话框背景 - 半透明
    dialog_surface = pygame.Surface((box_width, box_height), pygame.SRCALPHA)
    pygame.draw.rect(dialog_surface, (255, 255, 255, 220), (0, 0, box_width, box_height), border_radius=20)
    pygame.draw.rect(dialog_surface, (255, 100, 100, 255), (0, 0, box_width, box_height), border_radius=20, width=4)
    surface.blit(dialog_surface, (box_x, box_y))

    # 激励文字
    font_motivation = scaled_font(36)
    motivation_lines = [
        "100分了！你是个狠人！",
        "但生活不只有跳跃，",
        "还有诗和远方！"
    ]

    for i, line in enumerate(motivation_lines):
        text = font_motivation.render(line, True, (50, 50, 50))
        text_rect = text.get_rect(center=(center_x, box_y + 40 + i * 35))
        surface.blit(text, text_rect)

    # 闪烁的继续提示
    blink = abs(math.sin(time_ms * 0.005))
    continue_color = (int(255 * blink), int(255 * blink), int(255 * blink))
    font_continue = scaled_font(32)
    continue_text = font_continue.render("按空格键或点击鼠标继续挑战", True, continue_color)
    continue_rect = continue_text.get_rect(center=(center_x, HEIGHT - 100))
    surface.blit(continue_text, continue_rect)

    # 绘制海绵宝宝的反应（震惊/佩服表情）
    sponge_x, sponge_y = center_x - 200, HEIGHT - 180
    # 简化的海绵宝宝头像表示震惊
    pygame.draw.rect(surface, (255, 220, 50), (sponge_x - 30, sponge_y - 30, 60, 60), border_radius=5)
    # 震惊的眼睛
    pygame.draw.circle(surface, (255, 255, 255), (sponge_x - 12, sponge_y - 5), 12)
    pygame.draw.circle(surface, (255, 255, 255), (sponge_x + 12, sponge_y - 5), 12)
    pygame.draw.circle(surface, (0, 0, 0), (sponge_x - 12, sponge_y - 5), 6)
    pygame.draw.circle(surface, (0, 0, 0), (sponge_x + 12, sponge_y - 5), 6)
    # 震惊的嘴巴（O型）
    pygame.draw.ellipse(surface, (100, 50, 50), (sponge_x - 8, sponge_y + 10, 16, 20))

    # 右侧熊大的反应
    bear_x, bear_y = center_x + 200, HEIGHT - 180
    pygame.draw.circle(surface, (139, 90, 43), (bear_x, bear_y), 35)
    # 佩服的眼神
    pygame.draw.circle(surface, (255, 255, 255), (bear_x - 10, bear_y - 5), 10)
    pygame.draw.circle(surface, (255, 255, 255), (bear_x + 10, bear_y - 5), 10)
    pygame.draw.circle(surface, (0, 0, 0), (bear_x - 10, bear_y - 5), 5)
    pygame.draw.circle(surface, (0, 0, 0), (bear_x + 10, bear_y - 5), 5)
    # 竖起大拇指的简化表示
    pygame.draw.rect(surface, (139, 90, 43), (bear_x + 30, bear_y - 20, 15, 30), border_radius=5)
    pygame.draw.circle(surface, (100, 60, 30), (bear_x + 37, bear_y - 25), 8)


def main():
    global MUSIC_VOLUME, AFRICAN_HELL_MODE, lava_drops
    # 主循环入口，管理游戏各个状态和界面切换
    game_state = MENU
    player = None
    platforms = []
    current_platform_idx = 0
    camera_x = 0
    target_camera_x = 0
    camera_y = 0
    target_camera_y = 0
    restart_button_rect = None
    home_button_rect = None

    # 彩蛋相关
    easter_egg_triggered = False  # 是否已经触发过100分彩蛋
    easter_egg_start_time = 0     # 彩蛋开始时间

    # 当前皮肤
    current_skin = SKIN_SPONGEBOB
    skin_scroll_x = 0

    # 当前背景
    current_bg = BG_DEFAULT
    bg_scroll_x = 0
    AFRICAN_HELL_MODE = False
    lava_drops = []
    # 收藏室 - 非洲之星收藏
    african_star_collection = []  # 收藏的非洲之星列表，每项包含获取时的分数和时间
    collection_show_new = False  # 是否显示新获得的收藏动画
    collection_new_star_time = 0
    achievement_text = None
    achievement_time = 0
    achievement_duration = 2200
    game_mode = MODE_ENDLESS
    current_level = 1
    level_success = False
    endless_difficulty = 'easy'  # 无尽模式难度：'easy' 或 'hard'
    auto_level_progress = True  # 关卡通过后自动进入下一关
    level_success_timestamp = 0
    unlocked_level = 1  # 关卡解锁进度：初始只解锁1
    last_level_click_time = 0
    last_level_click_idx = None
    pending_level = None
    ai_config_dirty = False

    # 关卡选择按钮（固定 10 关）
    level_buttons = []
    for i in range(1, 11):
        x = BASE_WIDTH // 2 - 250 + ((i - 1) % 5) * 100
        y = BASE_HEIGHT // 2 - 80 + ((i - 1) // 5) * 90
        level_buttons.append(Button(x, y, 90, 60, f'关卡{i}', (100, 130, 200), (140, 170, 230)))

    # LEVEL_SELECT 左上角返回主菜单按钮
    level_back_button = Button(20, 20, 140, 45, "返回主页", (160, 80, 80), (200, 100, 100))

    # 双击检测
    last_click_time = 0
    last_clicked_bg = None

    # 皮肤选择框（用于点击检测）
    sponge_box = None
    xiongda_box = None
    ultraman_box = None
    kun_box = None
    left_arrow_box = None
    right_arrow_box = None
    max_skin_scroll = 0

    # 背景选择框（用于点击检测）
    default_bg_box = None
    beach_bg_box = None
    bg_left_arrow_box = None
    bg_right_arrow_box = None
    max_bg_scroll = 0

    # 1000分里程碑相关
    milestone_score = 0  # 当前达到的里程碑分数
    last_skin_select_score = 0  # 上次触发皮肤选择的分数阈值


    # 创建菜单按钮（使用基准分辨率坐标，运行时会按当前屏幕等比例缩放）
    button_width = 200
    button_height = 50
    button_x = BASE_WIDTH // 2 - button_width // 2

    # 新增模式分割按钮：左边无尽模式、右边关卡模式
    # 两个模式按钮显示：靠近中间线，间隔较小
    center_x = BASE_WIDTH // 2
    gap = 20
    btn_w = button_width // 2
    start_endless_button = Button(center_x - gap//2 - btn_w, BASE_HEIGHT // 2 - 40, btn_w, button_height,
                                  "无尽模式", (50, 150, 50), (80, 200, 80))
    start_level_button = Button(center_x + gap//2, BASE_HEIGHT // 2 - 40, btn_w, button_height,
                                "关卡模式", (50, 120, 180), (80, 170, 220))
    ai_button = Button(button_x, BASE_HEIGHT // 2 + 25, button_width, button_height,
                       "AI托管: 关", (100, 100, 150), (130, 130, 180))
    music_button = Button(BASE_WIDTH - 180, 20, 160, 45, "音乐: 开" if MUSIC_ENABLED else "音乐: 关",
                          (100, 100, 150), (130, 130, 180))
    skin_button = Button(button_x, BASE_HEIGHT // 2 + 90, button_width, button_height,
                         "皮肤选择", (150, 100, 50), (200, 130, 70))
    bg_button = Button(button_x, BASE_HEIGHT // 2 + 155, button_width, button_height,
                       "背景选择", (100, 50, 150), (130, 80, 180))
    collection_button = Button(button_x, BASE_HEIGHT // 2 + 220, button_width, button_height,
                               "收藏室", (80, 120, 180), (100, 150, 220))
    shutdown_button = Button(BASE_WIDTH - 200, BASE_HEIGHT - 80, 180, 50, "玩炸了就点击", (200, 50, 50), (255, 100, 100))
    menu_buttons = [start_endless_button, start_level_button, ai_button, music_button, skin_button, bg_button, collection_button, shutdown_button]
    ai_controller = AIController()
    # 配置文件：保存 AI 开关与灵敏度以便跨次运行记忆
    try:
        config_path = os.path.join(os.path.dirname(__file__), 'ai_config.json')
    except Exception:
        config_path = 'ai_config.json'
    try:
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                cfg = json.load(f)
            ai_controller.enabled = bool(cfg.get('ai_enabled', ai_controller.enabled))
            ai_controller.dynamic_sensitivity = float(cfg.get('dynamic_sensitivity', ai_controller.dynamic_sensitivity))
            ai_button.text = "AI托管: 开" if ai_controller.enabled else "AI托管: 关"
    except Exception:
        pass

    # 技能按钮（基准坐标）
    skill_button = Button(BASE_WIDTH - 150, BASE_HEIGHT - 100, 120, 40, "奥特曼技能", (100, 100, 255), (130, 130, 255))

    # 皮肤界面按钮（基准坐标）
    back_button = Button(button_x, BASE_HEIGHT - 100, button_width, button_height,
                         "返回", (100, 100, 100), (150, 150, 150))
    skin_buttons = [back_button]

    # 背景界面按钮
    bg_buttons = [back_button]

    running = True
    while running:
        mouse_down = False
        mouse_up = False
        start_level = False
        mouse_pos = pygame.mouse.get_pos()
        # 计算缩放比例（基于原始设计分辨率 BASE_WIDTH x BASE_HEIGHT）
        scale_x = WIDTH / BASE_WIDTH
        scale_y = HEIGHT / BASE_HEIGHT

        # 先把所有常用按钮缩放到当前屏幕（保证后续的点击检测使用的是更新后的位置）
        for b in menu_buttons:
            b.update(mouse_pos, scale_x, scale_y)
        skill_button.update(mouse_pos, scale_x, scale_y)
        back_button.update(mouse_pos, scale_x, scale_y)
        if game_state == LEVEL_SELECT:
            for b in level_buttons:
                b.update(mouse_pos, scale_x, scale_y)
            level_back_button.update(mouse_pos, scale_x, scale_y)

        for event in pygame.event.get():
            if event.type == MUSIC_END_EVENT:
                if MUSIC_ENABLED:
                    play_next_music()
            elif event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                    # 处理鼠标按下（包含左键/右键/技能）
                    # 先处理游戏内的右键取消蓄力与技能点击
                    if game_state == PLAYING:
                        # 右键取消蓄力
                        if getattr(event, 'button', None) == 3:
                            if player and player.is_charging:
                                player.cancel_charge()
                        else:
                            # 左键或其他键视为开始按下
                            mouse_down = True
                            # 技能按钮（仅奥特曼）
                            try:
                                if player and player.skin == "ultraman" and skill_button.is_clicked(event):
                                    player.activate_skill()
                            except Exception:
                                # 避免因意外缺少方法或其它问题崩溃
                                pass
                    elif game_state == MENU:
                        # 菜单点击检测（使用已更新的按钮 rect）
                        try:
                            if start_endless_button.is_clicked(event):
                                # 进入无尽模式难度选择界面
                                game_state = ENDLESS_DIFFICULTY
                                lava_drops = []
                                previous_bg = None
                                achievement_text = None
                                achievement_time = 0
                            elif start_level_button.is_clicked(event):
                                game_state = LEVEL_SELECT
                                # 关卡选择界面，不立即开始游戏
                                current_level = 1
                                level_success = False
                            elif music_button.is_clicked(event):
                                toggle_music()
                                music_button.text = "音乐: 开" if MUSIC_ENABLED else "音乐: 关"
                            elif hasattr(event, 'pos') and music_button and music_button.rect.collidepoint(event.pos):
                                MUSIC_VOLUME = max(0.0, min(1.0, (event.pos[0] - music_button.rect.x) / float(music_button.rect.w or 1)))
                                try:
                                    if pygame.mixer.get_init():
                                        pygame.mixer.music.set_volume(MUSIC_VOLUME)
                                except Exception:
                                    pass
                            elif ai_button.is_clicked(event) or (hasattr(event, 'pos') and ai_button.original_rect.collidepoint(int(event.pos[0] / scale_x), int(event.pos[1] / scale_y))):
                                game_state = MENU
                                ai_controller.enabled = not ai_controller.enabled
                                ai_button.text = "AI托管: 开" if ai_controller.enabled else "AI托管: 关"
                                try:
                                    print(f"AI托管: {'开' if ai_controller.enabled else '关'}")
                                except Exception:
                                    pass
                                save_ai_config(config_path, ai_controller.enabled, ai_controller.dynamic_sensitivity)
                            else:
                                # 其它菜单区域检测：优先判断滑条点击
                                try:
                                    slider_w = int(WIDTH * 0.45)
                                    slider_x = WIDTH // 2 - slider_w // 2
                                    slider_y = HEIGHT // 2 + 120
                                    slider_h = max(6, s(8))
                                    min_s = 0.5
                                    max_s = 2.0
                                    # 仅当 AI 开启或 AI 按钮被悬停时显示/响应滑条
                                    ai_btn = None
                                    for b in menu_buttons:
                                        t = getattr(b, 'text', '')
                                        if 'AI' in t or '托管' in t:
                                            ai_btn = b
                                            break
                                    show_slider = ai_controller.enabled or (ai_btn is not None and getattr(ai_btn, 'hovered', False))
                                    if show_slider and hasattr(event, 'pos') and event.pos and slider_x <= event.pos[0] <= slider_x + slider_w and slider_y <= event.pos[1] <= slider_y + slider_h:
                                        rel = (event.pos[0] - slider_x) / slider_w
                                        val = min_s + rel * (max_s - min_s)
                                        new_sensitivity = round(val, 2)
                                        if new_sensitivity != ai_controller.dynamic_sensitivity:
                                            ai_controller.dynamic_sensitivity = new_sensitivity
                                            ai_config_dirty = True
                                    else:
                                        # 未点击滑条，继续检查其他按钮
                                        if skin_button.is_clicked(event):
                                            game_state = SKIN_SELECT
                                        elif bg_button.is_clicked(event):
                                            game_state = BG_SELECT
                                        elif collection_button.is_clicked(event):
                                            game_state = COLLECTION
                                        elif shutdown_button.is_clicked(event):
                                            shutdown_main()
                                except Exception:
                                    pass
                            
                        except Exception:
                            # 保护性捕获，避免单个按钮错误导致程序退出
                            pass
                    elif game_state == LEVEL_SELECT:
                        try:
                            # 左上角返回主页按钮
                            if level_back_button.is_clicked(event):
                                game_state = MENU
                                continue

                            # 关卡按钮点击
                            for idx, btn in enumerate(level_buttons, start=1):
                                if not btn.is_clicked(event):
                                    continue

                                # 未解锁关卡不能进入
                                if idx > unlocked_level:
                                    continue

                                now = pygame.time.get_ticks()
                                if last_level_click_idx == idx and now - last_level_click_time <= 350:
                                    # 双击确认进入关卡：先进入准备界面
                                    pending_level = idx
                                    game_state = LEVEL_INTRO
                                    current_level = idx
                                    level_success = False
                                    last_level_click_idx = None
                                    last_level_click_time = 0
                                    break
                                else:
                                    last_level_click_idx = idx
                                    last_level_click_time = now
                                    # 用户双击提示，避免误操作
                                    print(f"选中关卡{idx}，请再次双击进入")
                                    break

                            # 右下返回菜单（兼容鼠标右键）
                            if getattr(event, 'button', None) == 3:
                                game_state = MENU
                        except Exception:
                            pass
                    elif game_state == SKIN_SELECT:
                        try:
                            if back_button.is_clicked(event):
                                if milestone_score > 0:
                                    game_state = PLAYING
                                    if player is not None:
                                        player.skin = current_skin
                                else:
                                    game_state = MENU
                            elif left_arrow_box and left_arrow_box.collidepoint(event.pos):
                                skin_scroll_x = min(skin_scroll_x + 150, 0)
                            elif right_arrow_box and right_arrow_box.collidepoint(event.pos):
                                skin_scroll_x = max(skin_scroll_x - 150, max_skin_scroll)
                            elif sponge_box and sponge_box.collidepoint(event.pos):
                                current_skin = SKIN_SPONGEBOB
                                if milestone_score > 0 and player is not None:
                                    player.skin = current_skin
                            elif xiongda_box and xiongda_box.collidepoint(event.pos):
                                current_skin = SKIN_XIONGDA
                                if milestone_score > 0 and player is not None:
                                    player.skin = current_skin
                            elif ultraman_box and ultraman_box.collidepoint(event.pos):
                                current_skin = SKIN_ULTRAMAN
                                if milestone_score > 0 and player is not None:
                                    player.skin = current_skin
                            elif kun_box and kun_box.collidepoint(event.pos):
                                current_skin = SKIN_KUN
                                if milestone_score > 0 and player is not None:
                                    player.skin = current_skin
                            elif godzilla_box and godzilla_box.collidepoint(event.pos):
                                current_skin = SKIN_GODZILLA
                                if milestone_score > 0 and player is not None:
                                    player.skin = current_skin
                        except Exception:
                            pass
                    elif game_state == COLLECTION:
                        try:
                            if collection_back_rect.collidepoint(event.pos):
                                game_state = MENU
                        except Exception:
                            pass
                    elif game_state == ENDLESS_DIFFICULTY:
                        try:
                            if easy_btn_rect.collidepoint(event.pos):
                                # 选择简单模式，开始游戏
                                endless_difficulty = 'easy'
                                game_state = PLAYING
                                game_mode = MODE_ENDLESS
                                current_level = 1
                                level_success = False
                                player, platforms = reset_game(current_skin, mode=MODE_ENDLESS)
                                current_platform_idx = 0
                                camera_x = 0
                                target_camera_x = 0
                                camera_y = 0
                                target_camera_y = 0
                                ai_controller.is_charging = False
                                ai_controller.selected_power = None
                                ai_controller.selected_angle = None
                                ai_controller.selected_target = None
                                easter_egg_triggered = False
                                milestone_score = 0
                                last_skin_select_score = 0
                                AFRICAN_HELL_MODE = False
                            elif hard_btn_rect.collidepoint(event.pos):
                                # 选择困难模式，开始游戏
                                endless_difficulty = 'hard'
                                game_state = PLAYING
                                game_mode = MODE_ENDLESS
                                current_level = 1
                                level_success = False
                                player, platforms = reset_game(current_skin, mode=MODE_ENDLESS)
                                current_platform_idx = 0
                                camera_x = 0
                                target_camera_x = 0
                                camera_y = 0
                                target_camera_y = 0
                                ai_controller.is_charging = False
                                ai_controller.selected_power = None
                                ai_controller.selected_angle = None
                                ai_controller.selected_target = None
                                easter_egg_triggered = False
                                milestone_score = 0
                                last_skin_select_score = 0
                                AFRICAN_HELL_MODE = False
                            elif difficulty_back_rect.collidepoint(event.pos):
                                game_state = MENU
                        except Exception:
                            pass
                    elif game_state == BG_SELECT:
                        try:
                            if back_button.is_clicked(event):
                                game_state = MENU
                            elif bg_left_arrow_box and bg_left_arrow_box.collidepoint(event.pos):
                                bg_scroll_x = min(bg_scroll_x + 150, 0)
                            elif bg_right_arrow_box and bg_right_arrow_box.collidepoint(event.pos):
                                bg_scroll_x = max(bg_scroll_x - 150, max_bg_scroll)
                            elif default_bg_box and default_bg_box.collidepoint(event.pos):
                                current_time = pygame.time.get_ticks()
                                if last_clicked_bg == 'default' and current_time - last_click_time < 300:
                                    current_bg = BG_DEFAULT
                                    game_state = MENU
                                else:
                                    last_clicked_bg = 'default'
                                    last_click_time = current_time
                            elif beach_bg_box and beach_bg_box.collidepoint(event.pos):
                                current_time = pygame.time.get_ticks()
                                if last_clicked_bg == 'beach' and current_time - last_click_time < 300:
                                    current_bg = BG_BEACH
                                    game_state = MENU
                                else:
                                    last_clicked_bg = 'beach'
                                    last_click_time = current_time
                            elif bamboo_bg_box and bamboo_bg_box.collidepoint(event.pos):
                                current_time = pygame.time.get_ticks()
                                if last_clicked_bg == 'bamboo' and current_time - last_click_time < 300:
                                    current_bg = BG_BAMBOO
                                    game_state = MENU
                                else:
                                    last_clicked_bg = 'bamboo'
                                    last_click_time = current_time
                            elif maple_bg_box and maple_bg_box.collidepoint(event.pos):
                                current_time = pygame.time.get_ticks()
                                if last_clicked_bg == 'maple' and current_time - last_click_time < 300:
                                    current_bg = BG_MAPLE
                                    game_state = MENU
                                else:
                                    last_clicked_bg = 'maple'
                                    last_click_time = current_time
                            elif ice_bg_box and ice_bg_box.collidepoint(event.pos):
                                current_time = pygame.time.get_ticks()
                                if last_clicked_bg == 'ice' and current_time - last_click_time < 300:
                                    current_bg = BG_ICE
                                    game_state = MENU
                                else:
                                    last_clicked_bg = 'ice'
                                    last_click_time = current_time
                        except Exception:
                            pass
                    elif game_state == GAME_OVER:
                        try:
                            if restart_button_rect and restart_button_rect.collidepoint(event.pos):
                                game_state = PLAYING
                                player, platforms = reset_game(current_skin)
                                current_platform_idx = 0
                                camera_x = 0
                                target_camera_x = 0
                                camera_y = 0
                                target_camera_y = 0
                                ai_controller.is_charging = False
                                easter_egg_triggered = False
                            elif home_button_rect and home_button_rect.collidepoint(event.pos):
                                game_state = MENU
                                ai_controller.enabled = False
                                ai_button.text = "AI托管: 关"
                                try:
                                    cfg = {'ai_enabled': ai_controller.enabled, 'dynamic_sensitivity': ai_controller.dynamic_sensitivity}
                                    with open(config_path, 'w', encoding='utf-8') as f:
                                        json.dump(cfg, f)
                                except Exception:
                                    pass
                                easter_egg_triggered = False
                        except Exception:
                            pass

            elif event.type == pygame.MOUSEMOTION:
                # 菜单滑条拖动支持（按住左键拖动）
                try:
                    if game_state == MENU and pygame.mouse.get_pressed()[0]:
                        # AI灵敏度滑条
                        slider_w = int(WIDTH * 0.45)
                        slider_x = WIDTH // 2 - slider_w // 2
                        slider_y = HEIGHT // 2 + 120
                        slider_h = max(6, s(8))
                        min_s = 0.5
                        max_s = 2.0
                        ai_btn = None
                        for b in menu_buttons:
                            t = getattr(b, 'text', '')
                            if 'AI' in t or '托管' in t:
                                ai_btn = b
                                break
                        show_slider = ai_controller.enabled or (ai_btn is not None and getattr(ai_btn, 'hovered', False))
                        pos = pygame.mouse.get_pos()
                        if show_slider and slider_x <= pos[0] <= slider_x + slider_w and slider_y <= pos[1] <= slider_y + slider_h:
                            rel = (pos[0] - slider_x) / slider_w
                            val = min_s + rel * (max_s - min_s)
                            new_sensitivity = round(val, 2)
                            if new_sensitivity != ai_controller.dynamic_sensitivity:
                                ai_controller.dynamic_sensitivity = new_sensitivity
                                ai_config_dirty = True
                        # 音乐音量滑条
                        if music_button is not None:
                            slider_x = music_button.rect.x
                            slider_y = music_button.rect.y + music_button.rect.h + s(12)
                            slider_w = music_button.rect.w
                            slider_h = max(6, s(10))
                            if slider_x <= pos[0] <= slider_x + slider_w and slider_y <= pos[1] <= slider_y + slider_h:
                                MUSIC_VOLUME = max(0.0, min(1.0, (pos[0] - slider_x) / float(slider_w or 1)))
                                try:
                                    if pygame.mixer.get_init():
                                        pygame.mixer.music.set_volume(MUSIC_VOLUME)
                                except Exception:
                                    pass
                except Exception:
                    pass

            elif event.type == pygame.MOUSEBUTTONUP:
                if game_state == PLAYING:
                    mouse_up = True
                elif game_state == LEVEL_INTRO:
                    start_level = True
                elif game_state == MENU and ai_config_dirty:
                    save_ai_config(config_path, ai_controller.enabled, ai_controller.dynamic_sensitivity)
                    ai_config_dirty = False

            
            elif event.type == pygame.KEYDOWN:
                if game_state == LEVEL_INTRO and event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    start_level = True
                elif event.key == pygame.K_r:
                    if game_state == GAME_OVER:
                        if game_mode == MODE_LEVEL:
                            game_state = LEVEL_SELECT
                        else:
                            game_state = PLAYING
                            player, platforms = reset_game(current_skin, mode=MODE_ENDLESS)
                            current_platform_idx = 0
                            camera_x = 0
                            target_camera_x = 0
                            camera_y = 0
                            target_camera_y = 0
                            ai_controller.is_charging = False
                            easter_egg_triggered = False
                            previous_bg = None
                            achievement_text = None
                            achievement_time = 0
                    elif game_state == LEVEL_SUCCESS:
                        if current_level < 10:
                            current_level += 1
                            game_mode = MODE_LEVEL
                            level_success = False
                            game_state = PLAYING
                            player, platforms = reset_game(current_skin, mode=MODE_LEVEL, level=current_level)
                            current_platform_idx = 0
                            camera_x = 0
                            target_camera_x = 0
                            camera_y = 0
                            target_camera_y = 0
                            ai_controller.is_charging = False
                            ai_controller.selected_power = None
                            ai_controller.selected_angle = None
                            ai_controller.selected_target = None
                        else:
                            game_state = LEVEL_SELECT
                    elif event.key == pygame.K_SPACE and player and player.is_jumping and player.can_double_jump:
                        player.vy = -12
                        player.can_double_jump = False
                    elif event.key == pygame.K_ESCAPE:
                        if game_state == SKIN_SELECT:
                            game_state = MENU
                        elif game_state == LEVEL_INTRO:
                            game_state = LEVEL_SELECT
                            pending_level = None
                        elif game_state == COLLECTION:
                            game_state = MENU
                        elif game_state == ENDLESS_DIFFICULTY:
                            game_state = MENU
                        elif game_state in (PLAYING, LEVEL_SELECT, LEVEL_SUCCESS, GAME_OVER):
                            game_state = MENU
                    elif event.key == pygame.K_l:
                        if game_state == COLLECTION:
                            game_state = MENU
                    elif event.key == pygame.K_F11:
                        # F11 切换全屏
                        toggle_fullscreen()

        if game_state == MENU:
            draw_menu(screen, menu_buttons, ai_controller, pygame.time.get_ticks(), current_bg)

        elif game_state == LEVEL_SELECT:
            # 背景模糊化覆盖，避免点击旧菜单
            draw_menu(screen, menu_buttons, ai_controller, pygame.time.get_ticks(), current_bg)
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((20, 20, 20, 160))
            screen.blit(overlay, (0, 0))

            # 关卡选择面板
            level_font = scaled_font(28)
            info = level_font.render('请选择一个关卡（1-10）：达成>=200分通过', True, WHITE)
            screen.blit(info, (WIDTH//2 - info.get_width()//2, BASE_HEIGHT//2 - 170))

            for idx, btn in enumerate(level_buttons, start=1):
                # 根据解锁状态禁用按钮外观
                if idx <= unlocked_level:
                    btn.text_color = WHITE
                else:
                    btn.text_color = (200, 200, 200)
                btn.draw(screen, scaled_font(20))

                if idx > unlocked_level:
                    lock_text = scaled_font(18).render('锁定', True, (255, 100, 100))
                    screen.blit(lock_text, (btn.rect.centerx - lock_text.get_width() // 2, btn.rect.centery - lock_text.get_height() // 2))

            # 左上角返回主页按钮
            level_back_button.draw(screen, scaled_font(22))

            # 说明文字
            back_text = level_font.render('双击关卡进入；达成>=200分解锁下一关（1-10）', True, WHITE)
            screen.blit(back_text, (20, HEIGHT - 60))

        elif game_state == LEVEL_INTRO:
            draw_menu(screen, menu_buttons, ai_controller, pygame.time.get_ticks(), current_bg)
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((10, 10, 30, 180))
            screen.blit(overlay, (0, 0))

            intro_font = scaled_font(60)
            text1 = intro_font.render(f'第{current_level}关 即将开始', True, (255, 235, 120))
            text2 = scaled_font(30).render('目标：得分>=200 过关', True, WHITE)
            text3 = scaled_font(26).render('按 空格/回车 或 点击 开始', True, (200, 200, 255))
            screen.blit(text1, (WIDTH//2 - text1.get_width()//2, HEIGHT//2 - 120))
            screen.blit(text2, (WIDTH//2 - text2.get_width()//2, HEIGHT//2 - 40))
            screen.blit(text3, (WIDTH//2 - text3.get_width()//2, HEIGHT//2 + 30))

            if start_level and pending_level is not None:
                game_mode = MODE_LEVEL
                level_success = False
                game_state = PLAYING
                player, platforms = reset_game(current_skin, mode=MODE_LEVEL, level=pending_level)
                current_platform_idx = 0
                camera_x = 0
                target_camera_x = 0
                camera_y = 0
                target_camera_y = 0
                ai_controller.is_charging = False
                ai_controller.selected_power = None
                ai_controller.selected_angle = None
                ai_controller.selected_target = None
                pending_level = None

        elif game_state == LEVEL_SUCCESS:
            draw_menu(screen, menu_buttons, ai_controller, pygame.time.get_ticks(), current_bg)
            succ_font = scaled_font(42)
            succ_text = succ_font.render(f'关卡 {current_level} 完成！', True, (255, 215, 0))
            if auto_level_progress:
                info = scaled_font(28).render('已自动通过，正在进入下一关...', True, WHITE)
            else:
                info = scaled_font(28).render('恭喜通过，按 R 继续或 ESC 返回菜单', True, WHITE)
            screen.blit(succ_text, (WIDTH//2 - succ_text.get_width()//2, HEIGHT//2 - 80))
            screen.blit(info, (WIDTH//2 - info.get_width()//2, HEIGHT//2))

            # 自动推进关卡
            if auto_level_progress and level_success_timestamp > 0 and pygame.time.get_ticks() - level_success_timestamp >= 1000:
                if current_level < 10:
                    current_level += 1
                    game_mode = MODE_LEVEL
                    level_success = False
                    game_state = PLAYING
                    player, platforms = reset_game(current_skin, mode=MODE_LEVEL, level=current_level)
                    current_platform_idx = 0
                    camera_x = 0
                    target_camera_x = 0
                    camera_y = 0
                    target_camera_y = 0
                    ai_controller.is_charging = False
                    ai_controller.selected_power = None
                    ai_controller.selected_angle = None
                    ai_controller.selected_target = None
                    level_success_timestamp = 0
                else:
                    game_state = LEVEL_SELECT
                    level_success_timestamp = 0

        elif game_state == PLAYING:
            # AI控制 - 只在非跳跃状态时处理
            # AI托管逻辑已移除

            if player is None:
                # 进入 PLAYING 时必须有 player；如无则重置到 MENU
                game_state = MENU
                continue

            # 玩家跳跃时重置AI蓄力状态
            pass

            if mouse_down:
                player.start_charge()
            if mouse_up:
                player.release_jump()

            # 将鼠标坐标转换为世界坐标（考虑相机偏移）
            world_mouse_pos = (mouse_pos[0] + camera_x, mouse_pos[1] + camera_y)
            # AI托管时不传入鼠标位置，避免覆盖AI设置的角度
            if ai_controller.enabled:
                action = ai_controller.update(player, platforms, current_platform_idx)
                if action == "start_charge":
                    player.start_charge()
                elif action == "release":
                    player.release_jump()
                player.update_charge(None)
            else:
                player.update_charge(world_mouse_pos)
            player.update()

            # 相机跟随 - 向右上方
            target_camera_x = player.x - WIDTH // 3
            target_camera_y = player.y - HEIGHT * 2 // 3
            camera_x += (target_camera_x - camera_x) * 0.08
            camera_y += (target_camera_y - camera_y) * 0.08

            # 绘制背景
            draw_background(screen, pygame.time.get_ticks(), current_bg)

            # 记录站立的当前平台 x，用于移动平台附着
            # 记录站立的当前平台位置（x,y），用于移动平台附着
            rider_prev_x = None
            rider_prev_y = None
            rider_pf = None
            if not player.is_jumping and current_platform_idx < len(platforms):
                rider_pf = platforms[current_platform_idx]
                rider_prev_x = rider_pf.x
                rider_prev_y = rider_pf.y

            # 应用相机偏移
            for pf in platforms:
                pf.x -= camera_x
                pf.y -= camera_y
            player.x -= camera_x
            player.y -= camera_y

            # 绘制平台
            current_time = pygame.time.get_ticks()
            for i, pf in enumerate(platforms):
                is_target = (i == current_platform_idx + 1 and not player.is_jumping)
                pf.update(current_time)
                pf.draw(screen, is_target=is_target, time_ms=current_time)

            # 绘制瞄准线和蓄力条
            draw_aim_line(screen, player)
            draw_power_bar(screen, player)
            player.draw(screen)

            # 恢复相机偏移
            for pf in platforms:
                pf.x += camera_x
                pf.y += camera_y
            player.x += camera_x
            player.y += camera_y

            # 同步碰撞箱（游戏结束渲染后也保持一致）
            for pf in platforms:
                try:
                    pf.update_collision_rect()
                except Exception:
                    pass

            # 移动平台乘坐效果：玩家随平台一起移动（支持水平/垂直移动平台）
            if rider_pf is not None and rider_prev_x is not None and rider_prev_y is not None and not player.is_jumping:
                dx = rider_pf.x - rider_prev_x
                dy = rider_pf.y - rider_prev_y
                player.x += dx
                player.y += dy

            # 分数
            font = scaled_font(36)
            score_text = font.render(f'Score: {player.score}', True, WHITE)
            screen.blit(score_text, (20, 20))

            # 蓄力点数显示
            power_text = font.render(f'蓄力点: {player.power_points}', True, (255, 255, 100))
            screen.blit(power_text, (20, 55))

            # 粘液buff显示
            if getattr(player, 'buff_slime', False):
                buff_text = font.render('Buff: 粘液', True, (120, 255, 150))
                screen.blit(buff_text, (20, 90))

            # 技能按钮（仅奥特曼）
            if player.skin == "ultraman":
                skill_button.update(mouse_pos, scale_x, scale_y)  # 添加缩放比例参数
                skill_button.draw(screen, font)
                # 显示冷却时间
                current_time = pygame.time.get_ticks()
                remaining = max(0, (player.skill_cooldown - (current_time - player.last_skill_time)) // 1000)
                if remaining > 0:
                    cooldown_text = font.render(f'技能冷却: {remaining}s', True, (255, 255, 255))
                    screen.blit(cooldown_text, (WIDTH - s(150), HEIGHT - s(140)))
                else:
                    ready_text = font.render('技能就绪', True, (0, 255, 0))
                    screen.blit(ready_text, (WIDTH - s(150), HEIGHT - s(140)))

            # AI托管状态显示
            # AI托管状态显示已移除

            # 操作提示
            hint_text = font.render('ESC返回菜单', True, (200, 200, 200))
            screen.blit(hint_text, (WIDTH - hint_text.get_width() - 20, 20))

            # 成就提示
            if achievement_text is not None and pygame.time.get_ticks() - achievement_time < achievement_duration:
                achievement_font = scaled_font(32)
                achievement_bg = pygame.Surface((WIDTH, achievement_font.get_height() + 28), pygame.SRCALPHA)
                achievement_bg.fill((0, 0, 0, 170))
                achievement_label = achievement_font.render(achievement_text, True, (255, 200, 90))
                achievement_bg_rect = achievement_bg.get_rect(midtop=(WIDTH // 2, 20))
                screen.blit(achievement_bg, achievement_bg_rect)
                screen.blit(achievement_label, (WIDTH // 2 - achievement_label.get_width() // 2, 34))
            elif achievement_text is not None and pygame.time.get_ticks() - achievement_time >= achievement_duration:
                achievement_text = None

            # 目标提示
            if not player.is_jumping and current_platform_idx + 1 < len(platforms):
                target = platforms[current_platform_idx + 1]
                # 绘制箭头指向目标
                arrow_x = target.x - camera_x + target.width // 2
                arrow_y = target.y - camera_y - 25
                # 上下浮动的箭头
                offset = math.sin(pygame.time.get_ticks() * 0.005) * 5
                points = [
                    (arrow_x, arrow_y + offset - 10),
                    (arrow_x - 8, arrow_y + offset),
                    (arrow_x + 8, arrow_y + offset)
                ]
                pygame.draw.polygon(screen, (255, 255, 100), points)
                pygame.draw.polygon(screen, (200, 180, 0), points, 2)

            # 在架空枫树背景时，如开启地狱模式则加上岩浆滴落覆盖效果
            if AFRICAN_HELL_MODE:
                draw_lava_overlay(screen, pygame.time.get_ticks())

            # 碰撞检测 - 优化手感
            score_before = player.score
            if player.is_jumping and player.vy > 0:  # 只在下落时检测
                feet_x, feet_y = player.get_feet_pos()

                # 检查所有没跳过的平台（包括后面的平台）
                landed = False
                for i in range(current_platform_idx + 1, len(platforms)):
                    pf = platforms[i]
                    # 对目标平台使用宽松的检测
                    if pf.contains_point(feet_x, feet_y, padding=15):
                        # 吸附到平台表面
                        player.y = pf.y + s(2)
                        player.is_jumping = False
                        # 着陆特效：在屁股后方/脚下产生溅射与污渍
                        try:
                            try:
                                if abs(getattr(player, 'vx', 0)) > 0.1:
                                    facing = 1 if player.vx > 0 else -1
                                else:
                                    facing = 1 if math.cos(getattr(player, 'aim_angle', -math.pi / 2)) >= 0 else -1
                            except Exception:
                                facing = 1
                            bx = float(player.x - facing * (player.width * 0.32))
                            by = float(player.y + s(2))
                            player._emit_land_splat(bx, by)
                        except Exception:
                            pass
                        player.vx = 0
                        player.vy = 0
                        # 得分：跳过的所有平台都算分
                        player.score += (i - current_platform_idx) * 10
                        current_platform_idx = i
                        if player.score > player.best_score:
                            player.best_score = player.score

                        # 检查非洲之星触发
                        if getattr(pf, 'has_african_star', False):
                            pf.has_african_star = False
                            # 保存到收藏列表
                            african_star_collection.append({
                                'score': player.score,
                                'time': pygame.time.get_ticks()
                            })
                            # 触发新收藏动画
                            collection_show_new = True
                            collection_new_star_time = pygame.time.get_ticks()
                            
                            if not AFRICAN_HELL_MODE:
                                previous_bg = current_bg
                                AFRICAN_HELL_MODE = True
                                current_bg = BG_MAPLE
                                lava_drops = []
                                player.buff_slime = True
                                achievement_text = "获得 粘液 Buff"
                            else:
                                AFRICAN_HELL_MODE = False
                                current_bg = previous_bg if previous_bg is not None else BG_DEFAULT
                                previous_bg = None
                                lava_drops = []
                                player.buff_slime = False
                                achievement_text = "粘液 Buff 失效"
                            achievement_time = pygame.time.get_ticks()

                        # 检查是否是移动平台（含左右/上下），增加蓄力点数
                        if (isinstance(pf, MovingPlatform) or isinstance(pf, VerticalMovingPlatform)) and not getattr(pf, 'collected', False):
                            player.power_points += pf.bonus_power
                            pf.collected = True

                        landed = True
                        break

                # 如果没有落在任何新平台上，检查是否落在之前跳过的平台上（防止掉落）
                if not landed:
                    for i in range(current_platform_idx + 1):
                        pf = platforms[i]
                        if pf.contains_point(feet_x, feet_y, padding=10):
                            # 吸附到平台表面
                            player.y = pf.y + s(2)
                            player.is_jumping = False
                            # 着陆特效（后退/脚下污渍）
                            try:
                                try:
                                    if abs(getattr(player, 'vx', 0)) > 0.1:
                                        facing = 1 if player.vx > 0 else -1
                                    else:
                                        facing = 1 if math.cos(getattr(player, 'aim_angle', -math.pi / 2)) >= 0 else -1
                                except Exception:
                                    facing = 1
                                bx = float(player.x - facing * (player.width * 0.32))
                                by = float(player.y + s(2))
                                player._emit_land_splat(bx, by)
                            except Exception:
                                pass
                            player.vx = 0
                            player.vy = 0
                            # 不增加分数，因为已经跳过了
                            break

            # 检测100分彩蛋触发
            if player.score >= 100 and not easter_egg_triggered and score_before < 100:
                game_state = EASTER_EGG
                easter_egg_triggered = True
                easter_egg_start_time = pygame.time.get_ticks()

            # 检测1000分倍数触发皮肤选择
            current_milestone = (player.score // 1000) * 1000
            if current_milestone > last_skin_select_score and current_milestone > 0:
                game_state = SKIN_SELECT
                milestone_score = current_milestone  # 记录当前里程碑分数
                last_skin_select_score = current_milestone

            # 关卡模式：200分过关并保持固定平台集（不再动态生成/丢弃）。
            if game_mode == MODE_LEVEL:
                if player.score >= 20000:
                    level_success = True
                    game_state = LEVEL_SUCCESS
                    level_success_timestamp = pygame.time.get_ticks()
                    if current_level == unlocked_level and unlocked_level < 10:
                        unlocked_level += 1

                # 掉落检测：关卡失败返回关卡选择
                if player.y - camera_y > HEIGHT + 200:
                    game_state = LEVEL_SELECT

            else:
                # 无尽模式：动态生成和清理平台
                # 根据难度设置平台距离
                if endless_difficulty == 'hard':
                    # 困难模式：距离是简单模式的3倍，且强制使用移动平台，速度增加
                    min_dist, max_dist = 450, 780
                    force_moving = True
                    speed_multiplier = 2.0  # 移动速度增加2倍
                else:
                    # 简单模式：默认距离
                    min_dist, max_dist = 150, 260
                    force_moving = False
                    speed_multiplier = 1.0
                
                while len(platforms) <= current_platform_idx + 4:
                    new_pf = generate_platform(platforms[-1], min_distance=min_dist, max_distance=max_dist, 
                                              force_moving=force_moving, speed_multiplier=speed_multiplier)
                    platforms.append(new_pf)

                platforms = ensure_endless_screen_platform(platforms, current_platform_idx, camera_x, camera_y, 
                                                          min_distance=min_dist, max_distance=max_dist, 
                                                          force_moving=force_moving, speed_multiplier=speed_multiplier)

                if len(platforms) > 14:
                    removed = len(platforms) - 14
                    platforms = platforms[removed:]
                    current_platform_idx -= removed
                    current_platform_idx = max(0, current_platform_idx)

                if player.y - camera_y > HEIGHT + 200:
                    game_state = GAME_OVER

        elif game_state == SKIN_SELECT:
            back_button.update(mouse_pos, scale_x, scale_y)  # 添加缩放比例参数
            sponge_box, xiongda_box, ultraman_box, kun_box, godzilla_box, left_arrow_box, right_arrow_box, max_skin_scroll = draw_skin_select(
                screen, skin_buttons, current_skin, pygame.time.get_ticks(), milestone_score, skin_scroll_x)

        elif game_state == BG_SELECT:
            back_button.update(mouse_pos, scale_x, scale_y)  # 添加缩放比例参数
            default_bg_box, beach_bg_box, bamboo_bg_box, maple_bg_box, ice_bg_box, bg_left_arrow_box, bg_right_arrow_box, max_bg_scroll = draw_bg_select(
                screen, bg_buttons, current_bg, pygame.time.get_ticks(), bg_scroll_x)

        elif game_state == COLLECTION:
            # 绘制收藏室界面，获取返回按钮区域
            collection_back_rect = draw_collection(screen, african_star_collection, pygame.time.get_ticks(), 
                          collection_show_new, collection_new_star_time)

        elif game_state == ENDLESS_DIFFICULTY:
            # 绘制无尽模式难度选择界面
            easy_btn_rect, hard_btn_rect, difficulty_back_rect = draw_endless_difficulty(screen, pygame.time.get_ticks())

        elif game_state == EASTER_EGG:
            # 绘制彩蛋界面
            current_time = pygame.time.get_ticks()
            draw_easter_egg(screen, current_time - easter_egg_start_time)

            # 检测是否退出彩蛋
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                game_state = PLAYING

            # 鼠标点击退出彩蛋
            if mouse_up:
                game_state = PLAYING

        elif game_state == GAME_OVER:
            # 关闭AI托管，回到手动模式
            pass

            if player is None:
                game_state = MENU
                continue

            draw_background(screen, pygame.time.get_ticks(), current_bg)

            for pf in platforms:
                if pf is not None:
                    pf.x -= camera_x
                    pf.y -= camera_y
            player.x -= camera_x
            player.y -= camera_y

            game_over_time = pygame.time.get_ticks()
            for pf in platforms:
                if pf is not None:
                    pf.update(game_over_time)
                    pf.draw(screen, time_ms=game_over_time)
            player.draw(screen)

            for pf in platforms:
                if pf is not None:
                    pf.x += camera_x
                    pf.y += camera_y
            player.x += camera_x
            player.y += camera_y

            restart_button_rect, home_button_rect = draw_game_over(screen, player.score, player.best_score, mouse_pos)

        pygame.display.flip()
        clock.tick(TARGET_FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        import traceback
        traceback.print_exc()
        # 如果是 AttributeError 并且是缺少 is_clicked，尝试动态修复一次并重试
        if isinstance(e, AttributeError) and 'is_clicked' in str(e):
            print('检测到缺少 is_clicked，尝试动态添加并重试')
            def _fallback_is_clicked(self, event):
                try:
                    if getattr(event, 'type', None) != pygame.MOUSEBUTTONDOWN:
                        return False
                    if getattr(event, 'button', 1) != 1:
                        return False
                    pos = getattr(event, 'pos', None)
                    if not pos:
                        return False
                    return self.rect.collidepoint(pos)
                except Exception:
                    return False
            Button.is_clicked = _fallback_is_clicked
            try:
                main()
            except Exception:
                traceback.print_exc()
                sys.exit(1)
        else:
            sys.exit(1)
