"""Задание занятия 2: образец решения. Студентам до проверки не показывать."""

import mujoco
import numpy as np


def quat_from_axis_angle(axis, angle):
    """Кватернион (w, x, y, z) поворота на angle радиан вокруг оси axis."""
    axis = np.asarray(axis, dtype=float)
    axis = axis / np.linalg.norm(axis)
    return np.concatenate(([np.cos(angle / 2)], np.sin(angle / 2) * axis))


def quat_multiply(a, b):
    """Кватернион поворота «сначала b, потом a»."""
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return np.array([
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    ])


def rotate(quat, vec):
    """Повернуть вектор vec кватернионом quat (w, x, y, z)."""
    w, u = quat[0], np.asarray(quat[1:], dtype=float)
    vec = np.asarray(vec, dtype=float)
    return vec + 2 * w * np.cross(u, vec) + 2 * np.cross(u, np.cross(u, vec))


def local_to_world(pos, quat, point_local):
    """Точка из системы звена (начало pos, ориентация quat) в мировую систему."""
    return np.asarray(pos, dtype=float) + rotate(quat, point_local)


def world_to_local(pos, quat, point_world):
    """Точка из мировой системы в систему звена."""
    conj = np.array([quat[0], -quat[1], -quat[2], -quat[3]])
    return rotate(conj, np.asarray(point_world, dtype=float) - np.asarray(pos, dtype=float))


def body_pose_world(model, data, body_name):
    """Положение (3 числа) и ориентация (кватернион) звена в мировой системе.

    Перед вызовом data должна быть пересчитана через mujoco.mj_forward.
    """
    body_id = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, body_name)
    return data.xpos[body_id].copy(), data.xquat[body_id].copy()


def point_in_other_body(model, data, body_a, body_b, point_in_a):
    """Точка, заданная в системе звена body_a, в системе звена body_b."""
    pos_a, quat_a = body_pose_world(model, data, body_a)
    pos_b, quat_b = body_pose_world(model, data, body_b)
    world = local_to_world(pos_a, quat_a, point_in_a)
    return world_to_local(pos_b, quat_b, world)
