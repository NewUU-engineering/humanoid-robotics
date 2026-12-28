"""Задание занятия 6: центр масс и поза без закрепления. Образец решения (студентам не показывать)."""

import numpy as np

from g1course.balance import set_pose

# Куда ставим проекцию центра масс по оси x (вперёд), м. Середина полосы, в которой G1 стоит
# устойчиво: примерно от -0,01 до 0,04 м (найдено в ноутбуке занятия, развёртка по углу поясницы).
TARGET_X = 0.01


def center_of_mass(model, data):
    """Центр масс всего робота в мировой системе, м: сумма масса * положение, делённая на общую массу."""
    masses = model.body_mass[1:]  # тело 0 — мир, у него массы нет
    return masses @ data.xipos[1:] / masses.sum()


def balanced_pose(model, data, arm_pitch):
    """Поза с вытянутыми вперёд руками, в которой G1 стоит сам: центр масс подводим к середине стоп наклоном поясницы."""
    best, best_error = 0.0, np.inf
    for waist in np.linspace(-0.5, 0.5, 51):
        pose = {
            "left_shoulder_pitch_joint": arm_pitch,
            "right_shoulder_pitch_joint": arm_pitch,
            "waist_pitch_joint": float(waist),
        }
        set_pose(model, data, pose)
        error = abs(center_of_mass(model, data)[0] - TARGET_X)
        if error < best_error:
            best, best_error = float(waist), error
    return {
        "left_shoulder_pitch_joint": arm_pitch,
        "right_shoulder_pitch_joint": arm_pitch,
        "waist_pitch_joint": best,
    }
