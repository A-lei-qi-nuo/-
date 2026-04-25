import concurrent.futures
import math
import pygame

from . import config
from .platforms import MovingPlatform


def _make_target_info(target):
    return {
        'x': float(getattr(target, 'x', 0.0)),
        'y': float(getattr(target, 'y', 0.0)),
        'width': float(getattr(target, 'width', 0.0)),
        'is_moving': getattr(target.__class__, '__name__', '') == 'MovingPlatform',
        'start_x': float(getattr(target, 'start_x', getattr(target, 'x', 0.0))),
        'move_range': float(getattr(target, 'move_range', 0.0)),
        'speed': float(getattr(target, 'speed', 0.0)),
        'direction': int(getattr(target, 'direction', 1)),
    }


def _cpu_simulate_jump(start_x, start_y, vx, vy, target_info, force_static=False, delay_steps=0, gravity=0.42, ui_scale=1.0):
    x = float(start_x)
    y = float(start_y)
    target_y = float(target_info.get('y', 0.0))

    if target_info.get('is_moving', False) and not force_static:
        t_x = float(target_info.get('x', 0.0))
        t_dir = int(target_info.get('direction', 1))
        t_start_x = float(target_info.get('start_x', getattr(target_info, 'x', 0.0)))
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
    return concurrent.futures.ProcessPoolExecutor(max_workers=config.CPU_WORKERS)


class AIController:
    def __init__(self):
        self.enabled = False
        self.is_charging = False
        self.charge_start_time = 0
        self.target_charge_end = 0
        self.debug_info = ''
        self.gravity = 0.42 * config.UI_SCALE
        self.dynamic_sensitivity = 1.0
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
        if config.GPU_RENDERING and config.torch is not None:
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

        if delay_steps and isinstance(target, MovingPlatform) and not force_static:
            for _ in range(delay_steps):
                t_x += t_speed * t_dir
                if t_x > t_start_x + t_range:
                    t_x = t_start_x + t_range
                    t_dir = -1
                elif t_x < t_start_x - t_range:
                    t_x = t_start_x - t_range
                    t_dir = 1

        steps = 0
        for _ in range(500):
            steps += 1
            vy += self.gravity
            x += vx
            y += vy
            if not force_static and isinstance(target, MovingPlatform):
                t_x += t_speed * t_dir
                if t_x > t_start_x + t_range:
                    t_x = t_start_x + t_range
                    t_dir = -1
                elif t_x < t_start_x - t_range:
                    t_x = t_start_x - t_range
                    t_dir = 1
            if vy > 0 and y >= target_y:
                target_center = t_x + target.width / 2
                return x, target_center, steps

        return x, t_x + target.width / 2, steps

    def _simulate_jump_gpu(self, start_x, start_y, vx, vy, target, force_static=False, delay_steps=0):
        if config.torch is None or not getattr(config.torch, 'cuda', None) or not config.torch.cuda.is_available():
            return self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static, delay_steps)
        try:
            device = config.GPU_DEVICE if config.GPU_DEVICE is not None else config.torch.device('cuda')
            n_max = 500
            n = config.torch.arange(1, n_max + 1, device=device, dtype=config.torch.float32)
            vy0 = config.torch.tensor(float(vy), device=device, dtype=config.torch.float32)
            vx_t = config.torch.tensor(float(vx), device=device, dtype=config.torch.float32)
            start_x_t = config.torch.tensor(float(start_x), device=device, dtype=config.torch.float32)
            start_y_t = config.torch.tensor(float(start_y), device=device, dtype=config.torch.float32)
            g_t = config.torch.tensor(float(self.gravity), device=device, dtype=config.torch.float32)
            vy_n = vy0 + n * g_t
            y_n = start_y_t + n * vy0 + g_t * n * (n + 1) / 2.0
            x_n = start_x_t + n * vx_t
            target_y = config.torch.tensor(float(target.y), device=device, dtype=config.torch.float32)
            cond = (vy_n > 0) & (y_n >= target_y)
            idx = config.torch.nonzero(cond, as_tuple=False)
            if idx.numel() == 0:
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
        if config.torch is None or not getattr(config.torch, 'cuda', None) or not config.torch.cuda.is_available() or not config.USE_GPU:
            out_x = []
            out_steps = []
            for vx, vy in zip(vx_list, vy_list):
                lx, pc, st = self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static=True)
                out_x.append(lx)
                out_steps.append(st)
            pc_val = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
            return out_x, [pc_val] * len(out_x), out_steps

        try:
            device = config.GPU_DEVICE if config.GPU_DEVICE is not None else config.torch.device('cuda')
            g = float(self.gravity)
            M = len(vx_list)
            vx_t = config.torch.tensor(vx_list, device=device, dtype=config.torch.float32)
            vy_t = config.torch.tensor(vy_list, device=device, dtype=config.torch.float32)
            start_x_t = config.torch.full((M,), float(start_x), device=device, dtype=config.torch.float32)
            start_y_t = config.torch.full((M,), float(start_y), device=device, dtype=config.torch.float32)
            g_t = config.torch.tensor(g, device=device, dtype=config.torch.float32)
            n = config.torch.arange(1, n_max + 1, device=device, dtype=config.torch.float32).unsqueeze(0)
            vy_n = vy_t.unsqueeze(1) + n * g_t
            y_n = start_y_t.unsqueeze(1) + n * vy_t.unsqueeze(1) + g_t * n * (n + 1) / 2.0
            x_n = start_x_t.unsqueeze(1) + n * vx_t.unsqueeze(1)
            target_y = float(getattr(target, 'y', 0))
            cond = (vy_n > 0) & (y_n >= target_y)
            any_hit = cond.any(dim=1)
            first_idx = config.torch.where(any_hit, cond.float().argmax(dim=1).to(config.torch.long), config.torch.full((M,), n_max - 1, device=device, dtype=config.torch.long))
            steps = (first_idx + 1).to(config.torch.int32)
            land_x = (start_x_t + steps.to(config.torch.float32) * vx_t).to('cpu').numpy().tolist()
            steps_list = steps.to('cpu').numpy().astype(int).tolist()
            pred_center = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
            return land_x, [pred_center] * M, steps_list
        except Exception:
            out_x = []
            out_steps = []
            for vx, vy in zip(vx_list, vy_list):
                lx, pc, st = self._simulate_jump_cpu(start_x, start_y, vx, vy, target, force_static=True)
                out_x.append(lx)
                out_steps.append(st)
            pc_val = float(getattr(target, 'x', 0) + getattr(target, 'width', 0) / 2.0)
            return out_x, [pc_val] * len(out_x), out_steps

    def _predict_target_center_steps(self, target, steps, force_static=False):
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
        try:
            start_x = float(player.x)
            start_y = float(player.y)
            g = float(self.gravity)
            best = (None, None, float('inf'), None, None)
            min_angle = -math.pi * 0.85
            max_angle = -math.pi * 0.15
            max_delay = min(120, max_n * 2)
            for n in range(min_n, max_n + 1):
                for D in range(0, max_delay + 1):
                    pred_center = self._predict_target_center_steps(target, D + n, force_static=force_static)
                    release_start_x = start_x + start_platform_speed * D
                    vx_req = (pred_center - release_start_x) / float(n)
                    vy_req = (float(target.y) - start_y - g * n * (n + 1) / 2.0) / float(n)
                    ideal_power = math.hypot(vx_req / config.UI_SCALE, vy_req / config.UI_SCALE)
                    power_from_D = 10.0 + float(D) / 4.0
                    if power_from_D < 10.0 - 1e-9 or power_from_D > 28.0 + 1e-9:
                        continue
                    if ideal_power <= 0 or math.isnan(ideal_power):
                        continue
                    angle = math.atan2(vy_req, vx_req)
                    if not (min_angle - 1e-9 <= angle <= max_angle + 1e-9):
                        continue
                    if vy_req + g * n <= 0:
                        continue
                    sim_vx = power_from_D * math.cos(angle) * config.UI_SCALE
                    sim_vy = power_from_D * math.sin(angle) * config.UI_SCALE
                    land_x, pred_center_after, steps_sim = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=force_static, delay_steps=D)
                    err = abs(land_x - pred_center_after)
                    if err < best[2]:
                        best = (power_from_D, angle, err, n, D)
                        if err <= 1e-9:
                            return best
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
                            power2_from_D * math.cos(angle2) * config.UI_SCALE,
                            power2_from_D * math.sin(angle2) * config.UI_SCALE,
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
                try:
                    bp, ba, berr, bn, bD = best
                    if bp is not None:
                        if bD is None:
                            bD = 0
                        if ba is None:
                            ba = 0.0
                        release_start_x = start_x + start_platform_speed * float(bD)
                        for _t in range(12):
                            sim_vx = bp * math.cos(ba) * config.UI_SCALE
                            sim_vy = bp * math.sin(ba) * config.UI_SCALE
                            step_delay = int(bD) if bD is not None else 0
                            land_x, pred_center_after, steps_sim = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=force_static, delay_steps=step_delay)
                            delta = pred_center_after - land_x
                            if abs(delta) <= 1e-9:
                                return (bp, ba, abs(delta), bn, bD)
                            eps = 1e-4
                            sim_vx2 = bp * math.cos(ba + eps) * config.UI_SCALE
                            sim_vy2 = bp * math.sin(ba + eps) * config.UI_SCALE
                            land_x2, _, _ = self.simulate_jump(release_start_x, start_y, sim_vx2, sim_vy2, target, force_static=force_static, delay_steps=step_delay)
                            deriv = (land_x2 - land_x) / eps
                            if abs(deriv) < 1e-9:
                                break
                            ba += delta / deriv
                            ba = max(min_angle, min(max_angle, ba))
                        sim_vx = bp * math.cos(ba) * config.UI_SCALE
                        sim_vy = bp * math.sin(ba) * config.UI_SCALE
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
        best_power = None
        best_angle = None
        best_error = float('inf')
        min_angle = -math.pi * 0.85
        max_angle = -math.pi * 0.15
        angle_steps = 9
        power_values = [10 + i for i in range(0, 19)]
        start_x = float(player.x)
        start_y = float(player.y)
        if config.USE_GPU and config.GPU_BACKEND == 'torch' and not isinstance(target, MovingPlatform):
            angles = []
            powers = []
            for ai in range(angle_steps):
                angle = min_angle + (max_angle - min_angle) * (ai / max(1, angle_steps - 1))
                for power in power_values:
                    angles.append(angle)
                    powers.append(power)
            vx_list = [p * math.cos(a) * config.UI_SCALE for (a, p) in zip(angles, powers)]
            vy_list = [p * math.sin(a) * config.UI_SCALE for (a, p) in zip(angles, powers)]
            land_x_list, pred_centers, steps_list = self._simulate_jump_batch_gpu(start_x, start_y, vx_list, vy_list, target)
            errors = [abs(lx - pred_centers[i]) for i, lx in enumerate(land_x_list)]
            if errors:
                idx = int(min(range(len(errors)), key=lambda k: errors[k]))
                best_error = errors[idx]
                best_power = powers[idx]
                best_angle = angles[idx]
                if best_error < max(4, target.width * 0.15):
                    return best_power, best_angle, best_error
        for ai in range(angle_steps):
            angle = min_angle + (max_angle - min_angle) * (ai / max(1, angle_steps - 1))
            for power in power_values:
                sim_vx = power * math.cos(angle) * config.UI_SCALE
                sim_vy = power * math.sin(angle) * config.UI_SCALE
                land_x, predicted_center, _ = self.simulate_jump(start_x, start_y, sim_vx, sim_vy, target)
                error = abs(land_x - predicted_center)
                if error < best_error:
                    best_error = error
                    best_power = power
                    best_angle = angle
                    if best_error < max(4, target.width * 0.15):
                        return best_power, best_angle, best_error
        return best_power, best_angle, best_error

    def find_best_static_jump(self, player, target, start_platform_speed=0.0):
        return self._search_best_jump(player, target, force_static=True, start_platform_speed=start_platform_speed)

    def find_best_moving_jump(self, player, target, start_platform_speed=0.0):
        return self._search_best_jump(player, target, force_static=False, start_platform_speed=start_platform_speed)

    def _search_best_jump(self, player, target, force_static=True, start_platform_speed=0.0):
        try:
            best_power = None
            best_angle = None
            best_error = float('inf')
            min_angle = -math.pi * 0.85
            max_angle = -math.pi * 0.15
            angle_steps = 13
            start_x = player.x
            start_y = player.y
            try:
                analytic = self._analytic_solve(player, target, start_platform_speed=start_platform_speed, force_static=force_static)
                if analytic and analytic[0] is not None:
                    return analytic[0], analytic[1], analytic[2]
            except Exception:
                pass
            for ai in range(angle_steps):
                angle = min_angle + (max_angle - min_angle) * (ai / max(1, angle_steps - 1))
                cos_a = math.cos(angle)
                if abs(cos_a) < 0.02:
                    continue
                if not force_static and isinstance(target, MovingPlatform):
                    power_grid = [10.0 + i * 0.5 for i in range(0, 37)]
                    allowed_base = max(4, target.width * 0.12) + int(target.speed * self.dynamic_sensitivity * 2)
                    if config.USE_CPU_PARALLEL:
                        args = []
                        target_info = _make_target_info(target)
                        for power in power_grid:
                            args.append((start_x, start_y, power, angle, target_info, start_platform_speed, config.UI_SCALE, float(self.gravity), True))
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
                                best_power = None
                                best_angle = None
                                best_error = float('inf')
                    if best_power is None:
                        for power in power_grid:
                            jump_power = (power - 10.0) * 100.0 / 18.0
                            charge_ms = jump_power * 12.0
                            delay_steps = int(charge_ms * 60.0 / 1000.0 + 0.5)
                            release_start_x = start_x + start_platform_speed * delay_steps
                            sim_vx = power * cos_a * config.UI_SCALE
                            sim_vy = power * math.sin(angle) * config.UI_SCALE
                            land_x, predicted_center, steps = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=False, delay_steps=delay_steps)
                            error = abs(land_x - predicted_center)
                            if error < best_error:
                                best_error = error
                                best_power = power
                                best_angle = angle
                                if best_error <= allowed_base:
                                    return best_power, best_angle, best_error
                    if best_power is not None:
                        low = max(10.0, best_power - 1.0)
                        high = min(28.0, best_power + 1.0)
                        for _ in range(10):
                            mid = (low + high) / 2.0
                            jump_power = (mid - 10.0) * 100.0 / 18.0
                            charge_ms = jump_power * 12.0
                            delay_steps = int(charge_ms * 60.0 / 1000.0 + 0.5)
                            release_start_x = start_x + start_platform_speed * delay_steps
                            sim_vx = mid * cos_a * config.UI_SCALE
                            sim_vy = mid * math.sin(angle) * config.UI_SCALE
                            land_x, predicted_center, steps = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=False, delay_steps=delay_steps)
                            error = abs(land_x - predicted_center)
                            if error < best_error:
                                best_error = error
                                best_power = mid
                                best_angle = angle
                            if (land_x < predicted_center) ^ (cos_a < 0):
                                low = mid
                            else:
                                high = mid
                else:
                    low = 10.0
                    high = 28.0
                    for _ in range(12):
                        mid = (low + high) / 2.0
                        jump_power = (mid - 10.0) * 100.0 / 18.0
                        charge_ms = jump_power * 12.0
                        delay_steps = int(charge_ms * 60.0 / 1000.0 + 0.5)
                        release_start_x = start_x + start_platform_speed * delay_steps
                        sim_vx = mid * math.cos(angle) * config.UI_SCALE
                        sim_vy = mid * math.sin(angle) * config.UI_SCALE
                        land_x, predicted_center, steps = self.simulate_jump(release_start_x, start_y, sim_vx, sim_vy, target, force_static=True, delay_steps=delay_steps)
                        error = abs(land_x - predicted_center)
                        if error < best_error:
                            best_error = error
                            best_power = mid
                            best_angle = angle
                            if best_error < max(4, target.width * 0.12):
                                return best_power, best_angle, best_error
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
        best = (None, None, None, float('inf'), None)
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
            if error <= target.width / 2 + 15:
                return target, power, angle, error
            if error < best[3]:
                best = (target, power, angle, error, i)
        if best[0] is not None:
            target, power, angle, error, index = best
            return target, power, angle, error
        return None, None, None, None

    def update(self, player, platforms, current_platform_idx):
        if not self.enabled or player.is_jumping:
            return None
        if current_platform_idx + 1 >= len(platforms):
            return None
        now = pygame.time.get_ticks()
        if not self.is_charging:
            if now - self.last_search_time < config.AI_SEARCH_INTERVAL_MS:
                return None
            self.last_search_time = now
        else:
            if now - self.last_recheck_time < config.AI_RECHECK_INTERVAL_MS and now < self.target_charge_end:
                if now >= self.target_charge_end:
                    self.is_charging = False
                    return 'release'
                return None
            self.last_recheck_time = now
        if current_platform_idx + 1 < len(platforms):
            next_target = platforms[current_platform_idx + 1]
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
        if power is None:
            target, power, angle, error = self.find_best_target_and_jump(player, platforms, current_platform_idx)
            if target is None:
                return None
        if not self.is_charging and not player.is_charging:
            if power is None:
                dx = (target.x + target.width // 2) - player.x
                dy = target.y - player.y
                distance = math.sqrt(dx * dx + dy * dy)
                power = min(distance / 12, 28)
                angle = math.atan2(dy, dx)
                angle = max(-math.pi * 0.8, min(-math.pi * 0.1, angle))
            player.aim_angle = angle
            self.selected_power = power
            self.selected_angle = angle
            self.selected_target = target
            jump_power = (power - 10) * 100 / 18
            charge_ms = int(jump_power * 12)
            self.charge_start_time = now
            self.target_charge_end = now + charge_ms
            self.is_charging = True
            angle_val = 0.0 if angle is None else float(angle)
            self.debug_info = f'power:{power:.1f}, angle:{math.degrees(angle_val):.0f}°, err:{error:.0f}'
            return 'start_charge'
        if self.is_charging:
            try:
                start_platform_speed = 0.0
                if not player.is_jumping and 0 <= current_platform_idx < len(platforms):
                    pf0 = platforms[current_platform_idx]
                    if isinstance(pf0, MovingPlatform):
                        start_platform_speed = pf0.speed * pf0.direction
                remaining_ms = max(0, int(self.target_charge_end - now))
                remaining_steps = int(remaining_ms * 60.0 / 1000.0 + 0.5)
                if self.selected_power is not None and self.selected_angle is not None and self.selected_target is not None:
                    sp = self.selected_power
                    sa = self.selected_angle
                    cos_a = math.cos(sa)
                    sim_vx = sp * cos_a * config.UI_SCALE
                    sim_vy = sp * math.sin(sa) * config.UI_SCALE
                    release_start_x = player.x + start_platform_speed * remaining_steps
                    land_x, predicted_center, _ = self.simulate_jump(release_start_x, player.y, sim_vx, sim_vy, self.selected_target, force_static=not isinstance(self.selected_target, MovingPlatform), delay_steps=remaining_steps)
                    current_error = abs(land_x - predicted_center)
                    allowed = max(4, self.selected_target.width * 0.12) + int(getattr(self.selected_target, 'speed', 0) * self.dynamic_sensitivity * 2)
                    if current_error > allowed:
                        if isinstance(self.selected_target, MovingPlatform):
                            new_p, new_a, new_err = self.find_best_moving_jump(player, self.selected_target, start_platform_speed=start_platform_speed)
                        else:
                            new_p, new_a, new_err = self.find_best_static_jump(player, self.selected_target, start_platform_speed=start_platform_speed)
                        if new_p is not None and new_err < current_error:
                            self.selected_power = new_p
                            self.selected_angle = new_a
                            jump_power = (new_p - 10) * 100 / 18
                            charge_ms = int(jump_power * 12)
                            self.target_charge_end = now + charge_ms
                            player.aim_angle = new_a
                if now >= self.target_charge_end:
                    self.is_charging = False
                    return 'release'
            except Exception:
                if now >= self.target_charge_end:
                    self.is_charging = False
                    return 'release'
        return None
