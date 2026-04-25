import math
import random

import pygame

from .config import *
from .utils import s, scaled_font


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
        if self.skin == SKIN_XIONGDA:
            # 熊大手感：略微加重重力与加力感，提供沉甸甸但有力的跳跃手感
            self.skin_gravity_mod = 1.04
            self.skin_power_mod = 1.06

        # 粒子/特效系统（用于蓄力、跳跃时的“拉屎”特效与待机特效）
        self.particles = []  # 每个粒子: {'type','x','y','vx','vy','life','size','color'}
        self.poop_emitter = 0  # 发射器计时（帧数），>0 时在跳跃期间持续产生拉屎粒子
        self.charge_glow = 0
        if self.is_jumping:
            self.vy += 0.42 * UI_SCALE

    def start_charge(self):
        """开始蓄力"""
        if not self.is_charging and not self.is_jumping:
            self.is_charging = True
            self.charge_start_time = pygame.time.get_ticks()
            self.jump_power = 0
            self.charge_glow = 0
            self.particles.clear()

    def cancel_charge(self):
        """取消蓄力"""
        self.is_charging = False
        self.jump_power = 0
        self.charge_glow = 0
        self.particles.clear()

    def update_charge(self, target_pos=None):
        """更新蓄力与瞄准方向。"""
        if not self.is_charging:
            return

        elapsed = pygame.time.get_ticks() - self.charge_start_time
        self.jump_power = min(100, elapsed * 0.08 + self.power_points * 0.02)
        self.charge_glow = min(120, elapsed * 0.14)

        if target_pos is not None:
            dx = target_pos[0] - self.x
            dy = target_pos[1] - self.y
            self.aim_angle = math.atan2(dy, dx)

        if self.skin == SKIN_ULTRAMAN and self.jump_power > 80:
            self.jump_power = 100

    def release_jump(self):
        """释放跳跃。"""
        if self.is_charging and not self.is_jumping:
            self.is_charging = False
            self.is_jumping = True
            power = self.jump_power / 100 * 18 + 10
            power *= self.skin_power_mod
            self.vx = power * math.cos(self.aim_angle) * UI_SCALE
            self.vy = power * math.sin(self.aim_angle) * UI_SCALE
            self.jump_power = 0
            self.charge_glow = 0
            self.poop_emitter = 12
            self._emit_takeoff_effect()

    def update(self):
        """玩家物理与特效更新。"""
        if self.is_charging:
            self.anim_time += 0.03
            self.face_offset = math.sin(self.anim_time * 2) * 2
        elif self.is_jumping:
            self.vy += self.gravity * self.skin_gravity_mod
            self.x += self.vx
            self.y += self.vy
            self.squash = max(0.75, min(1.1, 1.0 - self.vy * 0.002))
            self.anim_time += 0.05
            self.face_offset = math.sin(self.anim_time * 2) * 3
            if self.poop_emitter > 0:
                self._emit_poop_particles()
                self.poop_emitter -= 1
        else:
            self.anim_time += 0.02
            self.face_offset = math.sin(self.anim_time * 1.6) * 1.5
            self.squash = 1.0

        self._update_particles()

    def activate_skill(self):
        """激活皮肤技能（当前仅奥特曼技能）"""
        if self.skin != SKIN_ULTRAMAN:
            return
        now = pygame.time.get_ticks()
        if now - self.last_skill_time < self.skill_cooldown:
            return
        self.last_skill_time = now
        self.vy -= 5 * UI_SCALE
        self.buff_slime = True

    def _emit_takeoff_effect(self):
        self.particles.append({
            'type': 'glow',
            'x': self.x,
            'y': self.y,
            'vx': random.uniform(-0.9, 0.9) * UI_SCALE,
            'vy': random.uniform(-1.6, -0.9) * UI_SCALE,
            'life': 30,
            'size': s(3),
            'color': (255, 220, 90)
        })

    def _emit_poop_particles(self):
        for _ in range(2):
            self.particles.append({
                'type': 'poop',
                'x': self.x - self.width * 0.3 + random.uniform(0, self.width * 0.6),
                'y': self.y + random.uniform(0, self.height * 0.2),
                'vx': random.uniform(-0.8, 0.8) * UI_SCALE,
                'vy': random.uniform(1.0, 2.2) * UI_SCALE,
                'life': random.randint(20, 40),
                'size': random.randint(2, 4),
                'color': (139, 69, 19)
            })

    def _emit_land_splat(self, x, y):
        for _ in range(4):
            self.particles.append({
                'type': 'splat',
                'x': x + random.uniform(-6, 6),
                'y': y + random.uniform(-2, 2),
                'vx': random.uniform(-0.8, 0.8) * UI_SCALE,
                'vy': random.uniform(-1.4, -0.4) * UI_SCALE,
                'life': random.randint(18, 32),
                'size': random.randint(3, 6),
                'color': (60, 40, 20)
            })

    def _update_particles(self):
        new_particles = []
        for p in self.particles:
            p['x'] += p['vx']
            p['y'] += p['vy']
            p['life'] -= 1
            if p['type'] == 'poop':
                p['vy'] += 0.35 * UI_SCALE
                if p['life'] > 0:
                    new_particles.append(p)
            elif p['type'] == 'splat':
                if p['life'] > 0:
                    p['vx'] *= 0.98
                    p['vy'] += 0.12 * UI_SCALE
                    new_particles.append(p)
            elif p['type'] == 'glow':
                if p['life'] > 0:
                    new_particles.append(p)
        self.particles = new_particles
        if len(self.particles) > PLAYER_PARTICLE_LIMIT:
            self.particles = self.particles[-PLAYER_PARTICLE_LIMIT:]

    def draw(self, surface):
        if self.skin == SKIN_SPONGEBOB:
            self._draw_spongebob(surface)
        elif self.skin == SKIN_XIONGDA:
            self._draw_xiongda(surface)
        elif self.skin == SKIN_ULTRAMAN:
            self._draw_ultraman(surface)
        elif self.skin == SKIN_KUN:
            self._draw_kun(surface)
        elif self.skin == SKIN_GODZILLA:
            self._draw_godzilla(surface)
        else:
            self._draw_spongebob(surface)

    def _draw_particles(self, surface, types=None):
        if types is None:
            types = ('poop', 'splat', 'glow')
        for p in self.particles:
            if p['type'] not in types:
                continue
            if p['type'] == 'poop':
                color = p['color']
                pygame.draw.circle(surface, color, (int(p['x']), int(p['y'])), max(1, p['size']))
            elif p['type'] == 'splat':
                pygame.draw.circle(surface, p['color'], (int(p['x']), int(p['y'])), max(1, p['size']))
            elif p['type'] == 'glow':
                glow = pygame.Surface((p['size'] * 4, p['size'] * 4), pygame.SRCALPHA)
                pygame.draw.circle(glow, (*p['color'], 110), (p['size'] * 2, p['size'] * 2), p['size'] * 2)
                surface.blit(glow, (int(p['x'] - p['size'] * 2), int(p['y'] - p['size'] * 2)))

    def _draw_xiongda(self, surface):
        # 使用更短的绘制逻辑，避免冗长的完整形象渲染
        w = self.width * (2 - self.squash)
        h = self.height * self.squash
        x = self.x - w // 2
        y = self.y - h
        body_rect = pygame.Rect(int(x), int(y), int(w), int(h))
        pygame.draw.rect(surface, (160, 110, 60), body_rect, border_radius=12)
        pygame.draw.rect(surface, (110, 70, 40), body_rect, width=3, border_radius=12)
        pygame.draw.circle(surface, WHITE, (int(self.x - w * 0.2), int(y + h * 0.35)), int(w * 0.15))
        pygame.draw.circle(surface, WHITE, (int(self.x + w * 0.2), int(y + h * 0.35)), int(w * 0.15))
        pygame.draw.circle(surface, BLACK, (int(self.x - w * 0.2), int(y + h * 0.35)), int(w * 0.05))
        pygame.draw.circle(surface, BLACK, (int(self.x + w * 0.2), int(y + h * 0.35)), int(w * 0.05))
        self._draw_particles(surface, types=('splat', 'glow'))

    def _draw_ultraman(self, surface):
        time = pygame.time.get_ticks() * 0.001
        pulse = abs(math.sin(time * 3))
        SILVER_BASE = (220, 225, 235)
        SILVER_DARK = (150, 160, 180)
        PURPLE_BASE = (180, 60, 220)
        PURPLE_DARK = (100, 30, 140)
        RED_BASE = (240, 60, 60)
        GOLD_BASE = (255, 215, 100)
        BLUE_EYE = (80, 180, 255)
        w = self.width * (2 - self.squash)
        h = self.height * self.squash
        x = self.x - w // 2
        y = self.y - h
        home = pygame.Rect(int(x), int(y + h * 0.3), int(w), int(h * 0.6))
        pygame.draw.rect(surface, SILVER_BASE, home, border_radius=12)
        pygame.draw.rect(surface, SILVER_DARK, home, width=2, border_radius=12)
        pygame.draw.circle(surface, BLUE_EYE, (int(self.x - w * 0.18), int(y + h * 0.3)), int(w * 0.09))
        pygame.draw.circle(surface, BLUE_EYE, (int(self.x + w * 0.18), int(y + h * 0.3)), int(w * 0.09))
        if self.is_charging:
            pygame.draw.circle(surface, (180, 220, 255), (int(self.x), int(y + h * 0.5)), int(12 + pulse * 4), 3)

    def _draw_kun(self, surface):
        time = pygame.time.get_ticks() * 0.001
        bob = math.sin(time * 2) * 2
        w = self.width * (2 - self.squash) * 1.05
        h = self.height * self.squash * 1.05
        x = self.x - w // 2
        y = self.y - h + bob
        SKIN_BASE = (255, 210, 180)
        HAIR = (20, 20, 20)
        PANTONE = (20, 80, 170)
        body_rect = pygame.Rect(x + w * 0.20, y + h * 0.40, w * 0.60, h * 0.52)
        pygame.draw.rect(surface, SKIN_BASE, body_rect, border_radius=8)
        pygame.draw.circle(surface, HAIR, (int(self.x), int(y + h * 0.22)), int(w * 0.30))
        pygame.draw.rect(surface, PANTONE, (self.x - w * 0.19, y + h * 0.55, w * 0.38, h * 0.12), border_radius=5)

    def _draw_godzilla(self, surface):
        time = pygame.time.get_ticks() * 0.0015
        w = int(self.width * 1.95)
        h = int(self.height * 1.8)
        x = int(self.x - w * 0.5)
        y = int(self.y - h)
        body_color = (18, 28, 24)
        body_rect = pygame.Rect(int(x + w * 0.08), int(y + h * 0.18), int(w * 0.65), int(h * 0.56))
        pygame.draw.ellipse(surface, body_color, body_rect)
        head_center = (int(x + w * 0.18), int(y + h * 0.30))
        head_r = int(w * 0.22)
        pygame.draw.circle(surface, body_color, head_center, head_r)
        pygame.draw.circle(surface, (180, 250, 255), (head_center[0] + int(head_r * 0.05), head_center[1] - int(head_r * 0.08)), int(head_r * 0.26))

    def _draw_3d_circle(self, surface, center, radius, base_color, shadow_color, highlight_color, border_width=0):
        cx, cy = center
        pygame.draw.circle(surface, shadow_color, (cx + 2, cy + 2), radius)
        pygame.draw.circle(surface, base_color, center, radius)
        pygame.draw.circle(surface, highlight_color, (cx - radius // 3, cy - radius // 3), radius // 2)
        if border_width > 0:
            pygame.draw.circle(surface, shadow_color, center, radius, border_width)

    def _draw_3d_ellipse(self, surface, rect, base_color, shadow_color, highlight_color, border_width=0):
        x, y, w, h = rect
        pygame.draw.ellipse(surface, shadow_color, (x + 2, y + 2, w, h))
        pygame.draw.ellipse(surface, base_color, (x, y, w, h))
        pygame.draw.ellipse(surface, highlight_color, (x + w//4, y + h//4, w//2, h//3))
        if border_width > 0:
            pygame.draw.ellipse(surface, shadow_color, (x, y, w, h), border_width)

    def _draw_3d_rect(self, surface, rect, base_color, shadow_color, highlight_color, border_radius=0):
        x, y, w, h = rect if isinstance(rect, (list, tuple)) else (rect.x, rect.y, rect.w, rect.h)
        shadow_rect = pygame.Rect(x + 3, y + 3, w, h)
        pygame.draw.rect(surface, shadow_color, shadow_rect, border_radius=border_radius)
        main_rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(surface, base_color, main_rect, border_radius=border_radius)
        highlight_rect = pygame.Rect(x + 2, y + 2, w - 4, h // 3)
        pygame.draw.rect(surface, highlight_color, highlight_rect, border_radius=max(0, border_radius - 2))
        pygame.draw.rect(surface, shadow_color, main_rect, border_radius=border_radius, width=2)

    def _draw_spongebob(self, surface):
        w = self.width * (2 - self.squash)
        h = self.height * self.squash
        x = self.x - w // 2
        y = self.y - h
        time = pygame.time.get_ticks() * 0.001
        YELLOW_BASE = (255, 220, 50)
        YELLOW_DARK = (200, 170, 30)
        YELLOW_LIGHT = (255, 240, 100 + int(20 * abs(math.sin(time * 0.5))))
        YELLOW_HIGHLIGHT = (255, 250, 150)
        HOLE_COLORS = [(180, 150, 30), (160, 130, 25), (200, 170, 40)]
        for i in range(8):
            ratio = i / 8
            layer_color = (
                int(YELLOW_DARK[0] + (YELLOW_BASE[0] - YELLOW_DARK[0]) * ratio),
                int(YELLOW_DARK[1] + (YELLOW_BASE[1] - YELLOW_DARK[1]) * ratio),
                int(YELLOW_DARK[2] + (YELLOW_BASE[2] - YELLOW_DARK[2]) * ratio)
            )
            layer_rect = pygame.Rect(int(x) + i, int(y) + i, int(w) - i * 2, int(h) - i * 2)
            pygame.draw.rect(surface, layer_color, layer_rect, border_radius=8 - i)
        pygame.draw.rect(surface, YELLOW_DARK, (int(x), int(y), int(w), int(h)), border_radius=8, width=2)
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
            pygame.draw.circle(surface, (max(0, hole_color[0]-30), max(0, hole_color[1]-30), max(0, hole_color[2]-30)), (hole_x+2, hole_y+2), hr)
            pygame.draw.circle(surface, hole_color, (hole_x, hole_y), hr)
            pygame.draw.circle(surface, YELLOW_HIGHLIGHT, (hole_x-1, hole_y-1), hr, 2)
        face_y = y + h * 0.15 + self.face_offset
        eye_y = int(face_y + h * 0.20)
        left_eye = (int(x + w * 0.35), eye_y)
        right_eye = (int(x + w * 0.65), eye_y)
        eye_radius = int(w * 0.15)
        for eye_pos in [left_eye, right_eye]:
            pygame.draw.circle(surface, (200, 200, 200), (eye_pos[0]+2, eye_pos[1]+2), eye_radius)
            for r in range(eye_radius, 0, -2):
                ratio = r / eye_radius
                color = (int(255 - 10 * ratio), int(255 - 10 * ratio), int(255 - 5 * ratio))
                pygame.draw.circle(surface, color, eye_pos, r)
            pygame.draw.ellipse(surface, (255, 255, 255), (eye_pos[0]-eye_radius//2, eye_pos[1]-eye_radius//2, eye_radius, eye_radius//2))
        pupil_offset = min(self.vx * 0.3, 4)
        for ex, ey in [left_eye, right_eye]:
            iris_x = int(ex + pupil_offset)
            pygame.draw.circle(surface, EYE_BLUE, (iris_x, ey), eye_radius // 2)
            for r in range(eye_radius // 2, 0, -1):
                ratio = r / (eye_radius // 2)
                color = (int(100 + 50 * ratio), int(180 + 40 * ratio), int(255))
                pygame.draw.circle(surface, color, (iris_x, ey), r)
            pygame.draw.circle(surface, BLACK, (iris_x, ey), eye_radius // 4)
            pygame.draw.circle(surface, WHITE, (iris_x - 3, ey - 3), 4)
            pygame.draw.circle(surface, (200, 230, 255), (iris_x - 2, ey - 2), 2)
        for ex, ey in [left_eye, right_eye]:
            for angle_offset in [-35, 0, 35]:
                angle_rad = math.radians(angle_offset - 90)
                start = (int(ex + math.cos(angle_rad) * eye_radius), int(ey + math.sin(angle_rad) * eye_radius))
                end = (int(ex + math.cos(angle_rad) * (eye_radius + 12)), int(ey + math.sin(angle_rad) * (eye_radius + 12)))
                pygame.draw.line(surface, (30, 30, 30), (start[0]+1, start[1]+1), (end[0]+1, end[1]+1), 4)
                pygame.draw.line(surface, BLACK, start, end, 2)
                pygame.draw.line(surface, (80, 80, 80), start, end, 1)
        nose_x = int(x + w * 0.5)
        nose_y = int(face_y + h * 0.35)
        nose_w, nose_h = 14, 18
        pygame.draw.ellipse(surface, YELLOW_DARK, (nose_x-nose_w//2+2, nose_y-nose_h//2+2, nose_w, nose_h))
        for i in range(3):
            offset = i
            color = (
                min(255, max(0, YELLOW_BASE[0] + i * 10)),
                min(255, max(0, YELLOW_BASE[1] + i * 10)),
                min(255, max(0, YELLOW_BASE[2] + i * 5))
            )
            pygame.draw.ellipse(surface, color, (nose_x-nose_w//2-offset, nose_y-nose_h//2-offset, nose_w+offset*2, nose_h+offset*2))
        pygame.draw.ellipse(surface, YELLOW_HIGHLIGHT, (nose_x-nose_w//4, nose_y-nose_h//3, nose_w//2, nose_h//3))
        mouth_y = int(face_y + h * 0.50)
        mouth_width = int(w * 0.45)
        points = []
        for t in range(0, 101, 5):
            t = t / 100
            mx = int(x + w * 0.275 + mouth_width * t)
            my = int(mouth_y + 8 * math.sin(t * math.pi))
            points.append((mx+2, my+2))
        if len(points) > 1:
            pygame.draw.lines(surface, (100, 80, 0), False, points, 5)
        points = []
        for t in range(0, 101, 5):
            t = t / 100
            mx = int(x + w * 0.275 + mouth_width * t)
            my = int(mouth_y + 8 * math.sin(t * math.pi))
            points.append((mx, my))
        if len(points) > 1:
            pygame.draw.lines(surface, (80, 40, 20), False, points, 3)
        cheek_y = int(face_y + h * 0.40)
        for cx in [int(x + w * 0.15), int(x + w * 0.85)]:
            pygame.draw.circle(surface, (220, 120, 120), (cx+1, cheek_y+1), 8)
            for r in range(8, 3, -1):
                ratio = r / 8
                color = (int(255 * ratio + 200 * (1-ratio)), int(150 * ratio + 100 * (1-ratio)), int(150 * ratio + 100 * (1-ratio)))
                pygame.draw.circle(surface, color, (cx, cheek_y), r)
            pygame.draw.circle(surface, (255, 200, 200), (cx-2, cheek_y-2), 3)
        pants_h = h * 0.30
        pants_y = y + h - pants_h
        for i in range(int(pants_h)):
            ratio = i / pants_h
            color = (int(139 - 30 * ratio), int(69 - 20 * ratio), int(19 - 10 * ratio))
            pygame.draw.line(surface, color, (int(x), int(pants_y + i)), (int(x + w), int(pants_y + i)))
        pygame.draw.rect(surface, (100, 50, 10), (int(x), int(pants_y), int(w), int(pants_h)), border_radius=5, width=2)
        belt_y = int(pants_y + pants_h * 0.25)
        for i in range(4):
            belt_x = int(x + w * 0.15 + i * w * 0.23)
            pygame.draw.rect(surface, (20, 20, 20), (belt_x+1, belt_y+1, 12, 10), border_radius=3)
            for j in range(10):
                ratio = j / 10
                color = (int(40 + 20 * abs(0.5 - ratio) * 2),) * 3
                pygame.draw.line(surface, color, (belt_x, belt_y + j), (belt_x + 11, belt_y + j))
            pygame.draw.rect(surface, (20, 20, 20), (belt_x, belt_y, 12, 10), 1, border_radius=3)
        shirt_h = h * 0.10
        shirt_y = pants_y - shirt_h
        for i in range(int(shirt_h)):
            ratio = i / shirt_h
            color = (int(255 - 30 * ratio), int(255 - 30 * ratio), int(255 - 20 * ratio))
            pygame.draw.line(surface, color, (int(x), int(shirt_y + i)), (int(x + w), int(shirt_y + i)))
        pygame.draw.rect(surface, (200, 200, 200), (int(x), int(shirt_y), int(w), int(shirt_h)), border_radius=2, width=1)
        tie_points = [
            (nose_x, int(shirt_y) + 1),
            (nose_x - 8, int(shirt_y + shirt_h * 0.5)),
            (nose_x, int(shirt_y + shirt_h) - 2),
            (nose_x + 8, int(shirt_y + shirt_h * 0.5))
        ]
        shadow_pts = [(p[0]+2, p[1]+2) for p in tie_points]
        pygame.draw.polygon(surface, (150, 30, 30), shadow_pts)
        pygame.draw.polygon(surface, (200, 50, 50), tie_points)
        pygame.draw.polygon(surface, (255, 100, 100), [tie_points[0], (nose_x-4, tie_points[1][1]), (nose_x, tie_points[2][1]-2)])
        leg_w, leg_h = 8, 20
        left_leg_x = int(x + w * 0.30)
        right_leg_x = int(x + w * 0.70)
        leg_y = int(y + h)
        for lx in [left_leg_x, right_leg_x]:
            pygame.draw.rect(surface, YELLOW_DARK, (lx - leg_w//2 + 2, leg_y + 2, leg_w, leg_h), border_radius=3)
            for i in range(leg_w):
                ratio = abs(i - leg_w//2) / (leg_w//2)
                color = (int(YELLOW_BASE[0] - 30 * ratio), int(YELLOW_BASE[1] - 30 * ratio), int(YELLOW_BASE[2] - 20 * ratio))
                pygame.draw.line(surface, color, (lx - leg_w//2 + i, leg_y), (lx - leg_w//2 + i, leg_y + leg_h))
        sock_h = 12
        for lx in [left_leg_x, right_leg_x]:
            sock_y = leg_y + leg_h - sock_h
            pygame.draw.rect(surface, WHITE, (lx - leg_w//2 - 1, sock_y, leg_w + 2, sock_h), border_radius=2)
            for stripe_y in [sock_y + 3, sock_y + 7]:
                pygame.draw.rect(surface, (255, 80, 80), (lx - leg_w//2 - 1, stripe_y, leg_w + 2, 3))
            pygame.draw.rect(surface, (200, 200, 200), (lx - leg_w//2 - 1, sock_y, leg_w + 2, sock_h), 1, border_radius=2)
        for lx in [left_leg_x, right_leg_x]:
            shoe_y = leg_y + leg_h
            pygame.draw.ellipse(surface, (15, 15, 15), (lx - 13, shoe_y + 3, 26, 16))
            for i in range(12):
                ratio = i / 12
                color = (int(40 + 20 * ratio), int(40 + 20 * ratio), int(40 + 20 * ratio))
                pygame.draw.ellipse(surface, color, (lx - 12 + i//3, shoe_y + i//4, 24 - i//2, 12 - i//4))
            pygame.draw.ellipse(surface, (80, 80, 80), (lx - 8, shoe_y + 2, 10, 5))

    def get_feet_pos(self):
        return (self.x, self.y)
