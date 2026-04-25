import math
import random
import pygame

from .config import *
from .utils import s, scaled_font
from .player import SpongeBob


# 背景动画参数
stars = []
for _ in range(200):
    stars.append({
        'x': random.randint(0, 900),
        'y': random.randint(0, 500),
        'size': random.randint(1, 3),
        'twinkle': random.random() * 0.1,
        'phase': random.random() * 6.28,
        'speed': random.uniform(0.1, 0.5)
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

lava_drops = []


def draw_power_bar(surface, player):
    if player.is_charging:
        bar_width = s(100)
        bar_height = s(12)
        x = player.x - bar_width // 2
        y = player.y - player.height - s(30)
        pygame.draw.rect(surface, (200, 200, 200), (x, y, bar_width, bar_height), border_radius=max(1, s(6)))
        fill_width = int(bar_width * (player.jump_power / 100))
        color = (min(255, int(50 + player.jump_power * 2)), max(0, 200 - int(player.jump_power)), 50)
        pygame.draw.rect(surface, color, (x, y, fill_width, bar_height), border_radius=max(1, s(6)))
        pygame.draw.rect(surface, (100, 100, 100), (x, y, bar_width, bar_height), border_radius=max(1, s(6)), width=max(1, s(2)))


def draw_aim_line(surface, player):
    if player.is_charging:
        power = player.jump_power / 100 * 18 + 10
        sim_vx = power * math.cos(player.aim_angle) * UI_SCALE
        sim_vy = power * math.sin(player.aim_angle) * UI_SCALE
        points = []
        sim_x, sim_y = player.x, player.y
        gravity = getattr(player, 'gravity', 0.42 * UI_SCALE) * getattr(player, 'skin_gravity_mod', 1.0)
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


def draw_background(surface, time_ms=0, bg=BG_DEFAULT):
    global waves_offset
    aspect = WIDTH / HEIGHT if HEIGHT else 1.0
    horizon_base = 0.56
    horizon_adj = max(-0.06, min(0.06, (1.5 - aspect) * 0.04))
    horizon_y = int(HEIGHT * (horizon_base + horizon_adj))
    far_y = horizon_y + int(HEIGHT * 0.02)
    mid_y = horizon_y + int(HEIGHT * 0.06)
    near_y = horizon_y + int(HEIGHT * 0.12)
    amp_base = max(6, int(HEIGHT * 0.02))
    if bg == BG_DEFAULT:
        for y in range(0, horizon_y):
            ratio = y / HEIGHT
            r = int(10 + ratio * 30)
            g = int(15 + ratio * 40)
            b = int(40 + ratio * 60)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))
        for star in stars:
            star['x'] = (star['x'] + star['speed'] * 0.1) % WIDTH
            star['y'] += math.sin(time_ms * 0.0005 + star['phase']) * 0.05
            if int(star['y']) > horizon_y - int(HEIGHT * 0.06):
                continue
            twinkle = abs(math.sin(time_ms * 0.001 + star['phase']))
            alpha = int(150 + twinkle * 105)
            color = (alpha, alpha, min(255, alpha + 30))
            pygame.draw.circle(surface, color, (int(star['x']), int(star['y'])), star['size'])
            if star['size'] >= 2:
                pygame.draw.circle(surface, (color[0]//3, color[1]//3, color[2]//3), (int(star['x']), int(star['y'])), star['size'] + 1, 1)
            if star['size'] >= 3:
                ring_alpha = int(50 + twinkle * 50)
                pygame.draw.circle(surface, (ring_alpha, ring_alpha, ring_alpha + 20), (int(star['x']), int(star['y'])), star['size'] + 3, 1)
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
        moon_x = int(WIDTH * 0.78)
        moon_y = int(horizon_y * 0.25)
        moon_radius = int(max(18, WIDTH * 0.03))
        for r in (int(moon_radius*2.2), int(moon_radius*1.4), int(moon_radius*1.0)):
            alpha = max(6, 26 - (int(moon_radius*2.2) - r) // 2)
            pygame.draw.circle(surface, (alpha, alpha, alpha + 10), (moon_x, moon_y), max(1, r))
        pygame.draw.circle(surface, (255, 255, 230), (moon_x, moon_y), moon_radius)
        pygame.draw.circle(surface, (240, 240, 220), (moon_x, moon_y), moon_radius, max(1, int(moon_radius*0.08)))
        pygame.draw.circle(surface, (220, 220, 200), (moon_x - max(1, moon_radius//5), moon_y - max(1, moon_radius//6)), max(1, moon_radius//6))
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
        for i in range(5):
            reflect_x = moon_x + math.sin(time_ms * 0.001 + i) * max(10, int(WIDTH * 0.03))
            reflect_y = mid_y + i * int(HEIGHT * 0.03)
            reflect_width = int(max(20, WIDTH * 0.04) - i * 3)
            reflect_surf = pygame.Surface((reflect_width * 2, max(6, int(HEIGHT * 0.02))), pygame.SRCALPHA)
            pygame.draw.ellipse(reflect_surf, (100, 120, 150, max(10, 60 - i * 8)), (0, 0, reflect_surf.get_width(), reflect_surf.get_height()))
            surface.blit(reflect_surf, (reflect_x - reflect_width // 2, reflect_y), special_flags=pygame.BLEND_RGBA_ADD)
        try:
            nebula_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            t = time_ms * 0.00018
            colors = [ (120, 80, 180, 28), (80, 160, 220, 18) ]
            for i, col in enumerate(colors):
                nx = int(WIDTH * (0.3 + 0.18 * math.cos(t + i)))
                ny = int(HEIGHT * (0.22 + 0.12 * math.sin(t * 1.3 + i)))
                radius = int(max(WIDTH, HEIGHT) * (0.5 - i * 0.12))
                pygame.draw.circle(nebula_surf, col, (nx, ny), radius)
            moon_glow = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            mg_r = int(max(WIDTH, HEIGHT) * 0.12)
            pygame.draw.circle(moon_glow, (255, 240, 190, 30), (moon_x, moon_y), mg_r)
            nebula_surf.blit(moon_glow, (0,0), special_flags=pygame.BLEND_RGBA_ADD)
            surface.blit(nebula_surf, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
        except Exception:
            pass
        beach_top = min(HEIGHT - int(HEIGHT * 0.16), near_y + int(HEIGHT * 0.06))
        beach_points = [(0, HEIGHT)]
        for x in range(0, WIDTH + 50, int(max(12, WIDTH / 140))):
            y = beach_top + math.sin(x * 0.005) * int(HEIGHT * 0.02) + math.sin(x * 0.01) * int(HEIGHT * 0.005)
            beach_points.append((x, int(y)))
        beach_points.append((WIDTH, HEIGHT))
        pygame.draw.polygon(surface, (60, 55, 45), beach_points)
        for i in range(3):
            line_y = beach_top + int(HEIGHT * 0.02) + i * int(HEIGHT * 0.015)
            pts = []
            for x in range(0, WIDTH + 20, int(max(10, WIDTH / 150))):
                py = line_y + math.sin((x + time_ms * 0.002 + i * 10) * 0.01) * (6 + i * 2)
                pts.append((x, py))
            pygame.draw.lines(surface, (90, 90, 80), False, pts, max(1, s(2 - i)))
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
    if bg == BG_BEACH:
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(135 + ratio * 120)
            g = int(206 + ratio * 49)
            b = int(235 - ratio * 135)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))
        sun_x = int(WIDTH * 0.15)
        sun_y = int(horizon_y * 0.25)
        sun_r = int(max(28, WIDTH * 0.04))
        pygame.draw.circle(surface, (255, 255, 160), (sun_x, sun_y), sun_r)
        ray_len = int(max(sun_r * 1.6, WIDTH * 0.07))
        for i in range(10):
            angle = i * math.pi * 2 / 10
            ray_x = sun_x + math.cos(angle) * ray_len
            ray_y = sun_y + math.sin(angle) * ray_len
            pygame.draw.line(surface, (255, 240, 160), (sun_x, sun_y), (ray_x, ray_y), max(2, s(2)))
        cloud_w = int(WIDTH * 0.18)
        cloud_h = int(sun_r * 0.6)
        cloud_x = sun_x + int(sun_r * 1.6)
        cloud_y = sun_y - int(sun_r * 0.2)
        pygame.draw.ellipse(surface, (255, 255, 255, 80), (cloud_x, cloud_y, cloud_w, cloud_h))
        pygame.draw.ellipse(surface, (250, 250, 250, 60), (cloud_x - 40, cloud_y + 6, cloud_w - 30, cloud_h))
        for i in range(3):
            bird_x = int(WIDTH * (0.42 + i * 0.12) + math.sin(time_ms * 0.002 + i) * 8)
            bird_y = int(sun_y - int(HEIGHT * 0.08) + i * int(HEIGHT * 0.04))
            wing_span = int(HEIGHT * 0.015)
            pygame.draw.lines(surface, (255, 255, 255), False, [(bird_x - wing_span, bird_y), (bird_x, bird_y - wing_span // 2), (bird_x + wing_span, bird_y)], 2)
        waves_offset = (waves_offset + 1) % 200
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
        beach_top = min(HEIGHT - int(HEIGHT * 0.12), near_y + int(HEIGHT * 0.06))
        beach_points = [(0, HEIGHT)]
        step_x = int(max(12, WIDTH / 140))
        for x in range(0, WIDTH + 50, step_x):
            y = beach_top + math.sin(x * 0.01) * int(HEIGHT * 0.02)
            beach_points.append((x, int(y)))
        beach_points.append((WIDTH, HEIGHT))
        pygame.draw.polygon(surface, (238, 203, 173), beach_points)
        for i in range(6):
            bx = int(WIDTH * (0.12 + i * 0.13) + math.sin(time_ms * 0.001 + i) * 8)
            by = int(beach_top + int(HEIGHT * 0.03) + (i % 3) * 6)
            pygame.draw.ellipse(surface, (210, 160, 120), (bx, by, s(8), s(5)))
        tree_x = int(WIDTH * 0.78)
        trunk_w = max(6, s(10))
        trunk_h = int(HEIGHT * 0.12)
        trunk_base_y = int(beach_top)
        trunk_top = trunk_base_y - trunk_h
        pygame.draw.rect(surface, (139, 69, 19), (tree_x - trunk_w // 2, trunk_top, trunk_w, trunk_h))
        leaf_center_y = trunk_top - int(HEIGHT * 0.06)
        leaf_radius = max(10, int(HEIGHT * 0.08))
        pygame.draw.circle(surface, (34, 139, 34), (tree_x, leaf_center_y), leaf_radius)
        pygame.draw.circle(surface, (34, 139, 34), (tree_x - max(8, s(20)), leaf_center_y + int(HEIGHT * 0.02)), max(8, int(HEIGHT * 0.06)))
        pygame.draw.circle(surface, (34, 139, 34), (tree_x + max(8, s(20)), leaf_center_y + int(HEIGHT * 0.02)), max(8, int(HEIGHT * 0.06)))
        pygame.draw.circle(surface, (101, 67, 33), (tree_x - max(4, s(10)), leaf_center_y - int(HEIGHT * 0.02)), max(3, s(8)))
        pygame.draw.circle(surface, (101, 67, 33), (tree_x + max(6, s(15)), leaf_center_y - int(HEIGHT * 0.02)), max(3, s(8)))
        crab_x = int(WIDTH * 0.33)
        crab_y = beach_top + int(HEIGHT * 0.06)
        pygame.draw.ellipse(surface, (255, 0, 0), (crab_x - 15, crab_y - 10, 30, 20))
        pygame.draw.circle(surface, (0, 0, 0), (crab_x - 8, crab_y - 5), 2)
        pygame.draw.circle(surface, (0, 0, 0), (crab_x + 8, crab_y - 5), 2)
        pygame.draw.ellipse(surface, (255, 0, 0), (crab_x - 25, crab_y - 8, 12, 8))
        pygame.draw.ellipse(surface, (255, 0, 0), (crab_x + 13, crab_y - 8, 12, 8))
        for i in range(4):
            pygame.draw.line(surface, (255, 0, 0), (crab_x - 10 + i*5, crab_y + 5), (crab_x - 15 + i*5, crab_y + 15), 2)
        board_x = crab_x + int(WIDTH * 0.08)
        board_y = crab_y + int(HEIGHT * 0.015)
        pygame.draw.ellipse(surface, (255, 170, 50), (board_x - int(WIDTH * 0.06), board_y, int(WIDTH * 0.12), int(HEIGHT * 0.015)))
        pygame.draw.line(surface, (180, 90, 35), (board_x - int(WIDTH * 0.04), board_y + int(HEIGHT * 0.008)), (board_x - int(WIDTH * 0.02), board_y - int(HEIGHT * 0.01)), 3)
        star_x = int(WIDTH * 0.56)
        star_y = int(beach_top + HEIGHT * 0.06)
        pygame.draw.circle(surface, (255, 215, 0), (star_x, star_y), int(max(12, WIDTH * 0.018)))
        for i in range(5):
            angle = i * math.pi * 2 / 5
            end_x = star_x + math.cos(angle) * int(WIDTH * 0.03)
            end_y = star_y + math.sin(angle) * int(WIDTH * 0.03)
            pygame.draw.line(surface, (255, 215, 0), (star_x, star_y), (end_x, end_y), 4)
    if bg == BG_BAMBOO:
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(48 + ratio * 40)
            g = int(130 + ratio * 70)
            b = int(95 + ratio * 80)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))
        moon_x = int(WIDTH * 0.8)
        moon_y = int(HEIGHT * 0.18)
        moon_radius = int(max(18, WIDTH * 0.03))
        moon_glow = pygame.Surface((moon_radius * 6, moon_radius * 6), pygame.SRCALPHA)
        pygame.draw.circle(moon_glow, (200, 245, 235, 40), (moon_radius * 3, moon_radius * 3), moon_radius * 3)
        surface.blit(moon_glow, (moon_x - moon_radius * 3, moon_y - moon_radius * 3), special_flags=pygame.BLEND_RGBA_ADD)
        pygame.draw.circle(surface, (220, 250, 240), (moon_x, moon_y), moon_radius)
        stalk_y = int(HEIGHT * 0.52)
        for i, px in enumerate((0.08, 0.22, 0.34, 0.5, 0.64, 0.78, 0.92)):
            tx = int(WIDTH * px)
            trunk_w = max(4, s(10))
            trunk_h = int(HEIGHT * (0.4 + (i % 3) * 0.04))
            pygame.draw.rect(surface, (26, 68, 50), (tx - trunk_w // 2, stalk_y - trunk_h, trunk_w, trunk_h))
            for j in range(3):
                leaf_y = stalk_y - trunk_h + int(j * trunk_h * 0.28)
                sway = math.sin(time_ms * 0.002 + tx * 0.03 + j) * int(WIDTH * 0.01)
                pygame.draw.polygon(surface, (80, 175, 110), [(tx, leaf_y), (tx + trunk_w // 2 + sway, leaf_y - int(HEIGHT * 0.02)), (tx + trunk_w // 2 + sway + int(WIDTH * 0.02), leaf_y - int(HEIGHT * 0.025)), (tx + trunk_w // 2, leaf_y - int(HEIGHT * 0.01))])
        ground_y = int(HEIGHT * 0.75)
        pygame.draw.rect(surface, (34, 90, 70), (0, ground_y, WIDTH, HEIGHT - ground_y))
        for i in range(10):
            sx = int(WIDTH * (0.08 + i * 0.09) + math.sin(time_ms * 0.001 + i) * 8)
            shoot_height = int(HEIGHT * (0.14 + (i % 3) * 0.03))
            base_y = ground_y + int(HEIGHT * 0.02) - (i % 2) * int(HEIGHT * 0.01)
            shoot_w = max(4, s(8))
            shoot_color = (110, 210, 170) if i % 2 == 0 else (95, 190, 155)
            pygame.draw.polygon(surface, shoot_color, [(sx, base_y), (sx + shoot_w, base_y), (sx + shoot_w // 2, base_y - shoot_height)])
            pygame.draw.line(surface, (65, 120, 80), (sx + shoot_w // 2, base_y - shoot_height // 3), (sx + shoot_w // 2, base_y - shoot_height), 2)
        hut_x = int(WIDTH * 0.16)
        hut_y = ground_y - int(HEIGHT * 0.13)
        hut_w = int(WIDTH * 0.16)
        hut_h = int(HEIGHT * 0.10)
        pygame.draw.rect(surface, (40, 70, 55), (hut_x, hut_y, hut_w, hut_h))
        pygame.draw.polygon(surface, (65, 90, 80), [(hut_x - int(HEIGHT * 0.01), hut_y), (hut_x + hut_w // 2, hut_y - int(HEIGHT * 0.05)), (hut_x + hut_w + int(HEIGHT * 0.01), hut_y)])
        for i in range(3):
            lantern_x = hut_x + int(hut_w * 0.2) + i * int(hut_w * 0.25)
            lantern_y = hut_y + hut_h - int(HEIGHT * 0.02)
            pygame.draw.line(surface, (230, 170, 100), (lantern_x, lantern_y - int(HEIGHT * 0.02)), (lantern_x, lantern_y), 2)
            pygame.draw.ellipse(surface, (255, 195, 120), (lantern_x - int(HEIGHT * 0.01), lantern_y, int(HEIGHT * 0.02), int(HEIGHT * 0.03)))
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
            pygame.draw.polygon(surface, (100, 195, 130), [(lp[0], lp[1]), (lp[0] + 6, lp[1] + 2), (lp[0] + 4 + int(sway), lp[1] + 10), (lp[0] - 2 + int(sway), lp[1] + 8)])
            pygame.draw.line(surface, (60, 110, 70), (lp[0] + 2, lp[1] + 4), (lp[0] + 4 + int(sway*0.6), lp[1] + 8), 1)
        for i in range(10):
            firefly_x = (i * 100 + time_ms * 0.02) % WIDTH
            base_firefly_y = int(HEIGHT * 0.72)
            firefly_y = base_firefly_y + math.sin(time_ms * 0.001 + i) * int(HEIGHT * 0.07) + math.sin(time_ms * 0.003 + i * 2) * int(HEIGHT * 0.03)
            glow = abs(math.sin(time_ms * 0.002 + i))
            size = int(2 + glow * 2)
            color_val = min(255, max(0, int(150 + glow * 105)))
            pygame.draw.circle(surface, (color_val//2, color_val//2, 25), (int(firefly_x), int(firefly_y)), size + 2, 1)
    if bg == BG_MAPLE:
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(40 + ratio * 75)
            g = int(20 + ratio * 40)
            b = int(28 + ratio * 55)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))
        fog_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        for i in range(4):
            alpha = int(20 + i * 10)
            fog_y = int(HEIGHT * (0.2 + i * 0.12))
            pygame.draw.ellipse(fog_surf, (90, 50, 45, alpha), (-int(WIDTH * 0.2), fog_y, int(WIDTH * 1.4), int(HEIGHT * 0.18)))
        surface.blit(fog_surf, (0, 0))
        hill_base = int(HEIGHT * 0.62)
        hill_colors = [(70, 35, 35), (85, 45, 45), (110, 60, 50)]
        hill_shapes = [
            [(0, hill_base), (WIDTH * 0.18, hill_base - 90), (WIDTH * 0.34, hill_base), (WIDTH * 0.46, hill_base - 70), (WIDTH * 0.62, hill_base)],
            [(WIDTH * 0.1, hill_base + 10), (WIDTH * 0.28, hill_base - 80), (WIDTH * 0.45, hill_base + 10), (WIDTH * 0.62, hill_base - 50), (WIDTH * 0.8, hill_base + 20), (WIDTH, hill_base + 10)],
            [(0, hill_base + 30), (WIDTH * 0.22, hill_base - 20), (WIDTH * 0.4, hill_base + 30), (WIDTH * 0.55, hill_base - 40), (WIDTH * 0.78, hill_base + 30), (WIDTH, hill_base + 20)]
        ]
        for color, shape in zip(hill_colors, hill_shapes):
            pygame.draw.polygon(surface, color, [(int(px), int(py)) for px, py in shape])
        house_silhouettes = [int(WIDTH * px) for px in (0.14, 0.38, 0.74)]
        for hx in house_silhouettes:
            hw = int(WIDTH * 0.05)
            hh = int(HEIGHT * 0.09)
            pygame.draw.rect(surface, (40, 24, 24), (hx, hill_base - hh - int(HEIGHT * 0.02), hw, hh))
            pygame.draw.rect(surface, (50, 30, 28), (hx + int(hw * 0.2), hill_base - hh - int(HEIGHT * 0.04), int(hw * 0.6), int(HEIGHT * 0.04)))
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
        lamp_x = int(WIDTH * 0.72)
        lamp_y = bench_y = int(ground_y + HEIGHT * 0.03)
        lamp_h = int(HEIGHT * 0.25)
        pygame.draw.line(surface, (55, 40, 35), (lamp_x, lamp_y), (lamp_x, lamp_y - lamp_h), 4)
        pygame.draw.circle(surface, (150, 120, 90), (lamp_x, lamp_y - lamp_h), int(HEIGHT * 0.02))
        glow = pygame.Surface((int(HEIGHT * 0.12), int(HEIGHT * 0.12)), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 210, 170, 80), (glow.get_width()//2, glow.get_height()//2), glow.get_width()//2)
        surface.blit(glow, (lamp_x - glow.get_width()//2, lamp_y - lamp_h - glow.get_height()//2), special_flags=pygame.BLEND_RGBA_ADD)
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
        head_cx = bench_x + int(bench_w * 0.35)
        head_cy = bench_y - int(HEIGHT * 0.05)
        pygame.draw.circle(surface, (28, 22, 20), (head_cx, head_cy), int(HEIGHT * 0.032))
        pygame.draw.polygon(surface, (28, 22, 20), [(head_cx, head_cy), (head_cx - int(HEIGHT * 0.036), head_cy + int(HEIGHT * 0.08)), (head_cx + int(HEIGHT * 0.036), head_cy + int(HEIGHT * 0.08))])
        pygame.draw.line(surface, (28, 22, 20), (head_cx, head_cy + int(HEIGHT * 0.03)), (head_cx, head_cy + int(HEIGHT * 0.12)), 6)
        pygame.draw.polygon(surface, (40, 30, 30), [(head_cx + int(HEIGHT * 0.02), head_cy - int(HEIGHT * 0.01)), (head_cx + int(HEIGHT * 0.14), head_cy + int(HEIGHT * 0.08)), (head_cx + int(HEIGHT * 0.12), head_cy + int(HEIGHT * 0.10)), (head_cx + int(HEIGHT * 0.02), head_cy + int(HEIGHT * 0.02))])
        pygame.draw.line(surface, (28, 22, 20), (head_cx - int(HEIGHT * 0.03), head_cy + int(HEIGHT * 0.04)), (head_cx - int(HEIGHT * 0.05), head_cy + int(HEIGHT * 0.09)), 4)
        pygame.draw.line(surface, (28, 22, 20), (head_cx + int(HEIGHT * 0.03), head_cy + int(HEIGHT * 0.04)), (head_cx + int(HEIGHT * 0.05), head_cy + int(HEIGHT * 0.09)), 4)
        runner_x = int(WIDTH * 0.3 + math.sin(time_ms * 0.008) * 8)
        runner_y = path_y - int(HEIGHT * 0.02)
        pygame.draw.circle(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.08)), int(HEIGHT * 0.012))
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.065)), (runner_x, runner_y - int(HEIGHT * 0.02)), 3)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.055)), (runner_x + int(WIDTH * 0.025), runner_y - int(HEIGHT * 0.04)), 2)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.055)), (runner_x - int(WIDTH * 0.018), runner_y - int(HEIGHT * 0.03)), 2)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.03)), (runner_x + int(WIDTH * 0.02), runner_y + int(HEIGHT * 0.015)), 3)
        pygame.draw.line(surface, (22, 18, 18), (runner_x, runner_y - int(HEIGHT * 0.03)), (runner_x - int(WIDTH * 0.018), runner_y + int(HEIGHT * 0.01)), 3)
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
        for i in range(22):
            lx = int((i * 52 + time_ms * 0.018 + (i % 4) * 10) % WIDTH)
            ly = int(ground_y - int(HEIGHT * 0.12) + math.sin(time_ms * 0.012 + i) * int(HEIGHT * 0.03) + i * int(HEIGHT * 0.01))
            leaf_color = leaf_colors[i % len(leaf_colors)]
            pygame.draw.line(surface, (80, 30, 20), (lx, ly - 8), (lx - 4, ly - 4), 1)
            pygame.draw.polygon(surface, leaf_color, [(lx, ly), (lx + 6, ly + 2), (lx + 3, ly + 10), (lx - 3, ly + 12), (lx - 8, ly + 6)])
        for i in range(12):
            fx = int(WIDTH * 0.05 + i * WIDTH * 0.08 + math.cos(time_ms * 0.005 + i) * 8)
            fy = int(ground_y - int(HEIGHT * 0.02) + (i % 3) * int(HEIGHT * 0.01))
            color = leaf_colors[(i + 2) % len(leaf_colors)]
            pygame.draw.polygon(surface, color, [(fx, fy), (fx + 10, fy + 3), (fx + 7, fy + 12), (fx - 4, fy + 10), (fx - 8, fy + 5)])
        grad_h = int(HEIGHT * 0.18)
        front_surf = pygame.Surface((WIDTH, grad_h), pygame.SRCALPHA)
        for i in range(grad_h):
            alpha = int(120 * (i / grad_h))
            pygame.draw.line(front_surf, (20, 12, 10, alpha), (0, i), (WIDTH, i))
        surface.blit(front_surf, (0, ground_y - grad_h))
    if bg == BG_ICE:
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(8 + ratio * 28)
            g = int(18 + ratio * 36)
            b = int(50 + ratio * 90)
            pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))
        moon_x = int(WIDTH * 0.18)
        moon_y = int(HEIGHT * 0.18)
        moon_radius = int(max(14, WIDTH * 0.03))
        pygame.draw.circle(surface, (220, 220, 255), (moon_x, moon_y), moon_radius)
        for i in range(1, 5):
            alpha = max(8, 56 - i * 10)
            glow_surf = pygame.Surface((moon_radius*4, moon_radius*4), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (220, 220, 255, alpha), (moon_radius*2, moon_radius*2), moon_radius + i*int(moon_radius*0.6))
            surface.blit(glow_surf, (moon_x - moon_radius*2, moon_y - moon_radius*2), special_flags=pygame.BLEND_RGBA_ADD)
        snow_top = min(HEIGHT - int(HEIGHT * 0.10), near_y + int(HEIGHT * 0.06))
        snow_poly = [(0, HEIGHT), (0, snow_top), (WIDTH//4, snow_top - int(HEIGHT * 0.02)), (WIDTH//2, snow_top - int(HEIGHT * 0.015)), (WIDTH*3//4, snow_top - int(HEIGHT * 0.03)), (WIDTH, snow_top), (WIDTH, HEIGHT)]
        pygame.draw.polygon(surface, (235, 245, 255), snow_poly)
        for i in range(30):
            alpha = int(120 * (1 - i/30))
            line_surf = pygame.Surface((WIDTH, 1), pygame.SRCALPHA)
            line_surf.fill((220, 230, 255, max(8, alpha)))
            surface.blit(line_surf, (0, snow_top + i))
        humans = [0.18, 0.32, 0.53, 0.68, 0.82]
        for i, px in enumerate(humans):
            base_x = int(WIDTH * px + math.sin(time_ms * 0.002 + i) * 8)
            body_y = snow_top + int(HEIGHT * 0.04)
            leg_offset = int(math.sin(time_ms * 0.004 + i * 1.4) * 4)
            if i % 2 == 0:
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
                pygame.draw.circle(surface, (80, 100, 110), (base_x, body_y - int(HEIGHT * 0.03)), 2)
            else:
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
                pygame.draw.line(surface, (20, 20, 20), (base_x - int(WIDTH * 0.01), head_y - int(HEIGHT * 0.01)), (base_x - int(WIDTH * 0.035), head_y - int(HEIGHT * 0.02)), 2)
                pygame.draw.line(surface, (20, 20, 20), (base_x + int(WIDTH * 0.01), head_y - int(HEIGHT * 0.01)), (base_x + int(WIDTH * 0.03), head_y - int(HEIGHT * 0.025)), 2)
        for i in range(5):
            fx = int(WIDTH * (0.12 + i * 0.16))
            fy = snow_top + int(HEIGHT * 0.03) + int(math.sin(time_ms * 0.004 + i) * 4)
            pygame.draw.circle(surface, (200, 230, 245), (fx, fy), 3)
            pygame.draw.circle(surface, (170, 210, 235), (fx + 6, fy + 4), 2)
        if not hasattr(draw_background, "ice_snow_particles"):
            draw_background.ice_snow_particles = [
                {"x": random.uniform(0, WIDTH), "y": random.uniform(0, HEIGHT), "r": random.randint(1, 3), "speed": random.uniform(0.5, 1.5), "drift": random.uniform(-0.3, 0.3)}
                for _ in range(67)
            ]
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
        try:
            ice_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            t = time_ms * 0.00025
            for i, col in enumerate([(180, 210, 255, 18), (160, 230, 255, 12)]):
                cx = int(WIDTH * (0.25 + 0.12 * math.cos(t * (1 + i))))
                cy = int(HEIGHT * (0.2 + 0.1 * math.sin(t * (1.2 + i))))
                radius = int(max(WIDTH, HEIGHT) * (0.4 - i * 0.1))
                pygame.draw.circle(ice_surf, col, (cx, cy), radius)
            surface.blit(ice_surf, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
        except Exception:
            pass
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
                highlight = [(x, y - 1) for (x, y) in pts]
                pygame.draw.lines(surface, (240, 250, 255), False, highlight, max(1, s(1)))
        except Exception:
            pass


def draw_lava_overlay(surface, time_ms=0):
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
    draw_background(surface, time_ms, current_bg)
    for i in range(22):
        px = int(WIDTH * 0.5 + math.sin(time_ms * 0.003 + i * 0.7) * WIDTH * 0.35)
        py = int(HEIGHT * 0.28 + math.cos(time_ms * 0.0025 + i * 0.9) * HEIGHT * 0.08)
        r = 2 + (math.sin(time_ms * 0.008 + i) + 1) * 1.2
        glow_s = pygame.Surface((int(r*3), int(r*3)), pygame.SRCALPHA)
        pygame.draw.circle(glow_s, (255, 255, 255, 55), (int(r*1.5), int(r*1.5)), int(r))
        surface.blit(glow_s, (px - r*1.5, py - r*1.5))
    rect_w, rect_h = 560, 120
    title_box = pygame.Rect(WIDTH // 2 - rect_w // 2, HEIGHT // 4 - 90, rect_w, rect_h)
    title_surf = pygame.Surface((rect_w, rect_h), pygame.SRCALPHA)
    for y in range(rect_h):
        ratio = y / rect_h
        grad = (int(12 + ratio * 170), int(65 + ratio * 90), int(160 + ratio * 80), 200)
        pygame.draw.line(title_surf, grad, (0, y), (rect_w, y))
    pygame.draw.rect(title_surf, (255, 255, 255, 45), title_surf.get_rect(), border_radius=20)
    surface.blit(title_surf, title_box.topleft)
    pygame.draw.rect(surface, (255, 220, 130), title_box, border_radius=20, width=4)
    pygame.draw.rect(surface, (40, 45, 90), title_box, border_radius=20, width=2)
    font_big = scaled_font(42)
    font_small = scaled_font(18)
    title = font_big.render("SPONGE JUMP", True, (255, 255, 195))
    title_rect = title.get_rect(center=(WIDTH // 2, HEIGHT // 4 - 25))
    shadow = font_big.render("SPONGE JUMP", True, (20, 20, 40))
    surface.blit(shadow, (title_rect.x + 4, title_rect.y + 4))
    surface.blit(title, title_rect)
    subtitle = font_small.render("Summer King Challenge, Master the Rhythm!", True, (220, 240, 255))
    subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, HEIGHT // 4 + 25))
    surface.blit(subtitle, subtitle_rect)
    status_text = "AI托管: 开" if getattr(ai_controller, 'enabled', False) else "AI托管: 关"
    status_surf = font_small.render(status_text, True, (240, 240, 200))
    status_rect = status_surf.get_rect(center=(WIDTH // 2, subtitle_rect.bottom + s(18)))
    surface.blit(status_surf, status_rect)
    mode_text = f"渲染模式: {GPU_MODE_LABEL}"
    mode_surf = font_small.render(mode_text, True, (220, 220, 180))
    mode_rect = mode_surf.get_rect(center=(WIDTH // 2, status_rect.bottom + s(18)))
    surface.blit(mode_surf, mode_rect)
    for button in buttons:
        button.draw(surface, font_small)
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
            pygame.draw.rect(surface, (70, 70, 90), (slider_x, slider_y, slider_w, slider_h), border_radius=slider_h // 2)
            fill_w = int(slider_w * max(0.0, min(1.0, MUSIC_VOLUME)))
            pygame.draw.rect(surface, (120, 200, 255), (slider_x, slider_y, fill_w, slider_h), border_radius=slider_h // 2)
            knob_x = slider_x + fill_w
            knob_r = max(s(7), 8)
            pygame.draw.circle(surface, (240, 240, 240), (knob_x, slider_y + slider_h // 2), knob_r)
            pygame.draw.circle(surface, (90, 90, 110), (knob_x, slider_y + slider_h // 2), knob_r, 2)
            tiny_font = scaled_font(6)
            vol_label = tiny_font.render(f'背景音量: {int(MUSIC_VOLUME * 100)}%', True, (240, 240, 220))
            surface.blit(vol_label, (slider_x, slider_y - s(24)))
    except Exception:
        pass
    try:
        slider_w = int(WIDTH * 0.45)
        slider_h = max(6, s(8))
        slider_x = WIDTH // 2 - slider_w // 2
        slider_y = HEIGHT // 2 + 120
        min_s = 0.5
        max_s = 2.0
        cur = getattr(ai_controller, 'dynamic_sensitivity', 1.0)
        cur = max(min_s, min(max_s, cur))
        ai_btn = None
        for b in buttons:
            t = getattr(b, 'text', '')
            if 'AI' in t or '托管' in t:
                ai_btn = b
                break
        show_slider = ai_controller.enabled or (ai_btn is not None and getattr(ai_btn, 'hovered', False))
        if show_slider:
            pygame.draw.rect(surface, (80, 80, 110), (slider_x, slider_y, slider_w, slider_h), border_radius=4)
            fill_w = int((cur - min_s) / (max_s - min_s) * slider_w)
            pygame.draw.rect(surface, (120, 200, 255), (slider_x, slider_y, fill_w, slider_h), border_radius=4)
            knob_x = slider_x + fill_w
            knob_r = s(10)
            pygame.draw.circle(surface, (230, 230, 230), (knob_x, slider_y + slider_h // 2), knob_r)
            pygame.draw.circle(surface, (100, 100, 120), (knob_x, slider_y + slider_h // 2), knob_r, 2)
            label = font_small.render(f'AI 灵敏度: {cur:.2f}', True, (240, 240, 240))
            surface.blit(label, (slider_x, slider_y - s(28)))
    except Exception:
        pass
    tip_font = scaled_font(22)
    tip = tip_font.render("Press ESC to Exit | Hover for Effects", True, (220, 220, 220))
    surface.blit(tip, (WIDTH - tip.get_width() - 20, HEIGHT - 40))
    demo = SpongeBob()
    demo.x = WIDTH // 2
    demo.y = HEIGHT * 3 // 4 + s(80)
    demo.draw(surface)


def draw_skin_select(surface, buttons, current_skin, time_ms=0, milestone_score=0, scroll_x=0):
    draw_background(surface, time_ms)
    font_big = scaled_font(72)
    font_medium = scaled_font(48)
    font_small = scaled_font(24)
    if milestone_score > 0:
        congrats_text = font_medium.render(f"Congratulations! Reached {milestone_score} points!", True, (255, 215, 0))
        congrats_rect = congrats_text.get_rect(center=(WIDTH // 2, 40))
        shadow = font_medium.render(f"Congratulations! Reached {milestone_score} points!", True, (150, 120, 0))
        surface.blit(shadow, (congrats_rect.x + 2, congrats_rect.y + 2))
        surface.blit(congrats_text, congrats_rect)
        title_y = 100
    else:
        title_y = 80
    title = font_big.render("Skin Selection", True, SPONGE_YELLOW)
    title_rect = title.get_rect(center=(WIDTH // 2, title_y))
    shadow = font_big.render("皮肤选择", True, (100, 80, 0))
    surface.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
    surface.blit(title, title_rect)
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
    max_scroll_left = 0
    max_scroll_right = min(0, viewport_w - 20 - content_width)
    scroll_x = max(max_scroll_right, min(max_scroll_left, scroll_x))
    left_arrow = pygame.Rect(viewport_x - 48, box_y + 70, 36, 40)
    right_arrow = pygame.Rect(viewport_x + viewport_w + 12, box_y + 70, 36, 40)
    pygame.draw.rect(surface, (80, 80, 80), left_arrow, border_radius=6)
    pygame.draw.rect(surface, (80, 80, 80), right_arrow, border_radius=6)
    pygame.draw.polygon(surface, (230, 230, 230), [(left_arrow.centerx + 7, left_arrow.centery-10), (left_arrow.centerx - 5, left_arrow.centery), (left_arrow.centerx + 7, left_arrow.centery+10)])
    pygame.draw.polygon(surface, (230, 230, 230), [(right_arrow.centerx - 7, right_arrow.centery-10), (right_arrow.centerx + 5, right_arrow.centery), (right_arrow.centerx - 7, right_arrow.centery+10)])
    old_clip = surface.get_clip()
    surface.set_clip(pygame.Rect(viewport_x, box_y, viewport_w, viewport_h))
    slot_positions = []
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
            surface.blit(selected_text, (box.centerx - selected_text.get_width()//2, box_y + box_height - 5))
        slot_positions.append(box)
    surface.set_clip(old_clip)
    for button in buttons:
        button.draw(surface, font_small)
    return slot_positions[0], slot_positions[1], slot_positions[2], slot_positions[3], slot_positions[4], left_arrow, right_arrow, max_scroll_right


def draw_bg_select(surface, buttons, current_bg, time_ms=0, scroll_x=0):
    draw_background(surface, time_ms, current_bg)
    font_big = scaled_font(72)
    font_medium = scaled_font(48)
    font_small = scaled_font(24)
    title = font_big.render("Background Selection", True, SPONGE_YELLOW)
    title_rect = title.get_rect(center=(WIDTH // 2, 80))
    shadow = font_big.render("Background Selection", True, (100, 80, 0))
    surface.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
    surface.blit(title, title_rect)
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
    max_scroll_left = 0
    max_scroll_right = min(0, viewport_w - 20 - content_width)
    scroll_x = max(max_scroll_right, min(max_scroll_left, scroll_x))
    left_arrow = pygame.Rect(viewport_x - 48, box_y + 60, 36, 40)
    right_arrow = pygame.Rect(viewport_x + viewport_w + 12, box_y + 60, 36, 40)
    pygame.draw.rect(surface, (80, 80, 80), left_arrow, border_radius=6)
    pygame.draw.rect(surface, (80, 80, 80), right_arrow, border_radius=6)
    pygame.draw.polygon(surface, (230, 230, 230), [(left_arrow.centerx + 7, left_arrow.centery-10), (left_arrow.centerx - 5, left_arrow.centery), (left_arrow.centerx + 7, left_arrow.centery+10)])
    pygame.draw.polygon(surface, (230, 230, 230), [(right_arrow.centerx - 7, right_arrow.centery-10), (right_arrow.centerx + 5, right_arrow.centery), (right_arrow.centerx - 7, right_arrow.centery+10)])
    old_clip = surface.get_clip()
    surface.set_clip(pygame.Rect(viewport_x, box_y, viewport_w, viewport_h))
    slot_positions = []
    for i, (label, bg_key) in enumerate(bg_items):
        x = int(content_start_x + i * (box_width + 30) + scroll_x)
        box = pygame.Rect(x, box_y, box_width, box_height)
        selected = current_bg == bg_key
        box_color = (100, 200, 100) if selected else (100, 100, 100)
        pygame.draw.rect(surface, box_color, box, border_radius=15, width=4 if selected else 2)
        pygame.draw.rect(surface, (255, 255, 255), box, border_radius=15)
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
    for button in buttons:
        button.draw(surface, font_small)
    default_bg_box = slot_positions[0] if len(slot_positions) > 0 else None
    beach_bg_box = slot_positions[1] if len(slot_positions) > 1 else None
    bamboo_bg_box = slot_positions[2] if len(slot_positions) > 2 else None
    maple_bg_box = slot_positions[3] if len(slot_positions) > 3 else None
    ice_bg_box = slot_positions[4] if len(slot_positions) > 4 else None
    return default_bg_box, beach_bg_box, bamboo_bg_box, maple_bg_box, ice_bg_box, left_arrow, right_arrow, max_scroll_right


def draw_game_over(surface, score, best_score, mouse_pos):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 50, 180))
    surface.blit(overlay, (0, 0))
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((6, 8, 30, 200))
    surface.blit(overlay, (0, 0))
    box_w = min(int(WIDTH * 0.72), s(760))
    box_h = min(int(HEIGHT * 0.58), s(520))
    box_x = (WIDTH - box_w) // 2
    box_y = (HEIGHT - box_h) // 2 - s(20)
    shadow = pygame.Surface((box_w + s(28), box_h + s(28)), pygame.SRCALPHA)
    pygame.draw.rect(shadow, (0, 0, 0, 120), (s(12), s(12), box_w, box_h), border_radius=max(8, s(20)))
    surface.blit(shadow, (box_x - s(12), box_y - s(12)))
    pygame.draw.rect(surface, (255, 255, 255), (box_x, box_y, box_w, box_h), border_radius=max(8, s(20)))
    pygame.draw.rect(surface, (255, 230, 120), (box_x, box_y, box_w, box_h), border_radius=max(8, s(20)), width=max(1, s(6)))
    stripe_h = s(26)
    pygame.draw.rect(surface, (255, 245, 200), (box_x, box_y, box_w, stripe_h), border_radius=max(6, s(20)))
    font_title = scaled_font(72)
    title = font_title.render("GAME OVER!", True, (200, 50, 50))
    title_rect = title.get_rect(center=(box_x + box_w // 2, box_y + stripe_h + s(36)))
    surface.blit(title, title_rect)
    font_score = scaled_font(36)
    score_text = font_score.render(f"Score: {score}", True, (50, 50, 50))
    best_text = font_score.render(f"Best: {best_score}", True, (200, 150, 0))
    surface.blit(score_text, (box_x + box_w // 2 - score_text.get_width() // 2, box_y + stripe_h + s(100)))
    surface.blit(best_text, (box_x + box_w // 2 - best_text.get_width() // 2, box_y + stripe_h + s(140)))
    btn_w = int(box_w * 0.5)
    btn_h = s(44)
    btn_x = box_x + box_w // 2 - btn_w // 2
    restart_rect = pygame.Rect(btn_x, box_y + box_h - s(170), btn_w, btn_h)
    home_rect = pygame.Rect(btn_x, box_y + box_h - s(110), btn_w, btn_h)
    def _draw_button(rect, base_color, text):
        hovered = rect.collidepoint(mouse_pos)
        pygame.draw.rect(surface, (20, 20, 20), (rect.x + s(4), rect.y + s(6), rect.w, rect.h), border_radius=max(6, s(12)))
        if hovered:
            glow = pygame.Surface((rect.w + s(16), rect.h + s(12)), pygame.SRCALPHA)
            pygame.draw.rect(glow, (255, 255, 220, 60), (0, 0, glow.get_width(), glow.get_height()), border_radius=max(8, s(14)))
            surface.blit(glow, (rect.x - s(8), rect.y - s(6)))
        face = tuple(min(255, c + 18) for c in base_color) if hovered else base_color
        pygame.draw.rect(surface, face, rect, border_radius=max(6, s(12)))
        pygame.draw.rect(surface, (12, 12, 12), rect, border_radius=max(6, s(12)), width=max(1, s(3)))
        btn_font = scaled_font(24)
        txt = btn_font.render(text, True, WHITE)
        surface.blit(txt, txt.get_rect(center=rect.center))
    _draw_button(restart_rect, (34, 139, 34), "重新开始")
    _draw_button(home_rect, (70, 70, 160), "返回菜单")
    hint_font = scaled_font(26)
    hint = hint_font.render("按 R 重新开始", True, (100, 100, 100))
    surface.blit(hint, (box_x + box_w // 2 - hint.get_width() // 2, box_y + box_h - s(28)))
    return restart_rect, home_rect


def draw_easter_egg(surface, time_ms):
    center_x, center_y = WIDTH // 2, HEIGHT // 2
    for i in range(0, HEIGHT, 2):
        inter = i / HEIGHT
        base_color = (int(20 + inter * 40), int(30 + inter * 70), int(80 + (1-inter) * 120))
        pygame.draw.line(surface, base_color, (0, i), (WIDTH, i), 2)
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
    pulse_base = abs(math.sin(time_ms * 0.005))
    for r in range(30, 210, 30):
        alpha = int(160 * (1 - r / 260) * (0.5 + pulse_base * 0.5))
        glow_val = int(255 * (0.6 + pulse_base * 0.4))
        pygame.draw.circle(surface, (glow_val, glow_val, 200), (center_x, center_y), int(r + pulse_base * 16), 4)
    random.seed(42)
    for i in range(45):
        tx = (time_ms * 0.2 + i * 60) % WIDTH
        ty = (i * 14 + math.sin(time_ms * 0.008 + i) * 18) % HEIGHT
        size = int(3 + abs(math.sin(time_ms * 0.015 + i)) * 3)
        col = (255, 220, random.randint(40, 80))
        pygame.draw.circle(surface, col, (int(tx), int(ty)), size)
    for i in range(8):
        shift = (time_ms * 0.16 + i * 80) % (WIDTH * 2)
        px = int((shift) - WIDTH)
        py = int(HEIGHT * 0.2 + i * 60 + math.sin(time_ms * 0.007 + i) * 40)
        pygame.draw.line(surface, (255, 230, 120), (px, py), (px + 26, py + 8), 4)
    font_title = scaled_font(96)
    font_subtitle = scaled_font(48)
    shake_x = math.sin(time_ms * 0.02) * 3
    shake_y = math.cos(time_ms * 0.015) * 3
    title_text = "100分Achievement"
    title_shadow = font_title.render(title_text, True, (20, 20, 20))
    for dx, dy in [(-3, -3), (3, -3), (-3, 3), (3, 3)]:
        rect = title_shadow.get_rect(center=(center_x + dx + shake_x, center_y - 80 + dy + shake_y))
        surface.blit(title_shadow, rect)
    title = font_title.render(title_text, True, (255, 255, 160))
    surface.blit(title, title.get_rect(center=(center_x + shake_x, center_y - 80 + shake_y)))
    mid_text = "中午成就：月下精英"
    mid = font_subtitle.render(mid_text, True, (255, 180, 90))
    surface.blit(mid, mid.get_rect(center=(center_x, center_y - 25)))
    badge_radius = 40
    for ring in range(1, 5):
        ring_alpha = max(0, 120 - ring * 20)
        ring_color = (255, 235, 150, ring_alpha)
        ring_surf = pygame.Surface((badge_radius * 4, badge_radius * 4), pygame.SRCALPHA)
        pygame.draw.circle(ring_surf, ring_color, (badge_radius * 2, badge_radius * 2), badge_radius + ring * 8, 3)
        surface.blit(ring_surf, (center_x - badge_radius * 2, center_y + 40 - badge_radius * 2))
    crown_points = [(center_x - 38, center_y + 35), (center_x - 20, center_y + 15), (center_x - 10, center_y + 37), (center_x, center_y + 15), (center_x + 10, center_y + 37), (center_x + 20, center_y + 15), (center_x + 38, center_y + 35)]
    pygame.draw.polygon(surface, (255, 235, 80), crown_points)
    pygame.draw.polygon(surface, (190, 150, 30), crown_points, 2)
    badge_font = scaled_font(30)
    badge_text = badge_font.render("中午王者", True, (255, 220, 90))
    surface.blit(badge_text, badge_text.get_rect(center=(center_x, center_y + 50)))
    for i in range(20):
        angle = i * (2 * math.pi / 20) + time_ms * 0.004
        rad = badge_radius + 16 + math.sin(time_ms * 0.02 + i) * 6
        px = center_x + math.cos(angle) * rad
        py = center_y + math.sin(angle) * rad
        glow_size = 2 + (math.sin(time_ms * 0.03 + i) + 1) / 2 * 2
        pygame.draw.circle(surface, (255, 230, 180), (int(px), int(py)), int(glow_size))
    subtitle_text = "100分! 继续冲刺!"
    bob = math.sin(time_ms * 0.012) * 6
    subtitle = font_subtitle.render(subtitle_text, True, (180, 250, 255))
    subtitle_rect = subtitle.get_rect(center=(center_x, center_y + 35 + bob))
    pygame.draw.rect(surface, (0, 0, 0, 80), (subtitle_rect.x - 12, subtitle_rect.y - 6, subtitle_rect.width + 24, subtitle_rect.height + 12), border_radius=8)
    surface.blit(subtitle, subtitle_rect)
    hint_font = scaled_font(28)
    hint = hint_font.render("按 空格键/点击继续游戏", True, (240, 240, 240))
    surface.blit(hint, hint.get_rect(center=(center_x, center_y + 110)))
    subtitle_text = "还在跳吗！！"
    subtitle_y = 280 + math.sin(time_ms * 0.008) * 5
    for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3), (-3, -3), (3, 3)]:
        outline = font_subtitle.render(subtitle_text, True, (0, 0, 0))
        outline_rect = outline.get_rect(center=(center_x + dx, subtitle_y + dy))
        surface.blit(outline, outline_rect)
    surface.blit(subtitle, subtitle.get_rect(center=(center_x, subtitle_y)))
