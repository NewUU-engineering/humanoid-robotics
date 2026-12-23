"""Задание занятия 3: PD-регулятор и постановка в позу. Образец решения (студентам не показывать)."""

import numpy as np

from g1course.control import hinge_joints, step_with_pinned_base, torque_mode


def pd_control(q, dq, q_target, kp, kd, dq_target=0.0):
    """Момент PD-регулятора для одного сустава: kp * ошибка по углу + kd * ошибка по скорости."""
    return kp * (q_target - q) + kd * (dq_target - dq)


def hold_pose(model, data, pose, kp, kd, duration):
    """Довести робота до позы и держать её duration секунд симуляции."""
    torque_mode(model)
    joints = hinge_joints(model)
    unknown = [name for name in pose if name not in joints]
    if unknown:
        raise KeyError(f"Нет таких суставов в модели: {unknown}")
    base = data.qpos[:7].copy()
    # Суставы, которых нет в pose, держим в том угле, в котором они стоят сейчас.
    targets = {name: pose.get(name, data.qpos[qa]) for name, (qa, _, _) in joints.items()}
    for _ in range(round(duration / model.opt.timestep)):
        data.qfrc_applied[:] = 0.0
        for name, (qa, da, limit) in joints.items():
            tau = pd_control(data.qpos[qa], data.qvel[da], targets[name], kp, kd)
            data.qfrc_applied[da] = np.clip(tau, -limit, limit)
        step_with_pinned_base(model, data, base)
