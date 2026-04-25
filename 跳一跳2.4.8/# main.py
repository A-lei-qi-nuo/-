# main.py - 游戏主程序
import pygame
import sys
from pygame.locals import *
import random
import math

# 初始化
pygame.init()
pygame.mixer.init()

# 游戏配置
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
FPS = 60
GROUND_HEIGHT = 500
GRAVITY = 0.8
JUMP_FORCE = -18

# 颜色定义
RED = (255, 50, 50)
BLUE = (50, 100, 255)
GREEN = (50, 255, 100)
YELLOW = (255, 255, 50)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BG_COLOR = (20, 20, 40)
PLATFORM_COLOR = (60, 40, 80)

# 创建窗口
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("死神vs火影 - Python版")
clock = pygame.time.Clock()

# 加载字体
try:
    font_large = pygame.font.SysFont(None, 72)
    font_medium = pygame.font.SysFont(None, 36)
    font_small = pygame.font.SysFont(None, 24)
except:
    font_large = pygame.font.Font(None, 72)
    font_medium = pygame.font.Font(None, 36)
    font_small = pygame.font.Font(None, 24)

class Character:
    """角色基类"""
    def __init__(self, x, y, name, color, controls, is_player1=True):
        self.x = x
        self.y = y
        self.name = name
        self.color = color
        self.controls = controls
        self.is_player1 = is_player1
        
        # 基本属性
        self.width = 60
        self.height = 100
        self.hp = 100
        self.max_hp = 100
        self.mp = 100
        self.max_mp = 100
        self.speed = 5
        self.jump_power = 18
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        
        # 战斗属性
        self.attack_damage = 10
        self.special_damage = 25
        self.attack_range = 80
        self.defending = False
        self.defense_multiplier = 0.5
        
        # 状态
        self.state = "idle"
        self.facing = "right" if is_player1 else "left"
        self.action_cooldown = 0
        self.invincible_frames = 0
        self.hit_stun = 0
        
        # 动画
        self.animation_frame = 0
        self.animation_timer = 0
        
        # 特效
        self.attack_effect = None
        self.attack_effect_timer = 0
        
    def update(self, keys, other_player=None, platforms=[]):
        """更新角色状态"""
        # 更新冷却
        if self.action_cooldown > 0:
            self.action_cooldown -= 1
        if self.invincible_frames > 0:
            self.invincible_frames -= 1
        if self.hit_stun > 0:
            self.hit_stun -= 1
            return
            
        # 更新特效
        if self.attack_effect and self.attack_effect_timer > 0:
            self.attack_effect_timer -= 1
            if self.attack_effect_timer == 0:
                self.attack_effect = None
        
        # 重力
        self.vel_y += GRAVITY
        
        # 检查是否在地面
        self.on_ground = False
        if self.y + self.height >= GROUND_HEIGHT:
            self.y = GROUND_HEIGHT - self.height
            self.vel_y = 0
            self.on_ground = True
            
        # 平台碰撞检测
        for platform in platforms:
            if (self.x + self.width > platform[0] and 
                self.x < platform[0] + platform[2] and
                self.y + self.height > platform[1] and
                self.y + self.height < platform[1] + 20 and
                self.vel_y > 0):
                self.y = platform[1] - self.height
                self.vel_y = 0
                self.on_ground = True
        
        # 重置水平速度
        self.vel_x = 0
        
        # 处理输入
        if keys[self.controls["left"]]:
            self.vel_x = -self.speed
            self.facing = "left"
            self.state = "running"
        elif keys[self.controls["right"]]:
            self.vel_x = self.speed
            self.facing = "right"
            self.state = "running"
        else:
            self.state = "idle"
            
        if keys[self.controls["up"]] and self.on_ground:
            self.vel_y = -self.jump_power
            self.state = "jumping"
            
        if keys[self.controls["attack"]] and self.action_cooldown == 0:
            self.attack()
            
        if keys[self.controls["special"]] and self.action_cooldown == 0 and self.mp >= 30:
            self.special_attack()
            
        if keys[self.controls["defend"]]:
            self.defending = True
            self.state = "defending"
        else:
            self.defending = False
            
        if keys[self.controls["ultimate"]] and self.action_cooldown == 0 and self.mp >= 50:
            self.ultimate_attack()
        
        # 更新位置
        self.x += self.vel_x
        self.y += self.vel_y
        
        # 边界检查
        if self.x < 0:
            self.x = 0
        if self.x + self.width > SCREEN_WIDTH:
            self.x = SCREEN_WIDTH - self.width
        if self.y < 0:
            self.y = 0
            self.vel_y = 0
            
        # 能量恢复
        if self.mp < self.max_mp:
            self.mp += 0.1
            
        # 动画更新
        self.animation_timer += 1
        if self.animation_timer > 5:
            self.animation_frame = (self.animation_frame + 1) % 4
            self.animation_timer = 0
            
    def attack(self):
        """普通攻击"""
        self.state = "attacking"
        self.action_cooldown = 20
        self.attack_effect = ("normal", 10)
        self.attack_effect_timer = 15
        
    def special_attack(self):
        """特殊攻击"""
        self.state = "special"
        self.action_cooldown = 40
        self.mp -= 30
        self.attack_effect = ("special", 25)
        self.attack_effect_timer = 20
        
    def ultimate_attack(self):
        """必杀技"""
        self.state = "ultimate"
        self.action_cooldown = 60
        self.mp -= 50
        self.attack_effect = ("ultimate", 40)
        self.attack_effect_timer = 30
        
    def take_damage(self, damage, attacker):
        """受到伤害"""
        if self.invincible_frames > 0 or self.hit_stun > 0:
            return False
            
        # 防御减伤
        if self.defending:
            damage = int(damage * self.defense_multiplier)
            self.state = "blocking"
            
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
            
        # 击退效果
        knockback = 10
        if attacker.x < self.x:
            self.vel_x = knockback
        else:
            self.vel_x = -knockback
        self.vel_y = -5
        
        # 无敌帧和硬直
        self.invincible_frames = 20
        self.hit_stun = 15
        self.state = "hit"
        
        return True
        
    def check_attack_hit(self, other):
        """检查攻击是否命中"""
        if not self.attack_effect or other == self:
            return False
            
        # 计算攻击方向
        attack_dir = 1 if self.facing == "right" else -1
        attack_x = self.x + (self.width if attack_dir == 1 else -50)
        
        # 计算攻击范围
        attack_rect = pygame.Rect(
            attack_x,
            self.y + self.height//2 - 20,
            100 if self.attack_effect[0] == "ultimate" else 80,
            40
        )
        
        # 目标矩形
        target_rect = pygame.Rect(other.x, other.y, other.width, other.height)
        
        # 碰撞检测
        if attack_rect.colliderect(target_rect):
            return True
        return False
        
    def draw(self, surface):
        """绘制角色"""
        # 绘制角色身体
        char_color = self.color
        if self.invincible_frames > 0 and self.invincible_frames % 4 < 2:
            char_color = WHITE  # 受伤闪烁
            
        pygame.draw.rect(surface, char_color, 
                         (self.x, self.y, self.width, self.height), 0, 10)
        
        # 绘制面部方向指示
        face_x = self.x + (self.width - 20) if self.facing == "right" else self.x
        pygame.draw.circle(surface, BLACK, (int(face_x), int(self.y + 30)), 8)
        
        # 绘制攻击特效
        if self.attack_effect:
            effect_type, damage = self.attack_effect
            effect_color = YELLOW if effect_type == "normal" else RED
            effect_color = GREEN if effect_type == "special" else effect_color
            effect_color = (255, 0, 255) if effect_type == "ultimate" else effect_color
            
            # 特效位置
            effect_x = self.x + (self.width if self.facing == "right" else -60)
            effect_y = self.y + self.height//2
            
            # 绘制特效
            effect_size = 40 if effect_type == "ultimate" else 30
            pygame.draw.circle(surface, effect_color, 
                              (int(effect_x), int(effect_y)), effect_size, 3)
            
            # 特效文字
            effect_text = font_small.render(effect_type.upper(), True, effect_color)
            surface.blit(effect_text, (effect_x - 20, effect_y - 40))
            
        # 绘制角色名称
        name_text = font_small.render(self.name, True, WHITE)
        surface.blit(name_text, (self.x + self.width//2 - name_text.get_width()//2, 
                                self.y - 25))
        
    def draw_health_bar(self, surface, x, y, width, height):
        """绘制血条"""
        # 血条背景
        pygame.draw.rect(surface, (100, 0, 0), (x, y, width, height))
        # 当前血量
        health_width = (self.hp / self.max_hp) * width
        pygame.draw.rect(surface, (0, 200, 0), (x, y, health_width, height))
        # 边框
        pygame.draw.rect(surface, WHITE, (x, y, width, height), 2)
        # 血量文字
        hp_text = font_small.render(f"{int(self.hp)}/{self.max_hp}", True, WHITE)
        surface.blit(hp_text, (x + width//2 - hp_text.get_width()//2, y + 2))
        
    def draw_mp_bar(self, surface, x, y, width, height):
        """绘制能量条"""
        # 能量条背景
        pygame.draw.rect(surface, (20, 20, 60), (x, y, width, height))
        # 当前能量
        mp_width = (self.mp / self.max_mp) * width
        pygame.draw.rect(surface, (100, 150, 255), (x, y, mp_width, height))
        # 边框
        pygame.draw.rect(surface, WHITE, (x, y, width, height), 2)
        # 能量文字
        mp_text = font_small.render(f"MP: {int(self.mp)}", True, WHITE)
        surface.blit(mp_text, (x + width//2 - mp_text.get_width()//2, y + 2))

class Particle:
    """粒子特效"""
    def __init__(self, x, y, color, velocity, size=5, decay=0.95):
        self.x = x
        self.y = y
        self.color = color
        self.vx, self.vy = velocity
        self.size = size
        self.decay = decay
        self.life = 255
        
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vx *= self.decay
        self.vy *= self.decay
        self.life -= 5
        
    def draw(self, surface):
        alpha = max(0, min(255, self.life))
        color_with_alpha = (*self.color, alpha)
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)
        
    def is_dead(self):
        return self.life <= 0

class Game:
    """游戏主类"""
    def __init__(self):
        self.screen = screen
        self.clock = clock
        self.running = True
        self.game_state = "menu"  # menu, playing, gameover
        self.winner = None
        self.timer = 99 * FPS  # 99秒倒计时
        
        # 创建角色
        player1_controls = {
            "left": K_a,
            "right": K_d,
            "up": K_w,
            "attack": K_j,
            "special": K_k,
            "defend": K_l,
            "ultimate": K_u
        }
        
        player2_controls = {
            "left": K_LEFT,
            "right": K_RIGHT,
            "up": K_UP,
            "attack": K_KP1,
            "special": K_KP2,
            "defend": K_KP3,
            "ultimate": K_KP0
        }
        
        self.player1 = Character(200, 300, "鸣人", (255, 165, 0), player1_controls, True)
        self.player2 = Character(700, 300, "一护", (75, 0, 130), player2_controls, False)
        
        # 平台
        self.platforms = [
            (200, 400, 200, 20),  # 左平台
            (600, 400, 200, 20),  # 右平台
            (400, 300, 200, 20),  # 中平台
        ]
        
        # 粒子效果
        self.particles = []
        
        # 战斗记录
        self.combo_count = 0
        self.last_hit_time = 0
        
    def create_particles(self, x, y, count=10, color=(255, 255, 0)):
        """创建粒子效果"""
        for _ in range(count):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(1, 5)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            self.particles.append(Particle(x, y, color, (vx, vy), 
                                          random.randint(2, 6)))
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    self.running = False
                elif event.key == K_RETURN:
                    if self.game_state == "menu":
                        self.game_state = "playing"
                    elif self.game_state == "gameover":
                        self.reset_game()
                elif event.key == K_r and self.game_state == "playing":
                    self.reset_game()
    
    def update(self):
        """更新游戏状态"""
        if self.game_state != "playing":
            return
            
        keys = pygame.key.get_pressed()
        
        # 更新角色
        self.player1.update(keys, self.player2, self.platforms)
        self.player2.update(keys, self.player1, self.platforms)
        
        # 检查攻击碰撞
        if self.player1.attack_effect and self.player1.check_attack_hit(self.player2):
            if self.player2.take_damage(self.player1.attack_effect[1], self.player1):
                self.create_particles(self.player2.x + self.player2.width//2, 
                                     self.player2.y + self.player2.height//2,
                                     color=self.player1.color)
                self.combo_count += 1
                self.last_hit_time = pygame.time.get_ticks()
                
        if self.player2.attack_effect and self.player2.check_attack_hit(self.player1):
            if self.player1.take_damage(self.player2.attack_effect[1], self.player2):
                self.create_particles(self.player1.x + self.player1.width//2, 
                                     self.player1.y + self.player1.height//2,
                                     color=self.player2.color)
                self.combo_count += 1
                self.last_hit_time = pygame.time.get_ticks()
        
        # 更新粒子
        for particle in self.particles[:]:
            particle.update()
            if particle.is_dead():
                self.particles.remove(particle)
                
        # 更新计时器
        if self.timer > 0:
            self.timer -= 1
            
        # 检查连击重置
        current_time = pygame.time.get_ticks()
        if current_time - self.last_hit_time > 2000:  # 2秒内无命中重置连击
            self.combo_count = 0
            
        # 检查游戏结束
        if self.player1.hp <= 0:
            self.game_state = "gameover"
            self.winner = self.player2
        elif self.player2.hp <= 0:
            self.game_state = "gameover"
            self.winner = self.player1
        elif self.timer <= 0:
            self.game_state = "gameover"
            self.winner = self.player1 if self.player1.hp > self.player2.hp else self.player2
            if self.player1.hp == self.player2.hp:
                self.winner = None
    
    def draw(self):
        """绘制游戏"""
        self.screen.fill(BG_COLOR)
        
        # 绘制背景
        pygame.draw.rect(self.screen, (30, 30, 60), (0, GROUND_HEIGHT, SCREEN_WIDTH, 100))
        
        # 绘制地面
        pygame.draw.rect(self.screen, (40, 100, 40), (0, GROUND_HEIGHT, SCREEN_WIDTH, SCREEN_HEIGHT - GROUND_HEIGHT))
        
        # 绘制平台
        for platform in self.platforms:
            pygame.draw.rect(self.screen, PLATFORM_COLOR, platform, 0, 5)
            pygame.draw.rect(self.screen, (100, 80, 120), platform, 3, 5)
        
        # 绘制粒子
        for particle in self.particles:
            particle.draw(self.screen)
        
        # 绘制角色
        self.player1.draw(self.screen)
        self.player2.draw(self.screen)
        
        # 绘制血条和能量条
        bar_width = 300
        bar_height = 25
        
        # 玩家1血条
        self.player1.draw_health_bar(self.screen, 20, 20, bar_width, bar_height)
        self.player1.draw_mp_bar(self.screen, 20, 50, bar_width, bar_height//2)
        
        # 玩家2血条
        self.player2.draw_health_bar(self.screen, SCREEN_WIDTH - bar_width - 20, 20, bar_width, bar_height)
        self.player2.draw_mp_bar(self.screen, SCREEN_WIDTH - bar_width - 20, 50, bar_width, bar_height//2)
        
        # 绘制连击
        if self.combo_count > 1:
            combo_text = font_large.render(f"{self.combo_count} HIT COMBO!", True, YELLOW)
            self.screen.blit(combo_text, (SCREEN_WIDTH//2 - combo_text.get_width()//2, 100))
        
        # 绘制计时器
        time_seconds = self.timer // FPS
        time_text = font_medium.render(f"TIME: {time_seconds}", True, WHITE)
        self.screen.blit(time_text, (SCREEN_WIDTH//2 - time_text.get_width()//2, 20))
        
        # 绘制控制提示
        controls_text = font_small.render("P1: WASD移动, J攻击, K特殊, L防御, U必杀", True, WHITE)
        self.screen.blit(controls_text, (SCREEN_WIDTH//2 - controls_text.get_width()//2, SCREEN_HEIGHT - 60))
        
        controls_text2 = font_small.render("P2: 方向键移动, 小键盘1攻击, 2特殊, 3防御, 0必杀", True, WHITE)
        self.screen.blit(controls_text2, (SCREEN_WIDTH//2 - controls_text2.get_width()//2, SCREEN_HEIGHT - 30))
        
        # 绘制菜单或游戏结束画面
        if self.game_state == "menu":
            self.draw_menu()
        elif self.game_state == "gameover":
            self.draw_game_over()
    
    def draw_menu(self):
        """绘制菜单"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        # 标题
        title_text = font_large.render("死神 vs 火影", True, YELLOW)
        self.screen.blit(title_text, (SCREEN_WIDTH//2 - title_text.get_width()//2, 100))
        
        # 副标题
        subtitle_text = font_medium.render("Python格斗游戏", True, WHITE)
        self.screen.blit(subtitle_text, (SCREEN_WIDTH//2 - subtitle_text.get_width()//2, 180))
        
        # 角色展示
        pygame.draw.rect(self.screen, self.player1.color, (SCREEN_WIDTH//2 - 200, 250, 100, 150), 0, 10)
        pygame.draw.rect(self.screen, self.player2.color, (SCREEN_WIDTH//2 + 100, 250, 100, 150), 0, 10)
        
        p1_name = font_medium.render(self.player1.name, True, WHITE)
        p2_name = font_medium.render(self.player2.name, True, WHITE)
        self.screen.blit(p1_name, (SCREEN_WIDTH//2 - 200 + 50 - p1_name.get_width()//2, 410))
        self.screen.blit(p2_name, (SCREEN_WIDTH//2 + 100 + 50 - p2_name.get_width()//2, 410))
        
        # 开始提示
        start_text = font_medium.render("按 ENTER 开始游戏", True, GREEN)
        self.screen.blit(start_text, (SCREEN_WIDTH//2 - start_text.get_width()//2, 500))
        
        # 控制说明
        controls = [
            "玩家1控制:",
            "W/A/S/D - 移动",
            "J - 普通攻击",
            "K - 特殊攻击 (消耗30MP)",
            "L - 防御",
            "U - 必杀技 (消耗50MP)",
            "",
            "玩家2控制:",
            "方向键 - 移动",
            "小键盘1 - 普通攻击",
            "小键盘2 - 特殊攻击",
            "小键盘3 - 防御",
            "小键盘0 - 必杀技"
        ]
        
        for i, line in enumerate(controls):
            control_text = font_small.render(line, True, WHITE)
            x_pos = 50 if i < 7 else SCREEN_WIDTH - 250
            y_pos = 450 + (i % 7) * 25
            self.screen.blit(control_text, (x_pos, y_pos))
    
    def draw_game_over(self):
        """绘制游戏结束画面"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        if self.winner:
            win_text = font_large.render(f"{self.winner.name} 获胜!", True, YELLOW)
        else:
            win_text = font_large.render("平局!", True, WHITE)
        
        self.screen.blit(win_text, (SCREEN_WIDTH//2 - win_text.get_width()//2, 150))
        
        # 显示血量
        p1_hp_text = font_medium.render(f"{self.player1.name}: {int(self.player1.hp)} HP", True, self.player1.color)
        p2_hp_text = font_medium.render(f"{self.player2.name}: {int(self.player2.hp)} HP", True, self.player2.color)
        
        self.screen.blit(p1_hp_text, (SCREEN_WIDTH//2 - 200, 250))
        self.screen.blit(p2_hp_text, (SCREEN_WIDTH//2 + 50, 250))
        
        # 选项
        restart_text = font_medium.render("按 ENTER 重新开始", True, GREEN)
        quit_text = font_medium.render("按 ESC 退出游戏", True, RED)
        
        self.screen.blit(restart_text, (SCREEN_WIDTH//2 - restart_text.get_width()//2, 350))
        self.screen.blit(quit_text, (SCREEN_WIDTH//2 - quit_text.get_width()//2, 400))
        
        # 统计信息
        if self.combo_count > 0:
            combo_text = font_medium.render(f"最大连击: {self.combo_count}", True, YELLOW)
            self.screen.blit(combo_text, (SCREEN_WIDTH//2 - combo_text.get_width()//2, 450))
    
    def reset_game(self):
        """重置游戏"""
        self.player1 = Character(200, 300, "鸣人", (255, 165, 0), 
                                self.player1.controls, True)
        self.player2 = Character(700, 300, "一护", (75, 0, 130), 
                                self.player2.controls, False)
        self.game_state = "playing"
        self.timer = 99 * FPS
        self.winner = None
        self.combo_count = 0
        self.particles = []
    
    def run(self):
        """运行游戏主循环"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            
            pygame.display.flip()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()
# 游戏配置参数
GAME_CONFIG = {
    "screen_width": 1000,
    "screen_height": 600,
    "fps": 60,
    "gravity": 0.8,
    "jump_force": 18,
    
    "character_base_speed": 5,
    "character_base_hp": 100,
    "character_base_mp": 100,
    
    "attack_normal_damage": 10,
    "attack_special_damage": 25,
    "attack_ultimate_damage": 40,
    
    "special_mp_cost": 30,
    "ultimate_mp_cost": 50,
    
    "game_time": 99,  # 秒
}
# 启动游戏
if __name__ == "__main__":
    print("游戏启动中...")
    print("玩家1控制: WASD移动, J攻击, K特殊攻击, L防御, U必杀技")
    print("玩家2控制: 方向键移动, 小键盘1攻击, 2特殊攻击, 3防御, 0必杀技")
    print("按R键重置游戏，ESC键退出")
    
    game = Game()
    game.run()