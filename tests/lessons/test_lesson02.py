"""Автопроверка задания занятия 2. Решение берётся из STUDENT_SOLUTION, иначе образец."""

import importlib.util
import os
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = Path(os.environ.get("SOLUTIONS_DIR", ROOT / "solutions")) / "lesson02" / "assignment.py"
# Допуск на числа: решения считают в double, ошибки округления ~1e-15; 1e-6 м — запас на запись ответа.
TOL = 1e-6


def load_solution():
    path = Path(os.environ.get("STUDENT_SOLUTION", SAMPLE))
    spec = importlib.util.spec_from_file_location("student_assignment", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def sol():
    pytest.importorskip("mujoco")
    return load_solution()


def test_quat_from_axis_angle(sol):
    q = sol.quat_from_axis_angle([0, 0, 2], np.pi / 2)  # ось не единичной длины
    assert np.allclose(q, [np.sqrt(0.5), 0, 0, np.sqrt(0.5)], atol=TOL), f"Для 90° вокруг z ждали (0.7071, 0, 0, 0.7071), получили {q}"
    q = sol.quat_from_axis_angle([1, 0, 0], np.pi)
    assert np.allclose(q, [0, 1, 0, 0], atol=TOL), f"Для 180° вокруг x ждали (0, 1, 0, 0), получили {q}"


def test_rotate(sol):
    q = sol.quat_from_axis_angle([0, 0, 1], np.pi / 2)
    assert np.allclose(sol.rotate(q, [1, 0, 0]), [0, 1, 0], atol=TOL), "90° вокруг z должны переводить x в y"
    q = sol.quat_from_axis_angle([0, 1, 0], np.pi / 2)
    assert np.allclose(sol.rotate(q, [1, 0, 0]), [0, 0, -1], atol=TOL), "90° вокруг y должны переводить x в -z"
    q = sol.quat_from_axis_angle([1, 1, 1], 2 * np.pi / 3)  # поворот на 120° вокруг диагонали: x -> y
    assert np.allclose(sol.rotate(q, [1, 0, 0]), [0, 1, 0], atol=TOL), "120° вокруг (1,1,1) должны переводить x в y"


def test_local_world_roundtrip(sol):
    pos = np.array([1.0, 2.0, 3.0])
    q = sol.quat_from_axis_angle([0, 0, 1], np.pi / 2)
    world = sol.local_to_world(pos, q, [1, 0, 0])
    assert np.allclose(world, [1, 3, 3], atol=TOL), f"Ждали (1, 3, 3), получили {world}"
    back = sol.world_to_local(pos, q, world)
    assert np.allclose(back, [1, 0, 0], atol=TOL), f"Обратный перевод должен вернуть (1, 0, 0), получили {back}"


@pytest.fixture(scope="module")
def g1():
    mujoco = pytest.importorskip("mujoco")
    from g1course.model import default_model_path, load_model

    if not default_model_path().exists():
        pytest.skip("G1 не скачана: python lessons/00-setup/fetch_model.py")
    return mujoco, *load_model()


def pose(g1, joint_angles):
    mujoco, model, data = g1
    mujoco.mj_resetDataKeyframe(model, data, 0)
    for name, angle in joint_angles.items():
        j = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, name)
        data.qpos[model.jnt_qposadr[j]] = angle
    mujoco.mj_forward(model, data)
    return model, data


def test_body_pose_world(sol, g1):
    # правое колено: сустава и угла нет в примере занятия (там левый локоть)
    model, data = pose(g1, {"right_knee_joint": 1.2})
    mujoco = g1[0]
    i = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "right_ankle_pitch_link")
    p, q = sol.body_pose_world(model, data, "right_ankle_pitch_link")
    assert np.allclose(p, data.xpos[i], atol=TOL), "Положение звена не совпало с data.xpos"
    assert np.allclose(q, data.xquat[i], atol=TOL), "Ориентация звена не совпала с data.xquat"


def test_point_in_other_body(sol, g1):
    mujoco = g1[0]
    for angles, a, b, point in [
        ({"left_elbow_joint": 1.0}, "left_wrist_yaw_link", "pelvis", [0.1, 0, 0]),  # случай из текста занятия
        ({"right_knee_joint": 1.2, "waist_yaw_joint": 0.4}, "right_ankle_roll_link", "torso_link", [0.05, -0.02, 0.0]),
    ]:
        model, data = pose(g1, angles)
        ia = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, a)
        ib = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, b)
        world = data.xpos[ia] + data.xmat[ia].reshape(3, 3) @ np.array(point)
        expected = data.xmat[ib].reshape(3, 3).T @ (world - data.xpos[ib])
        got = sol.point_in_other_body(model, data, a, b, point)
        assert np.allclose(got, expected, atol=TOL), f"{a} -> {b}: ждали {expected}, получили {got}"
