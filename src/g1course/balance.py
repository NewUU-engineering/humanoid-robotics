"""Помощники занятия 6: стопы, область опоры и проверка «стоит ли робот сам».

Здесь нет решения задания: центр масс студент считает сам в `assignment.py`.
"""

from __future__ import annotations

import math

import mujoco
import numpy as np

# Корпус не закреплён, робот стоит на полу. Начальная поза берётся из ключевого кадра модели.
KEYFRAME = "stand"
# Робот «стоит», если за это время не упал: таз выше порога и корпус почти вертикален.
MIN_PELVIS_HEIGHT = 0.6  # м; в стойке таз на высоте около 0,79 м
MAX_TILT_DEG = 26  # наклон корпуса от вертикали, после которого считаем, что робот упал
MIN_UPRIGHT = math.cos(math.radians(MAX_TILT_DEG))  # z-компонента оси корпуса, 1 — строго вертикально


def foot_points(model, data) -> np.ndarray:
    """Вернуть точки (x, y) в мире, которыми стопы касаются пола: шарики-«стопы» обеих ног, форма (N, 2)."""
    points = []
    for g in range(model.ngeom):
        body = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, model.geom_bodyid[g])
        if model.geom_type[g] == mujoco.mjtGeom.mjGEOM_SPHERE and body.endswith("ankle_roll_link"):
            points.append(data.geom_xpos[g][:2])
    return np.array(points)


def support_polygon(points) -> np.ndarray:
    """Выпуклая оболочка точек (x, y): вершины области опоры по кругу, форма (K, 2)."""
    pts = sorted(map(tuple, np.asarray(points, dtype=float)))

    def half(seq):
        hull = []
        for p in seq:
            while len(hull) >= 2 and _cross(hull[-2], hull[-1], p) <= 0:
                hull.pop()
            hull.append(p)
        return hull

    lower, upper = half(pts), half(reversed(pts))
    return np.array(lower[:-1] + upper[:-1])


def _cross(o, a, b) -> float:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def inside_polygon(point, polygon) -> bool:
    """Лежит ли точка (x, y) внутри выпуклого многоугольника, вершины которого идут против часовой стрелки."""
    n = len(polygon)
    return all(_cross(polygon[i], polygon[(i + 1) % n], point) >= 0 for i in range(n))


def set_pose(model, data, pose: dict) -> None:
    """Поставить робота в стойку из ключевого кадра, затем выставить углы суставов из `pose` (рад).

    Углы пишутся и в положение, и в цель приводов: робот стартует уже в нужной позе.
    Неизвестное имя сустава даёт KeyError.
    """
    mujoco.mj_resetDataKeyframe(model, data, mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_KEY, KEYFRAME))
    for name, angle in pose.items():
        joint = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, name)
        actuator = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_ACTUATOR, name)
        if joint < 0 or actuator < 0:
            raise KeyError(f"Нет такого сустава с приводом: {name}")
        data.qpos[model.jnt_qposadr[joint]] = angle
        data.ctrl[actuator] = angle
    mujoco.mj_forward(model, data)


def stand_test(model, data, pose: dict, duration: float = 5.0) -> dict:
    """Поставить робота в позу и дать ему стоять `duration` секунд без закрепления корпуса.

    Возвращает {"stood": bool, "time": сколько секунд прошло до падения или до конца, "height": высота таза, м}.
    """
    set_pose(model, data, pose)
    stood = True
    for _ in range(round(duration / model.opt.timestep)):
        mujoco.mj_step(model, data)
        upright = data.xmat[1].reshape(3, 3)[2, 2]
        if data.qpos[2] < MIN_PELVIS_HEIGHT or upright < MIN_UPRIGHT:
            stood = False
            break
    return {"stood": stood, "time": float(data.time), "height": float(data.qpos[2])}
