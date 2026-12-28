"""Итоговый проект: движение G1 по вашему варианту (A, B или C).

Что сделать: перенесите свои `pose_at` и `follow_trajectory` из занятия 5, выберите вариант,
заполните VARIANT, WAYPOINTS и SEGMENT_TIME. Описание вариантов: lessons/final/README.md.
Проверка: python tools/grade.py 8 lessons/final/assignment.py
Видео: запустите файл, получится my_project.gif (на Linux без экрана: MUJOCO_GL=egl python ...).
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
    """Целевая поза в момент t, с. То же, что в занятии 5: перенесите своё решение сюда."""
    raise NotImplementedError("Перенесите pose_at из занятия 5")


def follow_trajectory(model, data, waypoints, segment_time, kp, kd):
    """Провести робота по позам и вернуть (времена, кадры qpos) каждые SAMPLE_DT секунд.

    То же, что в занятии 5: перенесите своё решение сюда. Тест вызывает её и на ваших позах, и на чужих.
    """
    raise NotImplementedError("Перенесите follow_trajectory из занятия 5")


# Ваш проект. Позы: словари {имя сустава: угол в рад}, во всех позах одни и те же суставы.
VARIANT = ""  # "A", "B" или "C"
SEGMENT_TIME = 1.0  # с на один переход
WAYPOINTS = []  # не меньше 4 поз; последняя поза равна первой


if __name__ == "__main__":
    from g1course.model import load_model
    from g1course.video import record_gif

    if len(WAYPOINTS) < 4:
        raise SystemExit("Заполните WAYPOINTS: нужно не меньше 4 поз.")
    model, data = load_model()
    times, qpos = follow_trajectory(model, data, WAYPOINTS, SEGMENT_TIME, kp=200.0, kd=8.0)
    print("Сохранено:", record_gif(model, qpos, "my_project.gif", fps=1 / SAMPLE_DT))
