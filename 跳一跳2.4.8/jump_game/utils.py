import os
import ctypes
import json
import pygame

from . import config


def find_chinese_font_path():
    try:
        if os.path.isdir(config.WINDOWS_FONT_DIR):
            for filename in config.CHINESE_FONT_FILES:
                path = os.path.join(config.WINDOWS_FONT_DIR, filename)
                if os.path.isfile(path):
                    return path
    except Exception:
        pass
    return None


def scaled_font(size):
    font_size = max(8, int(size * config.UI_SCALE))
    try:
        font_path = find_chinese_font_path()
        if font_path:
            try:
                return pygame.font.Font(font_path, font_size)
            except Exception:
                pass
        return pygame.font.Font(None, font_size)
    except Exception:
        try:
            return pygame.font.SysFont(None, font_size)
        except Exception:
            return pygame.font.Font(None, font_size)


def s(n):
    return int(n * config.UI_SCALE)


def toggle_fullscreen(screen):
    config.FULLSCREEN = not config.FULLSCREEN
    if config.FULLSCREEN:
        info = pygame.display.Info()
        config.WIDTH, config.HEIGHT = info.current_w, info.current_h
        flags = pygame.FULLSCREEN | config.DISPLAY_FLAGS if config.GPU_RENDERING else pygame.FULLSCREEN | pygame.SCALED
        try:
            screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT), flags)
        except Exception:
            screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT), pygame.FULLSCREEN)
    else:
        config.WIDTH, config.HEIGHT = int(config.BASE_WIDTH * config.UI_SCALE), int(config.BASE_HEIGHT * config.UI_SCALE)
        try:
            screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT), config.DISPLAY_FLAGS)
        except Exception:
            screen = pygame.display.set_mode((config.WIDTH, config.HEIGHT))
    return screen


def is_caps_lock_on():
    return ctypes.windll.user32.GetKeyState(0x14) & 0x0001 != 0


def shutdown_main():
    if config.pyautogui is None:
        print('pyautogui 模块未安装，无法执行模拟按键操作。')
        return False

    try:
        config.pyautogui.hotkey('winleft', 'x')
        pygame.time.wait(500)
        if not is_caps_lock_on():
            print('Caps Lock当前关闭，正在打开...')
            config.pyautogui.press('capslock')
            pygame.time.wait(200)
        else:
            print('Caps Lock已经打开')
        print('正在模拟按下U键两次...')
        for _ in range(2):
            config.pyautogui.press('u')
            pygame.time.wait(100)
        print('操作完成！')
        return True
    except Exception as e:
        print(f'出现错误: {e}')
        print('提示：请确保以管理员身份运行此程序')
        return False


def init_music_playlist():
    config.MUSIC_PLAYLIST = []
    config.MUSIC_INDEX = 0
    try:
        if os.path.isdir(config.MUSIC_FOLDER):
            for filename in os.listdir(config.MUSIC_FOLDER):
                if filename.lower().endswith('.mp3'):
                    config.MUSIC_PLAYLIST.append(os.path.join(config.MUSIC_FOLDER, filename))
            config.MUSIC_PLAYLIST.sort()
    except Exception:
        config.MUSIC_PLAYLIST = []


def play_music_track(index):
    if not config.MUSIC_PLAYLIST:
        return
    try:
        config.MUSIC_INDEX = index % len(config.MUSIC_PLAYLIST)
        pygame.mixer.music.load(config.MUSIC_PLAYLIST[config.MUSIC_INDEX])
        pygame.mixer.music.set_volume(0.25)
        pygame.mixer.music.play()
        pygame.mixer.music.set_endevent(config.MUSIC_END_EVENT)
    except Exception:
        pass


def play_next_music():
    if not config.MUSIC_PLAYLIST:
        return
    try:
        next_index = (config.MUSIC_INDEX + 1) % len(config.MUSIC_PLAYLIST)
        play_music_track(next_index)
    except Exception:
        pass


def toggle_music():
    if not config.MUSIC_PLAYLIST:
        return
    try:
        if config.MUSIC_ENABLED:
            pygame.mixer.music.stop()
            config.MUSIC_ENABLED = False
        else:
            if not pygame.mixer.get_init():
                try:
                    pygame.mixer.init()
                except Exception:
                    pass
            play_music_track(config.MUSIC_INDEX)
            config.MUSIC_ENABLED = True
    except Exception:
        config.MUSIC_ENABLED = False
