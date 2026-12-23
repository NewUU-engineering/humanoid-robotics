"""Задание занятия 5: плавное движение по последовательности поз. Образец решения (студентам не показывать)."""

import mujoco
import numpy as np

from g1course.control import hinge_joints, step_with_pinned_base, torque_mode

SAMPLE_DT = 0.02  # с: как часто записывается кадр движения (50 кадров/с)


def smoothstep(s):
    """Плавная кривая 0 -> 1 со скоростью 0 в обоих концах: 3s^2 - 2s^3."""
    s = min(max(s, 0.0), 1.0)
    return 3 * s**2 - 2 * s**3


def pose_at(t, waypoints, segment_time):
    """Целевая поза в момент t. Между соседними позами углы идут по smoothstep."""
    n = len(waypoints) - 1
    if n < 1:
        return dict(waypoints[0])
    k = min(max(int(t // segment_time), 0), n - 1)
    s = smoothstep((t - k * segment_time) / segment_time)
    a, b = waypoints[k], waypoints[k + 1]
    return {name: a[name] + s * (b[name] - a[name]) for name in a}


def follow_trajectory(model, data, waypoints, segment_time, kp, kd):
    """Провести робота по позам и вернуть (время, углы qpos) каждые SAMPLE_DT секунд."""
    torque_mode(model)
    joints = hinge_joints(model)
    unknown = sorted({n for w in waypoints for n in w if n not in joints})
    if unknown:
        raise KeyError(f"Нет таких суставов в модели: {unknown}")
    # Робот начинает в первой позе, остальные суставы стоят там, где стояли.
    for name, angle in waypoints[0].items():
        data.qpos[joints[name][0]] = angle
    mujoco.mj_forward(model, data)
    base = data.qpos[:7].copy()
    hold = {name: data.qpos[qa] for name, (qa, _, _) in joints.items()}
    total = segment_time * (len(waypoints) - 1)
    steps = round(total / model.opt.timestep)
    every = round(SAMPLE_DT / model.opt.timestep)
    times, frames = [data.time], [data.qpos.copy()]
    for i in range(1, steps + 1):
        target = {**hold, **pose_at(data.time, waypoints, segment_time)}
        data.qfrc_applied[:] = 0.0
        for name, (qa, da, limit) in joints.items():
            tau = kp * (target[name] - data.qpos[qa]) + kd * (0.0 - data.qvel[da])
            data.qfrc_applied[da] = np.clip(tau, -limit, limit)
        step_with_pinned_base(model, data, base)
        if i % every == 0:
            times.append(data.time)
            frames.append(data.qpos.copy())
    return np.array(times), np.array(frames)


# Образец своей последовательности: приседание с взмахом руки (4 позы, 5 суставов).
MY_WAYPOINTS = [
    {"left_hip_pitch_joint": 0.0, "right_hip_pitch_joint": 0.0, "left_knee_joint": 0.0, "right_knee_joint": 0.0,
     "right_shoulder_pitch_joint": 0.0},
    {"left_hip_pitch_joint": -0.6, "right_hip_pitch_joint": -0.6, "left_knee_joint": 1.1, "right_knee_joint": 1.1,
     "right_shoulder_pitch_joint": -1.0},
    {"left_hip_pitch_joint": -0.6, "right_hip_pitch_joint": -0.6, "left_knee_joint": 1.1, "right_knee_joint": 1.1,
     "right_shoulder_pitch_joint": -0.3},
    {"left_hip_pitch_joint": 0.0, "right_hip_pitch_joint": 0.0, "left_knee_joint": 0.0, "right_knee_joint": 0.0,
     "right_shoulder_pitch_joint": 0.0},
]
MY_SEGMENT_TIME = 1.0  # с на один переход


if __name__ == "__main__":
    from g1course.model import load_model
    from g1course.video import record_gif

    model, data = load_model()
    times, qpos = follow_trajectory(model, data, MY_WAYPOINTS, MY_SEGMENT_TIME, kp=200.0, kd=8.0)
    print("Сохранено:", record_gif(model, qpos, "my_motion.gif", fps=1 / SAMPLE_DT))
