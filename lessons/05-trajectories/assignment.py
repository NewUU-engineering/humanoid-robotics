"""Задание занятия 5: плавное движение по последовательности поз.

Допишите три места: `pose_at`, `follow_trajectory` и `MY_WAYPOINTS` (ваша последовательность поз).
Проверка функций: python tools/grade.py 5 lessons/05-trajectories/assignment.py
Видео: запустите файл, получится my_motion.gif (на Linux без экрана: MUJOCO_GL=egl python ...).
Образец решения у преподавателя.
"""

import mujoco  # noqa: F401
import numpy as np  # noqa: F401

from g1course.control import hinge_joints, step_with_pinned_base, torque_mode  # noqa: F401

SAMPLE_DT = 0.02  # с: как часто записывается кадр движения (50 кадров/с)


def smoothstep(s):
    """Плавная кривая 0 -> 1 со скоростью 0 в обоих концах: 3s^2 - 2s^3. Готова."""
    s = min(max(s, 0.0), 1.0)
    return 3 * s**2 - 2 * s**3


def pose_at(t, waypoints, segment_time):
    """Целевая поза в момент времени t, с.

    waypoints    -- список поз, каждая поза -- словарь {имя сустава: угол в рад}; во всех позах одни и те же суставы
    segment_time -- сколько секунд длится переход от одной позы к следующей
    Поза waypoints[0] -- в момент 0, waypoints[1] -- в момент segment_time и так далее.
    Внутри перехода угол идёт от старого значения к новому по smoothstep. До начала и после
    конца возвращается первая и последняя поза. Если поза одна, всегда возвращается она. Верните новый словарь {имя сустава: угол}.
    """
    raise NotImplementedError("Напишите pose_at")


def follow_trajectory(model, data, waypoints, segment_time, kp, kd):
    """Провести робота по позам и вернуть (время, углы qpos) каждые SAMPLE_DT секунд.

    План (подробно в тексте занятия):
      1. torque_mode(model); joints = hinge_joints(model); неизвестное имя сустава -- ошибка
      2. запишите углы первой позы прямо в data.qpos (робот начинает с неё), вызовите mujoco.mj_forward
      3. запомните base = data.qpos[:7].copy() и углы остальных суставов (они держатся на месте)
      4. на каждом шаге: цель = pose_at(data.time, ...), момент kp*(цель - угол) - kd*скорость,
         обрезанный по пределу привода, в data.qfrc_applied[адрес в qvel]; затем step_with_pinned_base
      5. каждые SAMPLE_DT секунд сохраняйте data.time и копию data.qpos
    Общая длительность: segment_time * (число поз - 1).
    Верните два массива numpy: времена (n,) и кадры qpos (n, model.nq), первый кадр -- до начала движения.
    """
    raise NotImplementedError("Проведите робота по позам")


# Ваша последовательность: не меньше 4 поз и 2 суставов, например приседание или другой жест.
# Пример формата: [{"right_elbow_joint": 0.0}, {"right_elbow_joint": 1.2}]
MY_WAYPOINTS = []
MY_SEGMENT_TIME = 1.0  # с на один переход


if __name__ == "__main__":
    from g1course.model import load_model
    from g1course.video import record_gif

    if len(MY_WAYPOINTS) < 4:
        raise SystemExit("Заполните MY_WAYPOINTS: нужно не меньше 4 поз.")
    model, data = load_model()
    times, qpos = follow_trajectory(model, data, MY_WAYPOINTS, MY_SEGMENT_TIME, kp=200.0, kd=8.0)
    print("Сохранено:", record_gif(model, qpos, "my_motion.gif", fps=1 / SAMPLE_DT))
