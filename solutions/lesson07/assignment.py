"""Задание занятия 7: провести робота по маршруту. Образец решения (студентам не показывать)."""

import math

KP_YAW = 1.5  # рад/с на рад ошибки курса
CRUISE = 0.5  # м/с
TURN_FIRST = 0.6  # рад: при большей ошибке курса стоим на месте и поворачиваемся


def wrap_angle(angle):
    """Привести угол к диапазону от -π до π."""
    return math.atan2(math.sin(angle), math.cos(angle))


def command_for(pose, target):
    x, y, yaw = pose
    dx, dy = target[0] - x, target[1] - y
    error = wrap_angle(math.atan2(dy, dx) - yaw)
    wz = KP_YAW * error
    if abs(error) > TURN_FIRST:
        return 0.0, 0.0, wz
    # Чем ближе цель, тем медленнее, чтобы не проскочить.
    vx = min(CRUISE, 0.8 * math.hypot(dx, dy)) * math.cos(error)
    return vx, 0.0, wz


def walk_route(walker, waypoints, tolerance=0.3, timeout=60.0):
    reached = 0
    for target in waypoints:
        while True:
            if walker.fallen or walker.time >= timeout:
                return reached
            x, y, _ = walker.pose()
            if math.hypot(target[0] - x, target[1] - y) < tolerance:
                reached += 1
                break
            walker.step(command_for(walker.pose(), target))
    return reached
