# 增强版角色皮肤绘制函数

def _draw_xiongda_enhanced(self, surface):
    """绘制3D熊大皮肤 - 超级增强版"""
    import math
    import pygame

    # 动态时间
    time = pygame.time.get_ticks() * 0.001
    breath = math.sin(time * 2) * 0.02  # 呼吸动画

    # 增强版熊大颜色 - 更丰富的层次
    BEAR_BROWN = (139, 90, 43)
    BEAR_DARK = (100, 60, 30)
    BEAR_LIGHT = (180, 130, 80)
    BEAR_SHADOW = (60, 35, 20)
    BEAR_HIGHLIGHT = (200, 160, 110)
    SHORTS_COLOR = (200, 180, 140)
    SHORTS_DARK = (140, 125, 95)
    SHORTS_LIGHT = (240, 220, 180)
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)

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


def _draw_ultraman_enhanced(self, surface):
    """绘制迪迦奥特曼皮肤 - 超级增强版"""
    import math
    import pygame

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

    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)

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
            color_val = int(180 + alpha * 0.3)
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

        # 装甲线条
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
        ring_color = (255, int(200 + self.jump_power), int(150 + self.jump_power))
        pygame.draw.circle(surface, ring_color,
                         (int(x + w * 0.5), int(y + h * 0.5)), ring_r, 3)
        pygame.draw.circle(surface, (255, 255, 200),
                         (int(x + w * 0.5), int(y + h * 0.5)), ring_r - 6, 2)
