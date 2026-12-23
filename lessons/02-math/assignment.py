"""Задание занятия 2: математика для робота.

Допишите функции. Проверка: uv run python tools/grade.py 2 lessons/02-math/assignment.py
Кватернион везде в порядке MuJoCo: (w, x, y, z). Углы в радианах.
Использовать mujoco.mju_* и scipy нельзя: цель задания — написать расчёт самим.
"""

import mujoco  # нужен только для чтения модели в body_pose_world
import numpy as np


def quat_from_axis_angle(axis, angle):
    """Кватернион (w, x, y, z) поворота на angle радиан вокруг оси axis (ось любой длины)."""
    raise NotImplementedError("Напишите кватернион из оси и угла")


def rotate(quat, vec):
    """Повернуть вектор vec кватернионом quat (w, x, y, z)."""
    raise NotImplementedError("Напишите поворот вектора")


def local_to_world(pos, quat, point_local):
    """Точка из системы звена (начало pos, ориентация quat) в мировую систему."""
    raise NotImplementedError("Переведите точку звена в мировую систему")


def world_to_local(pos, quat, point_world):
    """Точка из мировой системы в систему звена."""
    raise NotImplementedError("Переведите мировую точку в систему звена")


def body_pose_world(model, data, body_name):
    """Положение (3 числа) и ориентация (кватернион) звена в мировой системе.

    Перед вызовом data должна быть пересчитана через mujoco.mj_forward.
    """
    raise NotImplementedError("Возьмите положение и ориентацию звена из data")


def point_in_other_body(model, data, body_a, body_b, point_in_a):
    """Точка, заданная в системе звена body_a, в системе звена body_b."""
    raise NotImplementedError("Переведите точку из системы одного звена в систему другого")
