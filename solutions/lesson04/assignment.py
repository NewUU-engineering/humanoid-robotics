"""Задание занятия 4: численная обратная кинематика руки. Образец решения (студентам не показывать)."""

import mujoco
import numpy as np

DAMPING = 0.05  # демпфирование λ метода затухающих наименьших квадратов, м
MAX_STEP = 0.3  # максимальный сдвиг одного сустава за итерацию, рад


def hand_position(model, data, body):
    """Положение начала системы координат звена `body` в мировой системе, м."""
    mujoco.mj_forward(model, data)
    return data.xpos[mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, body)].copy()


def solve_ik(model, data, target, joints, body, tol=0.005, max_iter=500):
    """Подвести звено `body` к точке `target` (мировые координаты, м), меняя углы суставов `joints`.

    Меняет data.qpos на месте. Возвращает расстояние от звена до точки после последней итерации, м.
    """
    target = np.asarray(target, dtype=float)
    jids = [mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, name) for name in joints]
    if min(jids) < 0:
        raise KeyError(f"Нет таких суставов в модели: {[n for n, j in zip(joints, jids) if j < 0]}")
    bid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, body)
    if bid < 0:
        raise KeyError(f"Нет такого звена в модели: {body}")
    qadr = [model.jnt_qposadr[j] for j in jids]
    dadr = [model.jnt_dofadr[j] for j in jids]
    jacp = np.zeros((3, model.nv))
    for _ in range(max_iter):
        mujoco.mj_forward(model, data)
        error = target - data.xpos[bid]
        if np.linalg.norm(error) < tol:
            break
        mujoco.mj_jacBody(model, data, jacp, None, bid)
        J = jacp[:, dadr]
        # Затухающие наименьшие квадраты: dq = Jᵀ (J Jᵀ + λ² I)⁻¹ e. Устойчиво и вблизи особых поз.
        dq = J.T @ np.linalg.solve(J @ J.T + DAMPING**2 * np.eye(3), error)
        dq = np.clip(dq, -MAX_STEP, MAX_STEP)
        for k, j in enumerate(jids):
            lo, hi = model.jnt_range[j]
            data.qpos[qadr[k]] = np.clip(data.qpos[qadr[k]] + dq[k], lo, hi)
    mujoco.mj_forward(model, data)
    return float(np.linalg.norm(target - data.xpos[bid]))
