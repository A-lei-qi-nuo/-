import json
import os
import math
import pygame
import sys

from .config import *
from .utils import (
    find_chinese_font_path,
    scaled_font,
    s,
    toggle_fullscreen,
    init_music_playlist,
    play_next_music,
    toggle_music,
    shutdown_main,
)
from .ui import Button
from .render import (
    draw_menu,
    draw_skin_select,
    draw_bg_select,
    draw_game_over,
    draw_background,
    draw_aim_line,
    draw_power_bar,
    draw_lava_overlay,
    draw_easter_egg,
)
from .player import SpongeBob
from .platforms import (
    Platform,
    MovingPlatform,
    VerticalMovingPlatform,
    generate_platform,
    generate_level_platforms,
    ensure_endless_screen_platform,
)
from .ai_controller import AIController


def _load_ai_config():
    try:
        config_path = os.path.join(os.path.dirname(__file__), '..', 'ai_config.json')
    except Exception:
        config_path = 'ai_config.json'
    try:
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                cfg = json.load(f)
            return bool(cfg.get('ai_enabled', False)), float(cfg.get('dynamic_sensitivity', 1.0))
    except Exception:
        pass
    return None, None


def _save_ai_config(enabled, sensitivity):
    try:
        config_path = os.path.join(os.path.dirname(__file__), '..', 'ai_config.json')
    except Exception:
        config_path = 'ai_config.json'
    try:
        cfg = {'ai_enabled': bool(enabled), 'dynamic_sensitivity': float(sensitivity)}
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(cfg, f)
    except Exception:
        pass


def reset_game(skin=SKIN_SPONGEBOB, mode=MODE_ENDLESS, level=1):
    global AFRICAN_HELL_MODE, lava_drops, endless_platforms_since_star
    AFRICAN_HELL_MODE = False
    lava_drops = []
    endless_platforms_since_star = 0

    if mode == MODE_LEVEL:
        platforms = generate_level_platforms(level)
    else:
        start_platform = Platform(s(50), HEIGHT - s(150), s(120), s(40))
        platforms = [start_platform]
        current = start_platform
        for _ in range(5):
            new_platform = generate_platform(current)
            platforms.append(new_platform)
            current = new_platform

    if not platforms:
        start_platform = Platform(s(50), HEIGHT - s(150), s(120), s(40))
        platforms = [start_platform]
    else:
        start_platform = platforms[0]

    player = SpongeBob(skin)
    player.x = start_platform.x + start_platform.width / 2
    player.y = start_platform.y + s(2)
    player.is_jumping = False
    player.is_charging = False
    player.vx = 0
    player.vy = 0
    player.score = 0
    player.best_score = globals().get('GLOBAL_BEST_SCORE', 0)
    return player, platforms


def main():
    global MUSIC_VOLUME, AFRICAN_HELL_MODE, lava_drops

    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT), DISPLAY_FLAGS)
    except Exception:
        screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
    pygame.display.set_caption('SpongeBob Jump')
    init_music_playlist()
    clock = pygame.time.Clock()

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

    easter_egg_triggered = False
    easter_egg_start_time = 0

    current_skin = SKIN_SPONGEBOB
    skin_scroll_x = 0
    current_bg = BG_DEFAULT
    bg_scroll_x = 0
    AFRICAN_HELL_MODE = False
    lava_drops = []
    achievement_text = None
    achievement_time = 0
    achievement_duration = 2200
    game_mode = MODE_ENDLESS
    current_level = 1
    level_success = False
    auto_level_progress = True
    level_success_timestamp = 0
    unlocked_level = 1
    last_level_click_time = 0
    last_level_click_idx = None
    pending_level = None
    previous_bg = None
    milestone_score = 0
    last_skin_select_score = 0

    button_width = 200
    button_height = 50
    button_x = BASE_WIDTH // 2 - button_width // 2
    center_x = BASE_WIDTH // 2
    gap = 20
    btn_w = button_width // 2

    start_endless_button = Button(center_x - gap // 2 - btn_w, BASE_HEIGHT // 2 - 40, btn_w, button_height,
                                  '无尽模式', (50, 150, 50), (80, 200, 80))
    start_level_button = Button(center_x + gap // 2, BASE_HEIGHT // 2 - 40, btn_w, button_height,
                                '关卡模式', (50, 120, 180), (80, 170, 220))
    ai_button = Button(button_x, BASE_HEIGHT // 2 + 25, button_width, button_height,
                       'AI托管: 关', (100, 100, 150), (130, 130, 180))
    music_button = Button(BASE_WIDTH - 180, 20, 160, 45,
                          '音乐: 开' if MUSIC_ENABLED else '音乐: 关',
                          (100, 100, 150), (130, 130, 180))
    skin_button = Button(button_x, BASE_HEIGHT // 2 + 90, button_width, button_height,
                         '皮肤选择', (150, 100, 50), (200, 130, 70))
    bg_button = Button(button_x, BASE_HEIGHT // 2 + 155, button_width, button_height,
                       '背景选择', (100, 50, 150), (130, 80, 180))
    shutdown_button = Button(BASE_WIDTH - 200, BASE_HEIGHT - 80, 180, 50, '玩炸了就点击', (200, 50, 50), (255, 100, 100))
    back_button = Button(button_x, BASE_HEIGHT - 100, button_width, button_height,
                         '返回', (100, 100, 100), (150, 150, 150))
    level_buttons = []
    for i in range(1, 11):
        x = BASE_WIDTH // 2 - 250 + ((i - 1) % 5) * 100
        y = BASE_HEIGHT // 2 - 80 + ((i - 1) // 5) * 90
        level_buttons.append(Button(x, y, 90, 60, f'关卡{i}', (100, 130, 200), (140, 170, 230)))
    level_back_button = Button(20, 20, 140, 45, '返回主页', (160, 80, 80), (200, 100, 100))
    skill_button = Button(BASE_WIDTH - 150, BASE_HEIGHT - 100, 120, 40,
                          '奥特曼技能', (100, 100, 255), (130, 130, 255))

    ai_controller = AIController()
    ai_enabled, sensitivity = _load_ai_config()
    if ai_enabled is not None:
        ai_controller.enabled = ai_enabled
    if sensitivity is not None:
        ai_controller.dynamic_sensitivity = sensitivity
    ai_button.text = 'AI托管: 开' if ai_controller.enabled else 'AI托管: 关'

    running = True
    left_arrow_box = None
    right_arrow_box = None
    sponge_box = None
    xiongda_box = None
    ultraman_box = None
    kun_box = None
    godzilla_box = None
    bg_left_arrow_box = None
    bg_right_arrow_box = None
    default_bg_box = None
    beach_bg_box = None
    bamboo_bg_box = None
    maple_bg_box = None
    ice_bg_box = None
    while running:
        mouse_down = False
        mouse_up = False
        start_level = False
        mouse_pos = pygame.mouse.get_pos()
        scale_x = WIDTH / BASE_WIDTH
        scale_y = HEIGHT / BASE_HEIGHT

        for b in [start_endless_button, start_level_button, ai_button, music_button, skin_button, bg_button, shutdown_button]:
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
                if game_state == PLAYING:
                    if getattr(event, 'button', None) == 3:
                        if player and player.is_charging:
                            player.cancel_charge()
                    else:
                        mouse_down = True
                        try:
                            if player and player.skin == SKIN_ULTRAMAN and skill_button.is_clicked(event):
                                player.activate_skill()
                        except Exception:
                            pass
                elif game_state == MENU:
                    if start_endless_button.is_clicked(event):
                        game_state = PLAYING
                        game_mode = MODE_ENDLESS
                        current_level = 1
                        level_success = False
                        player, platforms = reset_game(current_skin, mode=MODE_ENDLESS)
                        current_platform_idx = 0
                        camera_x = camera_y = target_camera_x = target_camera_y = 0
                        ai_controller.is_charging = False
                        ai_controller.selected_power = None
                        ai_controller.selected_angle = None
                        ai_controller.selected_target = None
                        easter_egg_triggered = False
                        milestone_score = 0
                        last_skin_select_score = 0
                        AFRICAN_HELL_MODE = False
                        lava_drops = []
                        previous_bg = None
                        achievement_text = None
                        achievement_time = 0
                    elif start_level_button.is_clicked(event):
                        game_state = LEVEL_SELECT
                        current_level = 1
                        level_success = False
                    elif music_button.is_clicked(event):
                        toggle_music()
                        music_button.text = '音乐: 开' if MUSIC_ENABLED else '音乐: 关'
                    elif getattr(event, 'pos', None) and music_button.rect.collidepoint(event.pos):
                        MUSIC_VOLUME = max(0.0, min(1.0, (event.pos[0] - music_button.rect.x) / float(music_button.rect.w or 1)))
                        try:
                            if pygame.mixer.get_init():
                                pygame.mixer.music.set_volume(MUSIC_VOLUME)
                        except Exception:
                            pass
                    elif ai_button.is_clicked(event):
                        ai_controller.enabled = not ai_controller.enabled
                        ai_button.text = 'AI托管: 开' if ai_controller.enabled else 'AI托管: 关'
                        _save_ai_config(ai_controller.enabled, ai_controller.dynamic_sensitivity)
                    else:
                        try:
                            slider_w = int(WIDTH * 0.45)
                            slider_x = WIDTH // 2 - slider_w // 2
                            slider_y = HEIGHT // 2 + 120
                            slider_h = max(6, s(8))
                            min_s = 0.5
                            max_s = 2.0
                            ai_btn_hover = any('AI' in getattr(b, 'text', '') or '托管' in getattr(b, 'text', '') for b in [ai_button])
                            show_slider = ai_controller.enabled or ai_btn_hover
                            if show_slider and hasattr(event, 'pos') and slider_x <= event.pos[0] <= slider_x + slider_w and slider_y <= event.pos[1] <= slider_y + slider_h:
                                rel = (event.pos[0] - slider_x) / slider_w
                                ai_controller.dynamic_sensitivity = round(min_s + rel * (max_s - min_s), 2)
                                _save_ai_config(ai_controller.enabled, ai_controller.dynamic_sensitivity)
                            else:
                                if skin_button.is_clicked(event):
                                    game_state = SKIN_SELECT
                                elif bg_button.is_clicked(event):
                                    game_state = BG_SELECT
                                elif shutdown_button.is_clicked(event):
                                    shutdown_main()
                        except Exception:
                            pass
                elif game_state == LEVEL_SELECT:
                    try:
                        if level_back_button.is_clicked(event):
                            game_state = MENU
                            continue
                        for idx, btn in enumerate(level_buttons, start=1):
                            if not btn.is_clicked(event):
                                continue
                            if idx > unlocked_level:
                                continue
                            now = pygame.time.get_ticks()
                            if last_level_click_idx == idx and now - last_level_click_time <= 350:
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
                                break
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
                            camera_x = camera_y = target_camera_x = target_camera_y = 0
                            ai_controller.is_charging = False
                            easter_egg_triggered = False
                        elif home_button_rect and home_button_rect.collidepoint(event.pos):
                            game_state = MENU
                            ai_controller.enabled = False
                            ai_button.text = 'AI托管: 关'
                            _save_ai_config(ai_controller.enabled, ai_controller.dynamic_sensitivity)
                            easter_egg_triggered = False
                    except Exception:
                        pass
            elif event.type == pygame.MOUSEMOTION:
                try:
                    if game_state == MENU and pygame.mouse.get_pressed()[0]:
                        slider_w = int(WIDTH * 0.45)
                        slider_x = WIDTH // 2 - slider_w // 2
                        slider_y = HEIGHT // 2 + 120
                        slider_h = max(6, s(8))
                        min_s = 0.5
                        max_s = 2.0
                        ai_btn_hover = any('AI' in getattr(b, 'text', '') or '托管' in getattr(b, 'text', '') for b in [ai_button])
                        show_slider = ai_controller.enabled or ai_btn_hover
                        pos = pygame.mouse.get_pos()
                        if show_slider and slider_x <= pos[0] <= slider_x + slider_w and slider_y <= pos[1] <= slider_y + slider_h:
                            rel = (pos[0] - slider_x) / slider_w
                            ai_controller.dynamic_sensitivity = round(min_s + rel * (max_s - min_s), 2)
                            _save_ai_config(ai_controller.enabled, ai_controller.dynamic_sensitivity)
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
                            camera_x = camera_y = target_camera_x = target_camera_y = 0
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
                            camera_x = camera_y = target_camera_x = target_camera_y = 0
                            ai_controller.is_charging = False
                            ai_controller.selected_power = None
                            ai_controller.selected_angle = None
                            ai_controller.selected_target = None
                        else:
                            game_state = LEVEL_SELECT
                    elif event.key == pygame.K_SPACE and player and getattr(player, 'is_jumping', False) and player.can_double_jump:
                        player.vy = -12
                        player.can_double_jump = False
                    elif event.key == pygame.K_ESCAPE:
                        if game_state == SKIN_SELECT:
                            game_state = MENU
                        elif game_state == LEVEL_INTRO:
                            game_state = LEVEL_SELECT
                            pending_level = None
                        elif game_state in (PLAYING, LEVEL_SELECT, LEVEL_SUCCESS, GAME_OVER):
                            game_state = MENU
                    elif event.key == pygame.K_F11:
                        screen = toggle_fullscreen(screen)

        if game_state == MENU:
            draw_menu(screen, [start_endless_button, start_level_button, ai_button, music_button, skin_button, bg_button, shutdown_button], ai_controller, pygame.time.get_ticks(), current_bg)

        elif game_state == LEVEL_SELECT:
            draw_menu(screen, [start_endless_button, start_level_button, ai_button, music_button, skin_button, bg_button, shutdown_button], ai_controller, pygame.time.get_ticks(), current_bg)
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((20, 20, 20, 160))
            screen.blit(overlay, (0, 0))
            level_font = scaled_font(28)
            info = level_font.render('请选择一个关卡（1-10）：达成>=200分通过', True, WHITE)
            screen.blit(info, (WIDTH // 2 - info.get_width() // 2, BASE_HEIGHT // 2 - 170))
            for idx, btn in enumerate(level_buttons, start=1):
                btn.text_color = WHITE if idx <= unlocked_level else (200, 200, 200)
                btn.draw(screen, scaled_font(20))
                if idx > unlocked_level:
                    lock_text = scaled_font(18).render('锁定', True, (255, 100, 100))
                    screen.blit(lock_text, (btn.rect.centerx - lock_text.get_width() // 2, btn.rect.centery - lock_text.get_height() // 2))
            level_back_button.draw(screen, scaled_font(22))
            back_text = level_font.render('双击关卡进入；达成>=200分解锁下一关（1-10）', True, WHITE)
            screen.blit(back_text, (20, HEIGHT - 60))

        elif game_state == LEVEL_INTRO:
            draw_menu(screen, [start_endless_button, start_level_button, ai_button, music_button, skin_button, bg_button, shutdown_button], ai_controller, pygame.time.get_ticks(), current_bg)
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((10, 10, 30, 180))
            screen.blit(overlay, (0, 0))
            intro_font = scaled_font(60)
            text1 = intro_font.render(f'第{current_level}关 即将开始', True, (255, 235, 120))
            text2 = scaled_font(30).render('目标：得分>=200 过关', True, WHITE)
            text3 = scaled_font(26).render('按 空格/回车 或 点击 开始', True, (200, 200, 255))
            screen.blit(text1, (WIDTH // 2 - text1.get_width() // 2, HEIGHT // 2 - 120))
            screen.blit(text2, (WIDTH // 2 - text2.get_width() // 2, HEIGHT // 2 - 40))
            screen.blit(text3, (WIDTH // 2 - text3.get_width() // 2, HEIGHT // 2 + 30))
            if start_level and pending_level is not None:
                game_mode = MODE_LEVEL
                level_success = False
                game_state = PLAYING
                player, platforms = reset_game(current_skin, mode=MODE_LEVEL, level=pending_level)
                current_platform_idx = 0
                camera_x = camera_y = target_camera_x = target_camera_y = 0
                ai_controller.is_charging = False
                ai_controller.selected_power = None
                ai_controller.selected_angle = None
                ai_controller.selected_target = None
                pending_level = None

        elif game_state == LEVEL_SUCCESS:
            draw_menu(screen, [start_endless_button, start_level_button, ai_button, music_button, skin_button, bg_button, shutdown_button], ai_controller, pygame.time.get_ticks(), current_bg)
            succ_font = scaled_font(42)
            succ_text = succ_font.render(f'关卡 {current_level} 完成！', True, (255, 215, 0))
            info = scaled_font(28).render('已自动通过，正在进入下一关...' if auto_level_progress else '恭喜通过，按 R 继续或 ESC 返回菜单', True, WHITE)
            screen.blit(succ_text, (WIDTH // 2 - succ_text.get_width() // 2, HEIGHT // 2 - 80))
            screen.blit(info, (WIDTH // 2 - info.get_width() // 2, HEIGHT // 2))
            if auto_level_progress and level_success_timestamp > 0 and pygame.time.get_ticks() - level_success_timestamp >= 1000:
                if current_level < 10:
                    current_level += 1
                    game_mode = MODE_LEVEL
                    level_success = False
                    game_state = PLAYING
                    player, platforms = reset_game(current_skin, mode=MODE_LEVEL, level=current_level)
                    current_platform_idx = 0
                    camera_x = camera_y = target_camera_x = target_camera_y = 0
                    ai_controller.is_charging = False
                    ai_controller.selected_power = None
                    ai_controller.selected_angle = None
                    ai_controller.selected_target = None
                    level_success_timestamp = 0
                else:
                    game_state = LEVEL_SELECT
                    level_success_timestamp = 0

        elif game_state == PLAYING:
            if player is None:
                game_state = MENU
                continue
            if mouse_down:
                player.start_charge()
            if mouse_up:
                player.release_jump()
            world_mouse_pos = (mouse_pos[0] + camera_x, mouse_pos[1] + camera_y)
            if ai_controller.enabled:
                action = ai_controller.update(player, platforms, current_platform_idx)
                if action == 'start_charge':
                    player.start_charge()
                elif action == 'release':
                    player.release_jump()
                player.update_charge(None)
            else:
                player.update_charge(world_mouse_pos)
            player.update()
            target_camera_x = player.x - WIDTH // 3
            target_camera_y = player.y - HEIGHT * 2 // 3
            camera_x += (target_camera_x - camera_x) * 0.08
            camera_y += (target_camera_y - camera_y) * 0.08
            draw_background(screen, pygame.time.get_ticks(), current_bg)

            rider_prev_x = None
            rider_prev_y = None
            rider_pf = None
            if not player.is_jumping and 0 <= current_platform_idx < len(platforms):
                rider_pf = platforms[current_platform_idx]
                rider_prev_x = rider_pf.x
                rider_prev_y = rider_pf.y

            for pf in platforms:
                pf.x -= camera_x
                pf.y -= camera_y
            player.x -= camera_x
            player.y -= camera_y

            current_time = pygame.time.get_ticks()
            for i, pf in enumerate(platforms):
                is_target = (i == current_platform_idx + 1 and not player.is_jumping)
                pf.update(current_time)
                pf.draw(screen, is_target=is_target, time_ms=current_time)

            draw_aim_line(screen, player)
            draw_power_bar(screen, player)
            player.draw(screen)

            for pf in platforms:
                pf.x += camera_x
                pf.y += camera_y
            player.x += camera_x
            player.y += camera_y

            for pf in platforms:
                try:
                    pf.update_collision_rect()
                except Exception:
                    pass

            if rider_pf is not None and rider_prev_x is not None and rider_prev_y is not None and not player.is_jumping:
                dx = rider_pf.x - rider_prev_x
                dy = rider_pf.y - rider_prev_y
                player.x += dx
                player.y += dy

            font = scaled_font(36)
            score_text = font.render(f'Score: {player.score}', True, WHITE)
            screen.blit(score_text, (20, 20))
            power_text = font.render(f'蓄力点: {player.power_points}', True, (255, 255, 100))
            screen.blit(power_text, (20, 55))
            if getattr(player, 'buff_slime', False):
                buff_text = font.render('Buff: 粘液', True, (120, 255, 150))
                screen.blit(buff_text, (20, 90))
            if player.skin == SKIN_ULTRAMAN:
                skill_button.update(mouse_pos, scale_x, scale_y)
                skill_button.draw(screen, font)
                current_time = pygame.time.get_ticks()
                remaining = max(0, (player.skill_cooldown - (current_time - player.last_skill_time)) // 1000)
                if remaining > 0:
                    cooldown_text = font.render(f'技能冷却: {remaining}s', True, WHITE)
                    screen.blit(cooldown_text, (WIDTH - s(150), HEIGHT - s(140)))
                else:
                    ready_text = font.render('技能就绪', True, (0, 255, 0))
                    screen.blit(ready_text, (WIDTH - s(150), HEIGHT - s(140)))
            hint_text = font.render('ESC返回菜单', True, (200, 200, 200))
            screen.blit(hint_text, (WIDTH - hint_text.get_width() - 20, 20))
            if player.score >= 100 and not easter_egg_triggered:
                easter_egg_triggered = True
                game_state = EASTER_EGG
                easter_egg_start_time = pygame.time.get_ticks()
            current_milestone = (player.score // 1000) * 1000
            if current_milestone > last_skin_select_score and current_milestone > 0:
                game_state = SKIN_SELECT
                milestone_score = current_milestone
                last_skin_select_score = current_milestone
            if game_mode == MODE_LEVEL:
                if player.score >= 200:
                    level_success = True
                    game_state = LEVEL_SUCCESS
                    level_success_timestamp = pygame.time.get_ticks()
                    if current_level == unlocked_level and unlocked_level < 10:
                        unlocked_level += 1
                if player.y - camera_y > HEIGHT + 200:
                    game_state = LEVEL_SELECT
            else:
                while len(platforms) <= current_platform_idx + 4:
                    platforms.append(generate_platform(platforms[-1]))
                platforms = ensure_endless_screen_platform(platforms, current_platform_idx, camera_x, camera_y)
                if len(platforms) > 14:
                    removed = len(platforms) - 14
                    platforms = platforms[removed:]
                    current_platform_idx = max(0, current_platform_idx - removed)
                if player.y - camera_y > HEIGHT + 200:
                    game_state = GAME_OVER

        elif game_state == SKIN_SELECT:
            back_button.update(mouse_pos, scale_x, scale_y)
            sponge_box, xiongda_box, ultraman_box, kun_box, godzilla_box, left_arrow_box, right_arrow_box, max_skin_scroll = draw_skin_select(
                screen, [back_button], current_skin, pygame.time.get_ticks(), milestone_score, skin_scroll_x)

        elif game_state == BG_SELECT:
            back_button.update(mouse_pos, scale_x, scale_y)
            default_bg_box, beach_bg_box, bamboo_bg_box, maple_bg_box, ice_bg_box, bg_left_arrow_box, bg_right_arrow_box, max_bg_scroll = draw_bg_select(
                screen, [back_button], current_bg, pygame.time.get_ticks(), bg_scroll_x)

        elif game_state == EASTER_EGG:
            current_time = pygame.time.get_ticks()
            draw_easter_egg(screen, current_time - easter_egg_start_time)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE] or mouse_up:
                game_state = PLAYING

        elif game_state == GAME_OVER:
            if player is None:
                game_state = MENU
                continue
            draw_background(screen, pygame.time.get_ticks(), current_bg)
            for pf in platforms:
                pf.x -= camera_x
                pf.y -= camera_y
            player.x -= camera_x
            player.y -= camera_y
            game_over_time = pygame.time.get_ticks()
            for pf in platforms:
                pf.update(game_over_time)
                pf.draw(screen, time_ms=game_over_time)
            player.draw(screen)
            for pf in platforms:
                pf.x += camera_x
                pf.y += camera_y
            player.x += camera_x
            player.y += camera_y
            restart_button_rect, home_button_rect = draw_game_over(screen, player.score, player.best_score, mouse_pos)

        pygame.display.flip()
        clock.tick(TARGET_FPS)

    pygame.quit()
    sys.exit()


if __name__ == '__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(1)
