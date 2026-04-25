import arcade
import random
import math

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
SCREEN_TITLE = "跳一跳 Arcade 版本"
UI_SCALE = 2.0

# 游戏状态
MENU = 0
PLAYING = 1
LEVEL_SELECT = 2
LEVEL_INTRO = 3
LEVEL_SUCCESS = 4
GAME_OVER = 5
SKIN_SELECT = 6
BG_SELECT = 7
EASTER_EGG = 8

# 背景
BG_DEFAULT = "default"
BG_BEACH = "beach"
BG_BAMBOO = "bamboo"
BG_MAPLE = "maple"
BG_ICE = "ice"

# 季节平台
SEASON_SPRING = "spring"
SEASON_SUMMER = "summer"
SEASON_AUTUMN = "autumn"
SEASON_WINTER = "winter"
SEASONS = [SEASON_SPRING, SEASON_SUMMER, SEASON_AUTUMN, SEASON_WINTER]

# 皮肤
SKIN_SPONGEBOB = "spongebob"
SKIN_XIONGDA = "xiongda"
SKIN_ULTRAMAN = "ultraman"
SKIN_KUN = "kun"
SKIN_GODZILLA = "godzilla"
SKIN_LIST = [SKIN_SPONGEBOB, SKIN_XIONGDA, SKIN_ULTRAMAN, SKIN_KUN, SKIN_GODZILLA]

# 物理参数
GRAVITY = 0.42 * UI_SCALE
PLAYER_PARTICLE_LIMIT = 260


def s(value):
    return int(value * UI_SCALE)


class UIButton:
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=arcade.color.WHITE):
        self.rect = arcade.Rectangle(x + width / 2, y + height / 2, width, height, color)
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.hovered = False

    def contains_point(self, x, y):
        return self.x <= x <= self.x + self.width and self.y <= y <= self.y + self.height

    def draw(self):
        color = self.hover_color if self.hovered else self.color
        arcade.draw_rectangle_filled(self.x + self.width / 2, self.y + self.height / 2,
                                     self.width, self.height, color)
        arcade.draw_rectangle_outline(self.x + self.width / 2, self.y + self.height / 2,
                                      self.width, self.height, arcade.color.DARK_GRAY, border_width=2)
        arcade.draw_text(self.text, self.x + self.width / 2, self.y + self.height / 2,
                         self.text_color, font_size=s(20), anchor_x="center", anchor_y="center")


class Platform:
    def __init__(self, x, y, width=120, height=40, season=None, movement="static"):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.season = season or random.choice(SEASONS)
        self.movement = movement
        self.move_dir = 1
        self.move_range = s(random.randint(60, 140))
        self.speed = random.uniform(1.4, 3.0) * UI_SCALE
        self.start_x = x
        self.start_y = y
        self.has_african_star = False
        self.collected = False
        self.particles = []
        self.anim_time = random.random() * math.pi * 2

    def update(self, delta_time):
        self.anim_time += delta_time * 8
        if self.movement == "horizontal":
            self.x += self.speed * self.move_dir * delta_time * 60
            if self.x > self.start_x + self.move_range:
                self.move_dir = -1
            elif self.x < self.start_x - self.move_range:
                self.move_dir = 1
        elif self.movement == "vertical":
            self.y += self.speed * self.move_dir * delta_time * 60
            if self.y > self.start_y + self.move_range:
                self.move_dir = -1
            elif self.y < self.start_y - self.move_range:
                self.move_dir = 1
        self._update_particles(delta_time)

    def _update_particles(self, delta_time):
        if self.season == SEASON_SUMMER and random.random() < 0.04:
            self.particles.append({'x': random.uniform(self.x, self.x + self.width),
                                   'y': self.y + self.height,
                                   'size': random.uniform(2, 4),
                                   'phase': 0})
        if self.season == SEASON_AUTUMN and random.random() < 0.04:
            self.particles.append({'x': random.uniform(self.x, self.x + self.width),
                                   'y': self.y + self.height,
                                   'size': random.uniform(4, 7),
                                   'rotation': random.uniform(0, math.pi * 2),
                                   'speed': random.uniform(0.2, 0.6)})
        live = []
        for p in self.particles:
            if self.season == SEASON_SUMMER:
                p['phase'] += delta_time * 4
                p['y'] += delta_time * 10
                if p['y'] < self.y + self.height + s(20):
                    live.append(p)
            elif self.season == SEASON_AUTUMN:
                p['y'] -= delta_time * 20
                p['x'] += math.sin(p['rotation']) * delta_time * 15
                p['rotation'] += delta_time * 2
                if p['y'] > self.y:
                    live.append(p)
        self.particles = live

    def draw(self, camera_x, camera_y, is_target=False, hell_mode=False):
        screen_x = self.x - camera_x
        screen_y = self.y - camera_y
        if hell_mode:
            base = arcade.color.DARK_RED
            border = arcade.color.RED_ORANGE
            highlight = arcade.color.ORANGE
        else:
            if self.season == SEASON_SPRING:
                base = arcade.color.MEDIUM_SPRING_GREEN if not is_target else arcade.color.LIGHT_PINK
                border = arcade.color.DARK_SEA_GREEN
                highlight = arcade.color.PALETURQUOISE
            elif self.season == SEASON_SUMMER:
                base = arcade.color.FOREST_GREEN if not is_target else arcade.color.GREEN_YELLOW
                border = arcade.color.DARK_GREEN
                highlight = arcade.color.LIGHT_GREEN
            elif self.season == SEASON_AUTUMN:
                base = arcade.color.LIGHT_BROWN if not is_target else arcade.color.GOLDEN_POPPY
                border = arcade.color.DARK_BROWN
                highlight = arcade.color.PAPAYA_WHIP
            elif self.season == SEASON_WINTER:
                base = arcade.color.LIGHT_CYAN if not is_target else arcade.color.LIGHT_BLUE
                border = arcade.color.SKY_BLUE
                highlight = arcade.color.WHITE_SMOKE
            else:
                base = arcade.color.GRAY
                border = arcade.color.DARK_GRAY
                highlight = arcade.color.LIGHT_GRAY
        arcade.draw_rectangle_filled(screen_x + self.width / 2,
                                     screen_y + self.height / 2,
                                     self.width, self.height, base, border_radius=10)
        arcade.draw_rectangle_outline(screen_x + self.width / 2,
                                      screen_y + self.height / 2,
                                      self.width, self.height, border, border_width=3, border_radius=10)
        arcade.draw_rectangle_filled(screen_x + self.width / 2,
                                     screen_y + self.height - 6,
                                     self.width - 8, 8, highlight, border_radius=4)

        if self.has_african_star:
            cx = screen_x + self.width / 2
            cy = screen_y + self.height + s(10)
            arcade.draw_polygon_filled([
                (cx, cy + s(10)),
                (cx + s(8), cy),
                (cx, cy - s(10)),
                (cx - s(8), cy)
            ], arcade.color.SKY_BLUE)
            arcade.draw_polygon_outline([
                (cx, cy + s(10)),
                (cx + s(8), cy),
                (cx, cy - s(10)),
                (cx - s(8), cy)
            ], arcade.color.WHITE, border_width=2)

        if hell_mode:
            for i in range(3):
                drip_x = screen_x + self.width * (0.2 + i * 0.3)
                drip_y = screen_y + self.height - s(4)
                drip_len = s(12) + int(math.sin(self.anim_time + i) * s(4))
                arcade.draw_line(drip_x, drip_y, drip_x, drip_y - drip_len, arcade.color.ORANGE_RED, s(3))
                arcade.draw_circle_filled(drip_x, drip_y - drip_len - s(2), s(2), arcade.color.YELLOW_ORANGE)

        if self.season == SEASON_SUMMER:
            for p in self.particles:
                arcade.draw_circle_filled(p['x'] - camera_x, p['y'] - camera_y, p['size'], arcade.color.LIGHT_GOLDENROD)
        elif self.season == SEASON_AUTUMN:
            for p in self.particles:
                arcade.draw_polygon_filled([
                    (p['x'] - camera_x, p['y'] - camera_y),
                    (p['x'] - camera_x + 6, p['y'] - camera_y + 3),
                    (p['x'] - camera_x + 2, p['y'] - camera_y + 10),
                    (p['x'] - camera_x - 4, p['y'] - camera_y + 9)
                ], arcade.color.DARK_ORANGE)

    def contains_point(self, px, py, padding=15):
        return (self.x - padding <= px <= self.x + self.width + padding and
                self.y - padding <= py <= self.y + self.height + padding)


class Player:
    def __init__(self, x, y, skin=SKIN_SPONGEBOB):
        self.x = x
        self.y = y
        self.width = s(48)
        self.height = s(64)
        self.vx = 0.0
        self.vy = 0.0
        self.is_jumping = False
        self.is_charging = False
        self.jump_power = 0.0
        self.aim_angle = -math.pi / 2
        self.score = 0
        self.power_points = 0
        self.best_score = 0
        self.skin = skin
        self.anim_time = 0.0
        self.can_double_jump = False
        self.skill_cooldown = 3500
        self.last_skill_time = -9999
        self.particles = []

    @property
    def gravity(self):
        if self.skin == SKIN_GODZILLA:
            return GRAVITY * 1.08
        if self.skin == SKIN_ULTRAMAN:
            return GRAVITY * 0.88
        return GRAVITY

    def start_charge(self):
        if not self.is_jumping and not self.is_charging:
            self.is_charging = True
            self.jump_power = 0.0
            return True
        return False

    def release_jump(self):
        if self.is_charging and not self.is_jumping:
            self.is_charging = False
            self.is_jumping = True
            power = self.jump_power / 100 * 18 + 10
            if self.skin == SKIN_XIONGDA:
                power *= 1.03
            elif self.skin == SKIN_GODZILLA:
                power *= 1.05
            self.vx = power * math.cos(self.aim_angle) * UI_SCALE
            self.vy = power * math.sin(self.aim_angle) * UI_SCALE
            if self.skin == SKIN_XIONGDA and random.random() < 0.6:
                self._emit_charge_particle()
            self.jump_power = 0
            return True
        return False

    def update_charge(self, mouse_pos):
        if self.is_charging:
            self.jump_power = min(100, self.jump_power + 1.8)
            if mouse_pos is not None:
                dx = mouse_pos[0] - self.x
                dy = mouse_pos[1] - self.y
                self.aim_angle = math.atan2(dy, dx)
                self.aim_angle = max(-math.pi * 0.9, min(-math.pi * 0.1, self.aim_angle))

    def update(self, delta_time):
        self.anim_time += delta_time * 12
        if self.is_jumping:
            self.vy += self.gravity * delta_time * 60
            self.x += self.vx * delta_time * 60
            self.y += self.vy * delta_time * 60
            if self.skin == SKIN_XIONGDA and random.random() < 0.08:
                self._emit_poop_particle()
        else:
            self.y += math.sin(self.anim_time) * 0.2
        self._update_particles(delta_time)

    def _emit_poop_particle(self):
        if len(self.particles) >= PLAYER_PARTICLE_LIMIT:
            return
        size = random.uniform(3, 6)
        vx = random.uniform(-1.0, 1.0)
        vy = random.uniform(0.3, 1.0)
        self.particles.append({'x': self.x, 'y': self.y, 'vx': vx, 'vy': vy,
                               'life': random.randint(20, 40), 'size': size,
                               'color': arcade.color.DARK_BROWN})

    def _emit_charge_particle(self):
        if len(self.particles) >= PLAYER_PARTICLE_LIMIT:
            return
        self.particles.append({'x': self.x, 'y': self.y, 'vx': random.uniform(-0.4, 0.4),
                               'vy': random.uniform(-0.4, 0.7), 'life': random.randint(16, 30),
                               'size': random.uniform(2, 5), 'color': arcade.color.LIGHT_YELLOW})

    def _update_particles(self, delta_time):
        live = []
        for p in self.particles:
            p['x'] += p['vx'] * delta_time * 60
            p['y'] += p['vy'] * delta_time * 60
            p['life'] -= 1
            if p['life'] > 0:
                live.append(p)
        self.particles = live

    def draw(self, camera_x, camera_y):
        screen_x = self.x - camera_x
        screen_y = self.y - camera_y
        self._draw_body(screen_x, screen_y)
        self._draw_particles(camera_x, camera_y)

    def _draw_body(self, screen_x, screen_y):
        if self.skin == SKIN_SPONGEBOB:
            arcade.draw_rectangle_filled(screen_x, screen_y, self.width, self.height, arcade.color.YELLOW)
            arcade.draw_rectangle_filled(screen_x, screen_y + s(18), self.width, s(28), arcade.color.BROWN)
        elif self.skin == SKIN_XIONGDA:
            arcade.draw_circle_filled(screen_x, screen_y, self.width // 2, arcade.color.BROWN_NOSE)
            arcade.draw_circle_filled(screen_x, screen_y + s(12), self.width * 0.8, arcade.color.BROWN)
        elif self.skin == SKIN_ULTRAMAN:
            arcade.draw_rectangle_filled(screen_x, screen_y, self.width * 0.9, self.height, arcade.color.ALLOY_ORANGE)
            arcade.draw_rectangle_filled(screen_x, screen_y + s(10), self.width * 0.5, self.height * 0.25, arcade.color.GRAY)
        elif self.skin == SKIN_KUN:
            arcade.draw_rectangle_filled(screen_x, screen_y, self.width, self.height, arcade.color.BLUE_GRAY)
            arcade.draw_rectangle_filled(screen_x, screen_y + s(20), self.width * 0.8, self.height * 0.2, arcade.color.GOLD)
        elif self.skin == SKIN_GODZILLA:
            arcade.draw_rectangle_filled(screen_x, screen_y, self.width * 1.05, self.height, arcade.color.DARK_GREEN)
            arcade.draw_triangle_filled(screen_x - self.width / 2, screen_y + self.height / 2,
                                        screen_x - self.width / 2 + s(18), screen_y + self.height / 2 + s(20),
                                        screen_x - self.width / 2 + s(8), screen_y + self.height / 2 - s(4), arcade.color.DARK_SLATE_GRAY)
        arcade.draw_circle_filled(screen_x - s(12), screen_y + s(18), s(6), arcade.color.WHITE)
        arcade.draw_circle_filled(screen_x + s(12), screen_y + s(18), s(6), arcade.color.WHITE)
        arcade.draw_circle_filled(screen_x - s(12), screen_y + s(18), s(3), arcade.color.BLACK)
        arcade.draw_circle_filled(screen_x + s(12), screen_y + s(18), s(3), arcade.color.BLACK)
        if self.is_charging:
            arcade.draw_circle_outline(screen_x, screen_y + self.height / 2 + s(8), s(10), arcade.color.ORANGE, border_width=3)

    def _draw_particles(self, camera_x, camera_y):
        for p in self.particles:
            arcade.draw_circle_filled(p['x'] - camera_x, p['y'] - camera_y, p['size'], p['color'])

    def get_feet_pos(self):
        return self.x, self.y - self.height / 2

    def can_use_skill(self):
        return self.skin == SKIN_ULTRAMAN and arcade.get_time() * 1000 - self.last_skill_time >= self.skill_cooldown

    def use_skill(self):
        if self.can_use_skill():
            self.last_skill_time = arcade.get_time() * 1000
            self.vy -= s(6)
            return True
        return False


class JumpGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)
        self.current_state = MENU
        self.current_bg = BG_DEFAULT
        self.current_skin = SKIN_SPONGEBOB
        self.bg_index = 0
        self.skin_index = 0
        self.player = None
        self.platforms = []
        self.camera_x = 0
        self.camera_y = 0
        self.current_platform_idx = 0
        self.game_mode = "endless"
        self.level = 1
        self.level_success = False
        self.pending_level = None
        self.achievement_text = None
        self.achievement_timer = 0
        self.easter_egg_triggered = False
        self.african_hell_mode = False
        self.previous_bg = None
        self.level_buttons = []
        self.menu_buttons = []
        self.skin_buttons = []
        self.bg_buttons = []
        self.skill_button = None
        self.mouse_pos = (0, 0)
        self.mouse_down = False
        self.total_time = 0.0
        self.unlocked_level = 1
        self.last_level_click_idx = None
        self.last_level_click_time = 0.0
        self.auto_level_progress = False
        self.level_success_timestamp = 0.0
        self.fullscreen = False
        self._setup_buttons()
        self.reset_game(self.current_skin, mode="endless")

    def _setup_buttons(self):
        margin = s(18)
        button_w = s(180)
        button_h = s(54)
        center_x = SCREEN_WIDTH // 2 - button_w // 2
        top_y = SCREEN_HEIGHT - s(120)
        self.start_endless_button = UIButton(center_x, top_y, button_w, button_h, "开始无尽", arcade.color.SEA_GREEN,
                                            arcade.color.LIGHT_SEA_GREEN)
        self.start_level_button = UIButton(center_x, top_y - button_h - margin, button_w, button_h, "挑战关卡",
                                           arcade.color.AMAZON, arcade.color.GREEN_YELLOW)
        self.skin_button = UIButton(center_x, top_y - 2 * (button_h + margin), button_w, button_h, "选择皮肤",
                                    arcade.color.ROYAL_BLUE, arcade.color.LIGHT_BLUE)
        self.bg_button = UIButton(center_x, top_y - 3 * (button_h + margin), button_w, button_h, "选择背景",
                                  arcade.color.DARK_BRONZE, arcade.color.BRONZE)
        self.return_button = UIButton(center_x, top_y - 4 * (button_h + margin), button_w, button_h, "返回菜单",
                                      arcade.color.GRAY, arcade.color.LIGHT_GRAY)
        self.skill_button = UIButton(SCREEN_WIDTH - s(180), s(20), s(160), s(48), "奥特曼技能",
                                     arcade.color.BLUE_SAPPHIRE, arcade.color.CORNFLOWER_BLUE)
        self.menu_buttons = [self.start_endless_button, self.start_level_button, self.skin_button, self.bg_button]
        self.bg_buttons = [UIButton(s(60), SCREEN_HEIGHT - s(140), s(140), s(50), "默认", arcade.color.LIGHT_GRAY,
                                   arcade.color.WHITE, arcade.color.BLACK),
                           UIButton(s(240), SCREEN_HEIGHT - s(140), s(140), s(50), "沙滩", arcade.color.LIGHT_GRAY,
                                   arcade.color.WHITE, arcade.color.BLACK),
                           UIButton(s(420), SCREEN_HEIGHT - s(140), s(140), s(50), "竹林", arcade.color.LIGHT_GRAY,
                                   arcade.color.WHITE, arcade.color.BLACK),
                           UIButton(s(600), SCREEN_HEIGHT - s(140), s(140), s(50), "枫林", arcade.color.LIGHT_GRAY,
                                   arcade.color.WHITE, arcade.color.BLACK),
                           UIButton(s(780), SCREEN_HEIGHT - s(140), s(140), s(50), "冰雪", arcade.color.LIGHT_GRAY,
                                   arcade.color.WHITE, arcade.color.BLACK)]
        self.skin_buttons = [UIButton(s(60 + i * 172), SCREEN_HEIGHT - s(140), s(150), s(50), label, arcade.color.LIGHT_GRAY,
                                     arcade.color.WHITE, arcade.color.BLACK) for i, label in
                             enumerate(["海绵宝宝", "熊大", "迪迦", "蔡徐坤", "哥斯拉"])]
        self.level_buttons = [UIButton(s(80 + (i % 5) * 160), SCREEN_HEIGHT - s(220) - (i // 5) * s(90), s(140), s(60),
                                      f"第{i + 1}关", arcade.color.AMBER, arcade.color.LIGHT_AMBER, arcade.color.BLACK)
                              for i in range(10)]

    def reset_game(self, skin, mode="endless", level=1):
        self.current_skin = skin
        self.game_mode = mode
        self.level = level
        self.player = Player(s(80), s(160), skin)
        self.player.score = 0
        self.player.power_points = 0
        self.player.best_score = 0
        self.current_platform_idx = 0
        self.camera_x = 0
        self.camera_y = 0
        self.african_hell_mode = False
        self.previous_bg = None
        self.achievement_text = None
        self.achievement_timer = 0.0
        self.easter_egg_triggered = False
        self.level_success = False
        self.pending_level = None
        self.platforms = []
        start = Platform(s(50), s(140), s(120), s(40), season=SEASON_SUMMER)
        self.platforms.append(start)
        random_state = random.getstate()
        if mode == "level":
            random.seed(level)
        for _ in range(8):
            last = self.platforms[-1]
            self.platforms.append(generate_platform(last))
        random.setstate(random_state)
        return self.player, self.platforms

    def on_draw(self):
        arcade.start_render()
        self.draw_background(self.total_time, self.current_bg)
        if self.current_state == MENU:
            self.draw_menu()
        elif self.current_state == LEVEL_SELECT:
            self.draw_menu()
            self.draw_level_select()
        elif self.current_state == SKIN_SELECT:
            self.draw_menu()
            self.draw_skin_select()
        elif self.current_state == BG_SELECT:
            self.draw_menu()
            self.draw_bg_select()
        elif self.current_state == LEVEL_INTRO:
            self.draw_menu()
            self.draw_level_intro()
        elif self.current_state in (PLAYING, GAME_OVER, LEVEL_SUCCESS, EASTER_EGG):
            self.draw_playing_state()
        if self.achievement_text and arcade.get_time() - self.achievement_timer < 3.5:
            arcade.draw_text(self.achievement_text, SCREEN_WIDTH / 2, SCREEN_HEIGHT - s(40), arcade.color.GOLD,
                             font_size=s(28), anchor_x="center")

    def draw_menu(self):
        arcade.draw_text("跳一跳 Arcade 版", SCREEN_WIDTH / 2, SCREEN_HEIGHT - s(80), arcade.color.WHITE,
                         font_size=s(48), anchor_x="center")
        arcade.draw_text("当前背景：" + self.current_bg, SCREEN_WIDTH / 2, SCREEN_HEIGHT - s(130), arcade.color.LIGHT_GRAY,
                         font_size=s(20), anchor_x="center")
        for btn in self.menu_buttons:
            btn.draw()

    def draw_level_select(self):
        overlay = arcade.make_soft_circle_texture(1, arcade.color.BLACK)
        arcade.draw_rectangle_filled(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, (0, 0, 0, 120))
        arcade.draw_text("请选择一个关卡", SCREEN_WIDTH / 2, SCREEN_HEIGHT - s(100), arcade.color.WHITE,
                         font_size=s(34), anchor_x="center")
        for idx, btn in enumerate(self.level_buttons):
            btn.draw()
            if idx + 1 > self.unlocked_level:
                arcade.draw_text("锁定", btn.x + btn.width / 2, btn.y + btn.height / 2,
                                 arcade.color.RED, font_size=s(16), anchor_x="center", anchor_y="center")
        self.return_button.draw()

    def draw_skin_select(self):
        arcade.draw_text("选择皮肤", SCREEN_WIDTH / 2, SCREEN_HEIGHT - s(100), arcade.color.WHITE,
                         font_size=s(34), anchor_x="center")
        for btn in self.skin_buttons:
            btn.draw()
        self.return_button.draw()

    def draw_bg_select(self):
        arcade.draw_text("选择背景", SCREEN_WIDTH / 2, SCREEN_HEIGHT - s(100), arcade.color.WHITE,
                         font_size=s(34), anchor_x="center")
        for btn in self.bg_buttons:
            btn.draw()
        self.return_button.draw()

    def draw_level_intro(self):
        arcade.draw_rectangle_filled(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH * 0.8, SCREEN_HEIGHT * 0.4,
                                     arcade.color.BLACK + (200,))
        arcade.draw_text(f"第 {self.level} 关 即将开始", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + s(50), arcade.color.GOLD,
                         font_size=s(36), anchor_x="center")
        arcade.draw_text("目标：得分 >= 200", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, arcade.color.WHITE,
                         font_size=s(22), anchor_x="center")
        arcade.draw_text("点击左键或按 空格 开始", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - s(40), arcade.color.LIGHT_GRAY,
                         font_size=s(20), anchor_x="center")

    def draw_playing_state(self):
        camera_x = self.camera_x
        camera_y = self.camera_y
        if self.player:
            for pf in self.platforms:
                pf.draw(camera_x, camera_y,
                        is_target=(pf == self.platforms[self.current_platform_idx + 1] if self.current_platform_idx + 1 < len(self.platforms) else False),
                        hell_mode=self.african_hell_mode)
            self.player.draw(camera_x, camera_y)
            self.draw_aim_line(camera_x, camera_y)
            self.draw_power_bar()
            score_text = f"分数: {self.player.score}"
            arcade.draw_text(score_text, s(20), SCREEN_HEIGHT - s(40), arcade.color.WHITE, font_size=s(24))
            power_text = f"力量: {self.player.power_points}"
            arcade.draw_text(power_text, s(20), SCREEN_HEIGHT - s(70), arcade.color.LIGHT_GOLDENROD_YELLOW,
                             font_size=s(20))
            if self.player.skin == SKIN_ULTRAMAN:
                self.skill_button.draw()
                if self.player.can_use_skill():
                    arcade.draw_text("技能就绪", SCREEN_WIDTH - s(170), SCREEN_HEIGHT - s(40), arcade.color.LIGHT_GREEN,
                                     font_size=s(18))
                else:
                    remaining = int((self.player.skill_cooldown - (arcade.get_time() * 1000 - self.player.last_skill_time)) / 1000)
                    arcade.draw_text(f"冷却: {remaining}s", SCREEN_WIDTH - s(170), SCREEN_HEIGHT - s(40), arcade.color.WHITE,
                                     font_size=s(18))
            arcade.draw_text("ESC 返回菜单", SCREEN_WIDTH - s(180), s(20), arcade.color.LIGHT_GRAY,
                             font_size=s(16))
            if self.african_hell_mode:
                self.draw_lava_overlay(self.total_time)
            if self.current_state == GAME_OVER:
                self.draw_game_over()
            if self.current_state == LEVEL_SUCCESS:
                self.draw_level_success()
            if self.current_state == EASTER_EGG:
                self.draw_easter_egg()

    def draw_aim_line(self, camera_x, camera_y):
        if self.player.is_charging:
            length = s(130)
            x1 = self.player.x - camera_x
            y1 = self.player.y - camera_y
            x2 = x1 + math.cos(self.player.aim_angle) * length
            y2 = y1 + math.sin(self.player.aim_angle) * length
            arcade.draw_line(x1, y1, x2, y2, arcade.color.PINK, s(3))

    def draw_power_bar(self):
        x = SCREEN_WIDTH - s(250)
        y = SCREEN_HEIGHT - s(60)
        arcade.draw_rectangle_filled(x + s(90), y, s(180), s(24), arcade.color.DARK_GRAY)
        fill = self.player.jump_power / 100 if self.player else 0
        arcade.draw_rectangle_filled(x + s(90), y, s(180) * fill, s(20), arcade.color.ORANGE)
        arcade.draw_rectangle_outline(x + s(90), y, s(180), s(24), arcade.color.WHITE, s(2))

    def draw_game_over(self):
        arcade.draw_rectangle_filled(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH * 0.7, SCREEN_HEIGHT * 0.5,
                                     arcade.color.BLACK + (210,))
        arcade.draw_text("游戏结束", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + s(80), arcade.color.RED_ORANGE,
                         font_size=s(42), anchor_x="center")
        arcade.draw_text(f"得分: {self.player.score}", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + s(20), arcade.color.WHITE,
                         font_size=s(24), anchor_x="center")
        arcade.draw_text("点击任意位置返回菜单", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - s(40), arcade.color.LIGHT_GRAY,
                         font_size=s(20), anchor_x="center")

    def draw_level_success(self):
        arcade.draw_rectangle_filled(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH * 0.72, SCREEN_HEIGHT * 0.42,
                                     arcade.color.BLACK + (220,))
        arcade.draw_text("关卡通过！", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + s(60), arcade.color.GOLD,
                         font_size=s(38), anchor_x="center")
        arcade.draw_text("得分达到 200，按 空格 继续下一关", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + s(10), arcade.color.WHITE,
                         font_size=s(20), anchor_x="center")

    def draw_easter_egg(self):
        arcade.draw_rectangle_filled(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH * 0.8, SCREEN_HEIGHT * 0.55,
                                     arcade.color.DARK_SLATE_GRAY + (220,))
        arcade.draw_text("彩蛋触发！", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + s(80), arcade.color.AQUA,
                         font_size=s(42), anchor_x="center")
        arcade.draw_text("你获得了神秘奖励，按 空格 或 点击继续", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + s(10), arcade.color.WHITE,
                         font_size=s(22), anchor_x="center")

    def draw_background(self, time_sec, bg):
        horizon_y = SCREEN_HEIGHT * 0.56
        if bg == BG_DEFAULT:
            for i in range(SCREEN_HEIGHT):
                ratio = i / SCREEN_HEIGHT
                color = (10 + int(ratio * 30), 15 + int(ratio * 40), 40 + int(ratio * 60))
                arcade.draw_lrwh_rectangle_filled(0, i, SCREEN_WIDTH, 1, color)
            for _ in range(100):
                x = random.uniform(0, SCREEN_WIDTH)
                y = random.uniform(horizon_y, SCREEN_HEIGHT)
                size = random.choice([1, 2, 3])
                arcade.draw_circle_filled(x, y, size, arcade.color.LIGHT_GRAY)
            moon_x = SCREEN_WIDTH * 0.78
            moon_y = SCREEN_HEIGHT * 0.75
            arcade.draw_circle_filled(moon_x, moon_y, s(28), arcade.color.LIGHT_YELLOW)
            arcade.draw_circle_filled(moon_x, moon_y, s(22), arcade.color.LIGHT_GOLDENROD_YELLOW)
            arcade.draw_rectangle_filled(0, 0, SCREEN_WIDTH, horizon_y, arcade.color.FOREST_BLUE)
        elif bg == BG_BEACH:
            for i in range(SCREEN_HEIGHT):
                ratio = i / SCREEN_HEIGHT
                color = (135 + int(ratio * 120), 206 + int(ratio * 49), 235 - int(ratio * 135))
                arcade.draw_lrwh_rectangle_filled(0, i, SCREEN_WIDTH, 1, color)
            sun_x = SCREEN_WIDTH * 0.15
            sun_y = SCREEN_HEIGHT * 0.75
            arcade.draw_circle_filled(sun_x, sun_y, s(40), arcade.color.LIGHT_YELLOW)
            arcade.draw_rectangle_filled(0, 0, SCREEN_WIDTH, horizon_y, arcade.color.AIR_SUPERIORITY_BLUE)
            arcade.draw_rectangle_filled(0, 0, SCREEN_WIDTH, s(130), arcade.color.PEACH_PUFF)
        elif bg == BG_BAMBOO:
            for i in range(SCREEN_HEIGHT):
                ratio = i / SCREEN_HEIGHT
                color = (48 + int(ratio * 40), 130 + int(ratio * 70), 95 + int(ratio * 80))
                arcade.draw_lrwh_rectangle_filled(0, i, SCREEN_WIDTH, 1, color)
            ground_y = s(180)
            arcade.draw_rectangle_filled(SCREEN_WIDTH / 2, ground_y / 2, SCREEN_WIDTH, ground_y, arcade.color.DARK_GREEN)
            for i, px in enumerate((0.08, 0.22, 0.34, 0.5, 0.64, 0.78, 0.92)):
                x = SCREEN_WIDTH * px
                height = SCREEN_HEIGHT * 0.4 + (i % 3) * s(12)
                arcade.draw_rectangle_filled(x, ground_y + height / 2, s(12), height, arcade.color.DEEP_JUNGLE_GREEN)
                for j in range(4):
                    leaf_y = ground_y + height * (0.22 + j * 0.16)
                    swing = math.sin(time_sec * 2 + i + j) * s(6)
                    arcade.draw_triangle_filled(x, leaf_y,
                                                x + s(24) + swing, leaf_y - s(12),
                                                x + s(20) + swing, leaf_y + s(6), arcade.color.LIGHT_GREEN)
            for i in range(10):
                sx = SCREEN_WIDTH * (0.08 + i * 0.09)
                shoot_h = s(80 + (i % 3) * 14)
                arcade.draw_triangle_filled(sx, ground_y,
                                            sx + s(10), ground_y,
                                            sx + s(5), ground_y + shoot_h,
                                            arcade.color.PALETURQUOISE)
            for _ in range(60):
                x = random.uniform(0, SCREEN_WIDTH)
                y = random.uniform(ground_y, SCREEN_HEIGHT)
                arcade.draw_line(x, y, x + s(2), y - s(16), arcade.color.LIGHT_CYAN, 1)
        elif bg == BG_MAPLE:
            for i in range(SCREEN_HEIGHT):
                ratio = i / SCREEN_HEIGHT
                color = (40 + int(ratio * 75), 20 + int(ratio * 40), 28 + int(ratio * 55))
                arcade.draw_lrwh_rectangle_filled(0, i, SCREEN_WIDTH, 1, color)
            hill_base = s(340)
            arcade.draw_triangle_filled(0, hill_base, SCREEN_WIDTH * 0.28, SCREEN_HEIGHT * 0.68, SCREEN_WIDTH * 0.46, hill_base,
                                        arcade.color.DARK_BROWN)
            arcade.draw_triangle_filled(SCREEN_WIDTH * 0.24, hill_base - s(20), SCREEN_WIDTH * 0.45, SCREEN_HEIGHT * 0.72,
                                        SCREEN_WIDTH * 0.62, hill_base - s(10), arcade.color.DARK_RUST)
            ground_y = hill_base - s(30)
            arcade.draw_rectangle_filled(SCREEN_WIDTH / 2, ground_y / 2, SCREEN_WIDTH, ground_y, arcade.color.DARK_BROWN)
            tree_x = [s(120), s(260), s(420), s(550), s(720)]
            for x in tree_x:
                trunk_h = s(180)
                arcade.draw_rectangle_filled(x, ground_y + trunk_h / 2, s(14), trunk_h, arcade.color.BROWN)
                for layer in range(4):
                    arcade.draw_circle_filled(x, ground_y + trunk_h - layer * s(30), s(38 - layer * 6), arcade.color.DARK_ORANGE)
            for i in range(40):
                x = random.uniform(0, SCREEN_WIDTH)
                y = random.uniform(ground_y, SCREEN_HEIGHT)
                size = random.uniform(s(3), s(7))
                arcade.draw_circle_filled(x, y, size, arcade.color.ORANGE_RED)
        elif bg == BG_ICE:
            for i in range(SCREEN_HEIGHT):
                ratio = i / SCREEN_HEIGHT
                color = (8 + int(ratio * 28), 18 + int(ratio * 36), 50 + int(ratio * 90))
                arcade.draw_lrwh_rectangle_filled(0, i, SCREEN_WIDTH, 1, color)
            snow_top = s(260)
            arcade.draw_polygon_filled([(0, 0), (0, snow_top), (s(240), snow_top + s(40)),
                                       (s(420), snow_top + s(20)), (s(600), snow_top + s(50)), (SCREEN_WIDTH, snow_top),
                                       (SCREEN_WIDTH, 0)], arcade.color.LIGHT_SKY_BLUE)
            for i in range(60):
                x = random.uniform(0, SCREEN_WIDTH)
                y = random.uniform(snow_top, SCREEN_HEIGHT)
                arcade.draw_circle_filled(x, y, random.uniform(1, 3), arcade.color.WHITE)
            arcade.draw_circle_filled(SCREEN_WIDTH * 0.18, SCREEN_HEIGHT * 0.78, s(28), arcade.color.ALICE_BLUE)
            arcade.draw_circle_filled(SCREEN_WIDTH * 0.18, SCREEN_HEIGHT * 0.78, s(20), arcade.color.WHITE_SMOKE)
        else:
            arcade.draw_rectangle_filled(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, arcade.color.BLACK)

    def draw_lava_overlay(self, time_sec):
        for i in range(12):
            x = (i * s(70) + math.sin(time_sec * 2 + i) * s(10)) % SCREEN_WIDTH
            y = SCREEN_HEIGHT - (time_sec * 120 + i * s(45)) % SCREEN_HEIGHT
            arcade.draw_line(x, y, x, y - s(80), arcade.color.ORANGE_RED, s(6))
            arcade.draw_circle_filled(x, y - s(80), s(6), arcade.color.YELLOW_ORANGE)

    def on_update(self, delta_time):
        self.total_time += delta_time
        if self.current_state == PLAYING:
            self.update_playing(delta_time)
        for btn in self.menu_buttons + self.skin_buttons + self.bg_buttons + [self.return_button, self.skill_button]:
            btn.hovered = btn.contains_point(*self.mouse_pos)

    def update_playing(self, delta_time):
        if self.mouse_down and not self.player.is_jumping:
            self.player.start_charge()
        if self.player.is_charging:
            self.player.update_charge(self.mouse_pos_world())
        self.player.update(delta_time)
        self.camera_x = max(0, self.player.x - SCREEN_WIDTH / 3)
        self.camera_y = max(0, self.player.y - SCREEN_HEIGHT * 2 / 3)
        for pf in self.platforms:
            pf.update(delta_time)
        self.check_collisions()
        if self.game_mode == "level" and self.player.score >= 200:
            self.current_state = LEVEL_SUCCESS
            self.level_success_timestamp = arcade.get_time()
            if self.level == self.unlocked_level and self.unlocked_level < 10:
                self.unlocked_level += 1
        if self.game_mode == "endless":
            while len(self.platforms) <= self.current_platform_idx + 4:
                self.platforms.append(generate_platform(self.platforms[-1]))
            if self.player.y < -s(100):
                self.current_state = GAME_OVER
        else:
            if self.player.y < -s(100):
                self.current_state = LEVEL_SELECT

    def check_collisions(self):
        if not self.player.is_jumping or self.player.vy <= 0:
            return
        foot_x, foot_y = self.player.get_feet_pos()
        for i in range(self.current_platform_idx + 1, len(self.platforms)):
            pf = self.platforms[i]
            if pf.contains_point(foot_x, foot_y, padding=s(18)):
                self.player.y = pf.y + self.player.height / 2
                self.player.is_jumping = False
                self.player.vx = 0
                self.player.vy = 0
                self.player.score += 10 * (i - self.current_platform_idx)
                self.current_platform_idx = i
                if pf.has_african_star:
                    pf.has_african_star = False
                    self.toggle_african_hell()
                    self.achievement_text = "非洲之心触发!"
                    self.achievement_timer = arcade.get_time()
                if pf.movement != "static" and not pf.collected:
                    self.player.power_points += random.randint(12, 28)
                    pf.collected = True
                break

    def toggle_african_hell(self):
        if not self.african_hell_mode:
            self.african_hell_mode = True
            self.previous_bg = self.current_bg
            self.current_bg = BG_MAPLE
        else:
            self.african_hell_mode = False
            self.current_bg = self.previous_bg or BG_DEFAULT
            self.previous_bg = None

    def mouse_pos_world(self):
        return self.mouse_pos[0] + self.camera_x, self.mouse_pos[1] + self.camera_y

    def on_mouse_motion(self, x, y, dx, dy):
        self.mouse_pos = (x, y)

    def on_mouse_press(self, x, y, button, modifiers):
        self.mouse_pos = (x, y)
        if button == arcade.MOUSE_BUTTON_LEFT:
            self.mouse_down = True
            if self.current_state == MENU:
                if self.start_endless_button.contains_point(x, y):
                    self.current_state = PLAYING
                    self.game_mode = "endless"
                    self.level = 1
                    self.reset_game(self.current_skin, mode="endless")
                elif self.start_level_button.contains_point(x, y):
                    self.current_state = LEVEL_SELECT
                elif self.skin_button.contains_point(x, y):
                    self.current_state = SKIN_SELECT
                elif self.bg_button.contains_point(x, y):
                    self.current_state = BG_SELECT
            elif self.current_state == LEVEL_SELECT:
                if self.return_button.contains_point(x, y):
                    self.current_state = MENU
                else:
                    for idx, btn in enumerate(self.level_buttons):
                        if btn.contains_point(x, y) and idx + 1 <= self.unlocked_level:
                            self.level = idx + 1
                            self.current_state = LEVEL_INTRO
                            break
            elif self.current_state == SKIN_SELECT:
                if self.return_button.contains_point(x, y):
                    self.current_state = MENU
                else:
                    for idx, btn in enumerate(self.skin_buttons):
                        if btn.contains_point(x, y):
                            self.current_skin = SKIN_LIST[idx]
                            self.reset_game(self.current_skin, mode=self.game_mode, level=self.level)
            elif self.current_state == BG_SELECT:
                if self.return_button.contains_point(x, y):
                    self.current_state = MENU
                else:
                    bg_map = [BG_DEFAULT, BG_BEACH, BG_BAMBOO, BG_MAPLE, BG_ICE]
                    for idx, btn in enumerate(self.bg_buttons):
                        if btn.contains_point(x, y):
                            self.current_bg = bg_map[idx]
                            self.current_state = MENU
            elif self.current_state == PLAYING:
                if self.player and self.skill_button.contains_point(x, y) and self.player.skin == SKIN_ULTRAMAN:
                    self.player.use_skill()
            elif self.current_state in (GAME_OVER, LEVEL_SUCCESS, EASTER_EGG):
                self.current_state = MENU
        elif button == arcade.MOUSE_BUTTON_RIGHT:
            if self.current_state == PLAYING and self.player.is_charging:
                self.player.is_charging = False

    def on_mouse_release(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if self.current_state == PLAYING and self.player.is_charging:
                self.player.release_jump()
            self.mouse_down = False

    def on_key_press(self, key, modifiers):
        if self.current_state == PLAYING and key == arcade.key.SPACE:
            if self.player.is_charging:
                self.player.release_jump()
            else:
                self.player.start_charge()
        elif self.current_state == LEVEL_INTRO and key in (arcade.key.SPACE, arcade.key.ENTER):
            self.current_state = PLAYING
            self.reset_game(self.current_skin, mode="level", level=self.level)
        elif key == arcade.key.ESCAPE:
            self.current_state = MENU
        elif key == arcade.key.F11:
            self.set_fullscreen(not self.fullscreen)
            if self.fullscreen:
                self.set_size(arcade.get_display_size()[0], arcade.get_display_size()[1])
            else:
                self.set_size(SCREEN_WIDTH, SCREEN_HEIGHT)


def generate_platform(last_platform):
    gap = random.randint(s(160), s(240))
    new_x = last_platform.x + gap
    y_variation = random.randint(-s(40), s(40))
    new_y = max(s(120), min(SCREEN_HEIGHT - s(180), last_platform.y + y_variation))
    width = random.randint(s(90), s(140))
    r = random.random()
    if r < 0.22:
        movement = "vertical"
    elif r < 0.52:
        movement = "horizontal"
    else:
        movement = "static"
    season = random.choice(SEASONS)
    pf = Platform(new_x, new_y, width, s(40), season=season, movement=movement)
    if random.random() < 0.07:
        pf.has_african_star = True
    return pf


def main():
    window = JumpGame()
    arcade.run()


if __name__ == "__main__":
    main()
