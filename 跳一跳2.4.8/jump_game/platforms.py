import math
import random

import pygame

from .config import *
from .utils import s


class Platform:
    """季节主题平台"""
    def __init__(self, x, y, width=120, height=40, season=None):
        self.x = float(x)
        self.y = float(y)
        self.width = float(width)
        self.height = float(height)
        self.season = season if season else random.choice(SEASONS)
        self.particles = []
        self._init_season_particles()
        self.collision_padding = s(8)
        self.update_collision_rect()
        self._init_surface_texture()
        self.has_african_star = False
        self.anim_time = random.random() * 6.28

    def _init_season_particles(self):
        if self.season == SEASON_SPRING:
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
            for _ in range(random.randint(5, 10)):
                self.particles.append({
                    'x': random.randint(0, int(self.width)),
                    'y': random.randint(-s(15), s(5)),
                    'size': int(random.randint(2, 4) * UI_SCALE),
                    'phase': random.uniform(0, 6.28),
                    'speed': random.uniform(0.02, 0.04) * UI_SCALE
                })
        elif self.season == SEASON_AUTUMN:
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
            for _ in range(random.randint(6, 12)):
                self.particles.append({
                    'x': random.randint(0, int(self.width)),
                    'y': random.randint(-s(25), 0),
                    'size': int(random.randint(2, 5) * UI_SCALE),
                    'speed_y': random.uniform(0.8, 1.5) * UI_SCALE,
                    'sway': random.uniform(0, 6.28),
                    'sway_speed': random.uniform(0.03, 0.08),
                    'crystal_shape': random.choice([0, 1, 2])
                })

    def update_collision_rect(self):
        pad = int(self.collision_padding)
        try:
            self.collision_rect = pygame.Rect(int(self.x - pad), int(self.y - pad), int(self.width + pad * 2), int(self.height + pad * 2))
        except Exception:
            self.collision_rect = pygame.Rect(int(self.x), int(self.y), int(self.width), int(self.height))

    def _init_surface_texture(self):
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
        self.anim_time += 0.016
        if self.season == SEASON_SPRING:
            for p in self.particles:
                p['y'] += p['speed_y']
                p['sway'] += p['sway_speed']
                p['x'] += math.sin(p['sway']) * 0.5
                if p['y'] > self.height + s(10):
                    p['y'] = -s(10)
                    p['x'] = random.randint(0, int(self.width))
        elif self.season == SEASON_SUMMER:
            for p in self.particles:
                p['phase'] += p['speed']
        elif self.season == SEASON_AUTUMN:
            for p in self.particles:
                p['y'] += p['speed_y']
                p['x'] += p['drift']
                p['rotation'] += p['rot_speed']
                if p['y'] > self.height + s(10):
                    p['y'] = -s(10)
                    p['x'] = random.randint(0, int(self.width))
        elif self.season == SEASON_WINTER:
            for p in self.particles:
                p['y'] += p['speed_y']
                p['sway'] += p['sway_speed']
                p['x'] += math.sin(p['sway']) * 0.8
                if p['y'] > self.height + s(10):
                    p['y'] = -s(10)
                    p['x'] = random.randint(0, int(self.width))
        try:
            self.update_collision_rect()
        except Exception:
            pass

    def draw(self, surface, is_target=False, time_ms=0):
        if AFRICAN_HELL_MODE:
            base_color = (180, 30, 20) if not is_target else (220, 70, 40)
            dark_color = (120, 10, 10)
            border_color = (100, 0, 0)
            highlight_color = (255, 140, 80)
        elif self.season == SEASON_SPRING:
            base_color = (144, 238, 144) if not is_target else (255, 182, 193)
            dark_color = (100, 180, 100)
            border_color = (85, 150, 85)
            highlight_color = (200, 255, 200)
        elif self.season == SEASON_SUMMER:
            base_color = (34, 139, 34) if not is_target else (50, 205, 50)
            dark_color = (20, 100, 20)
            border_color = (15, 80, 15)
            highlight_color = (100, 200, 100)
        elif self.season == SEASON_AUTUMN:
            base_color = (205, 133, 63) if not is_target else (218, 165, 32)
            dark_color = (160, 100, 40)
            border_color = (130, 80, 30)
            highlight_color = (255, 200, 100)
        elif self.season == SEASON_WINTER:
            base_color = (176, 224, 230) if not is_target else (200, 240, 255)
            dark_color = (120, 180, 200)
            border_color = (100, 160, 180)
            highlight_color = (230, 250, 255)
        else:
            base_color = (100, 180, 255)
            dark_color = (60, 140, 200)
            border_color = (50, 130, 180)
            highlight_color = (180, 220, 255)
        pygame.draw.rect(surface, base_color, (int(self.x), int(self.y), int(self.width), int(self.height)), border_radius=8)
        pygame.draw.rect(surface, border_color, (int(self.x), int(self.y), int(self.width), int(self.height)), border_radius=8, width=2)
        try:
            for t in self.texture_points:
                px = int(self.x + t['x'])
                py = int(self.y + t['y'])
                pygame.draw.circle(surface, t['color'], (px, py), max(1, int(t['r'])))
        except Exception:
            pass
        if self.season == SEASON_SPRING:
            self._draw_spring_effect(surface, dark_color, highlight_color)
        elif self.season == SEASON_SUMMER:
            self._draw_summer_effect(surface, highlight_color)
        elif self.season == SEASON_AUTUMN:
            self._draw_autumn_effect(surface)
        elif self.season == SEASON_WINTER:
            self._draw_winter_effect(surface)
        pygame.draw.rect(surface, highlight_color, (self.x + 5, self.y + 5, self.width - 10, 6), border_radius=3)
        if AFRICAN_HELL_MODE:
            magma_top = pygame.Rect(int(self.x), int(self.y - s(8)), int(self.width), s(10))
            pygame.draw.rect(surface, (210, 50, 30), magma_top, border_radius=5)
            pygame.draw.rect(surface, (255, 150, 60), (int(self.x + s(4)), int(self.y - s(6)), int(self.width - s(8)), s(4)), border_radius=4)
            for drip_offset in (s(16), self.width / 2, self.width - s(18)):
                dx = int(self.x + drip_offset)
                start_y = int(self.y - s(4))
                end_y = int(self.y + s(10) + random.randint(0, 6))
                pygame.draw.line(surface, (255, 160, 80), (dx, start_y), (dx, end_y), max(1, s(2)))
                pygame.draw.line(surface, (255, 190, 110), (dx, int(self.y + s(2))), (dx, end_y - s(2)), max(1, s(1)))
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
        for i in range(0, int(self.width), 8):
            grass_h = 3 + int(math.sin(self.anim_time * 2 + i * 0.1) * 2)
            pygame.draw.line(surface, dark_color, (self.x + i, self.y + self.height), (self.x + i, self.y + self.height + grass_h), 2)
        for p in self.particles:
            px = self.x + p['x']
            py = self.y + p['y']
            pygame.draw.ellipse(surface, p['color'], (int(px - p['size']), int(py - p['size']//2), p['size'] * 2, p['size']))

    def _draw_summer_effect(self, surface, highlight_color):
        for i in range(0, int(self.width), 5):
            grass_h = 4 + int(math.sin(self.anim_time * 3 + i * 0.15) * 2)
            pygame.draw.line(surface, (20, 100, 20), (self.x + i, self.y + self.height), (self.x + i + 2, self.y + self.height + grass_h), 2)
        for p in self.particles:
            glow = abs(math.sin(p['phase']))
            px = self.x + p['x']
            py = self.y + p['y']
            size = int(p['size'] + glow * 2)
            alpha_val = int(150 + glow * 105)
            pygame.draw.circle(surface, (alpha_val, 255, alpha_val), (int(px), int(py)), size)
            pygame.draw.circle(surface, (200, 255, 200), (int(px - 1), int(py - 1)), size // 2)

    def _draw_autumn_effect(self, surface):
        for i in range(0, int(self.width), 12):
            pile_y = self.y + self.height - 5 + int(math.sin(i * 0.2) * 3)
            pygame.draw.ellipse(surface, (180, 120, 40), (self.x + i, pile_y, 8, 5))
        for p in self.particles:
            px = self.x + p['x']
            py = self.y + p['y']
            rot = p['rotation']
            points = []
            for angle in [0, 2.09, 4.18]:
                rad = rot + angle
                tip_x = px + math.cos(rad) * p['size']
                tip_y = py + math.sin(rad) * p['size']
                side1_x = px + math.cos(rad - 0.5) * p['size'] * 0.5
                side1_y = py + math.sin(rad - 0.5) * p['size'] * 0.5
                side2_x = px + math.cos(rad + 0.5) * p['size'] * 0.5
                side2_y = py + math.sin(rad + 0.5) * p['size'] * 0.5
                points.extend([(side1_x, side1_y), (tip_x, tip_y), (side2_x, side2_y)])
            if len(points) >= 3:
                pygame.draw.polygon(surface, p['color'], points)
                pygame.draw.polygon(surface, (150, 100, 30), points, 1)

    def _draw_winter_effect(self, surface):
        ice_color = (220, 240, 255)
        for i in range(0, int(self.width), 15):
            ice_y = self.y + int(math.sin(i * 0.1 + self.anim_time) * 2)
            pygame.draw.ellipse(surface, ice_color, (self.x + i, ice_y, 10, 4))
        for p in self.particles:
            px = self.x + p['x']
            py = self.y + p['y']
            size = p['size']
            if p['crystal_shape'] == 0:
                points = []
                for i in range(6):
                    angle = math.radians(i * 60)
                    points.append((px + math.cos(angle) * size, py + math.sin(angle) * size))
                pygame.draw.polygon(surface, (255, 255, 255), points)
            elif p['crystal_shape'] == 1:
                pygame.draw.line(surface, (255, 255, 255), (px - size, py), (px + size, py), 2)
                pygame.draw.line(surface, (255, 255, 255), (px, py - size), (px, py + size), 2)
            else:
                pygame.draw.circle(surface, (255, 255, 255), (int(px), int(py)), size)
            if random.random() < 0.1:
                pygame.draw.circle(surface, (200, 240, 255), (int(px), int(py)), size + 2, 1)

    def get_feet_pos(self):
        return (self.x, self.y)


class MovingPlatform(Platform):
    """可移动平台 - 跳上去增加蓄力点数"""
    def __init__(self, x, y, width=120, height=40, season=None):
        super().__init__(x, y, width, height, season)
        self.start_x = x
        self.move_range = s(random.randint(50, 150))
        self.speed = random.uniform(1, 3) * UI_SCALE
        self.direction = 1
        self.bonus_power = random.randint(10, 30)
        self.collected = False

    def update(self, time_ms):
        super().update(time_ms)
        self.x += self.speed * self.direction
        if self.x > self.start_x + self.move_range:
            self.direction = -1
        elif self.x < self.start_x - self.move_range:
            self.direction = 1
        try:
            self.update_collision_rect()
        except Exception:
            pass

    def draw(self, surface, is_target=False, time_ms=0):
        super().draw(surface, is_target, time_ms)
        if not self.collected:
            center_x = self.x + self.width // 2
            center_y = self.y + self.height // 2
            glow = abs(math.sin(time_ms * 0.005)) * 255
            color = (int(255 - glow * 0.5), int(200 + glow * 0.2), 50)
            pygame.draw.circle(surface, color, (int(center_x), int(center_y)), 6)
            pygame.draw.circle(surface, (255, 255, 200), (int(center_x - 2), int(center_y - 2)), 3)
            font = scaled_font(20)
            bonus_text = font.render(f"+{self.bonus_power}", True, (255, 255, 100))
            surface.blit(bonus_text, (int(center_x - bonus_text.get_width() // 2), int(self.y - 15)))
            arrow_y = self.y + self.height // 2
            if self.direction > 0:
                pygame.draw.polygon(surface, (255, 255, 255), [(self.x + self.width - 15, arrow_y - 3), (self.x + self.width - 10, arrow_y), (self.x + self.width - 15, arrow_y + 3)])
            else:
                pygame.draw.polygon(surface, (255, 255, 255), [(self.x + 15, arrow_y - 3), (self.x + 10, arrow_y), (self.x + 15, arrow_y + 3)])


class VerticalMovingPlatform(Platform):
    """上下浮动平台 - 行为类似 MovingPlatform，但在 Y 方向移动"""
    def __init__(self, x, y, width=120, height=40, season=None):
        super().__init__(x, y, width, height, season)
        self.start_y = y
        self.move_range = s(random.randint(30, 150))
        self.speed = random.uniform(0.8, 2.5) * UI_SCALE
        self.direction = 1
        self.bonus_power = random.randint(10, 30)
        self.collected = False

    def update(self, time_ms):
        super().update(time_ms)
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
        if not self.collected:
            center_x = self.x + self.width // 2
            center_y = self.y + self.height // 2
            glow = abs(math.sin(time_ms * 0.005)) * 255
            color = (int(255 - glow * 0.5), int(200 + glow * 0.2), 50)
            pygame.draw.circle(surface, color, (int(center_x), int(center_y)), 6)
            pygame.draw.circle(surface, (255, 255, 200), (int(center_x - 2), int(center_y - 2)), 3)
            font = scaled_font(20)
            bonus_text = font.render(f"+{self.bonus_power}", True, (255, 255, 100))
            surface.blit(bonus_text, (int(center_x - bonus_text.get_width() // 2), int(self.y - 15)))
            cx = int(self.x + self.width // 2)
            if self.direction > 0:
                pygame.draw.polygon(surface, (255, 255, 255), [(cx - 6, int(self.y + self.height - 12)), (cx + 6, int(self.y + self.height - 12)), (cx, int(self.y + self.height - 6))])
            else:
                pygame.draw.polygon(surface, (255, 255, 255), [(cx - 6, int(self.y + 12)), (cx + 6, int(self.y + 12)), (cx, int(self.y + 6))])


def generate_platform(last_platform, min_distance=150, max_distance=260):
    last_x = last_platform.x + last_platform.width // 2
    last_y = last_platform.y
    distance = s(random.randint(min_distance, max_distance))
    directions = [
        (0.5, -1),
        (0.8, -0.5),
        (0.3, -1.2),
    ]
    dx, dy = random.choice(directions)
    new_x = last_x + distance * dx
    new_y = last_y + distance * dy
    new_x = max(last_x + s(80), min(new_x, last_x + s(260)))
    new_y = max(last_y - s(200), min(new_y, last_y - s(60)))
    new_width = s(random.randint(80, 130))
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
    seed = 1000 + int(level_idx)
    rnd = random.Random(seed)
    start_platform = Platform(s(50), HEIGHT - s(150), s(120), s(40))
    platforms = [start_platform]
    current = start_platform
    total_platforms = 25 + min(level_idx * 2, 15)
    if level_idx == 1:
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
    for i in range(total_platforms):
        base_gap = 180 + level_idx * 6
        gap_variation = max(10, 35 - level_idx * 2)
        distance = s(int(base_gap + rnd.randint(-gap_variation, gap_variation)))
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
        if level_idx >= 5 and i % 5 == 0:
            new_plat = MovingPlatform(new_x, new_y, new_width, s(40))
        elif level_idx >= 3 and i % 6 == 0:
            new_plat = VerticalMovingPlatform(new_x, new_y, new_width, s(40))
        else:
            new_plat = Platform(new_x, new_y, new_width, s(40))
        platforms.append(new_plat)
        current = new_plat
    return platforms


def ensure_endless_screen_platform(platforms, current_platform_idx, camera_x, camera_y):
    def visible(pf):
        sx = pf.x - camera_x
        sy = pf.y - camera_y
        return sx + pf.width >= 0 and sx <= WIDTH and sy + pf.height >= 0 and sy <= HEIGHT
    future_platforms = platforms[current_platform_idx + 1:]
    if any(visible(pf) for pf in future_platforms):
        return platforms
    seed_platform = platforms[current_platform_idx]
    attempts = 0
    while attempts < 8:
        new_pf = generate_platform(seed_platform)
        platforms.insert(current_platform_idx + 1 + attempts, new_pf)
        if visible(new_pf):
            break
        seed_platform = new_pf
        attempts += 1
    return platforms
