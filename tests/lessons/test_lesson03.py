"""Автопроверка занятия 3: PD-регулятор и постановка в позу.

Путь к решению берётся из STUDENT_SOLUTION, без неё проверяется образец solutions/lesson03/.
Нужна модель G1 (python lessons/00-setup/fetch_model.py), иначе тесты с моделью пропускаются.
"""

import importlib.util
import os
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

# Допуски выбраны по расчётам на образце (kp=200, kd=8, MuJoCo 4.2.0, G1 из Menagerie):
# у образца ошибка под нагрузкой от силы тяжести до 0,05 рад. Допуск 0,1 рад (около 6°)
# даёт запас, но не пропускает регулятор без D-части или с неверным знаком.
ANGLE_TOL = 0.1  # рад
SPEED_TOL = 0.1  # рад/с: к концу движения сустав почти стоит
DURATION = 3.0  # с симуляции
KP, KD = 200.0, 8.0  # коэффициенты, при которых образец устойчив на всех суставах G1

# Позы, которых нет в примере занятия (там левый локоть 1,0 и правое плечо -0,8).
# Углы внутри диапазонов суставов, проверено по загруженной модели.
CASES = {
    "колено": {"left_knee_joint": 0.8},
    "поясница и запястье": {"waist_pitch_joint": -0.3, "right_wrist_roll_joint": 1.0},
    "правый локоть и левое плечо": {"right_elbow_joint": 1.5, "left_shoulder_roll_joint": 0.6},
}


def load_solution():
    path = os.environ.get("STUDENT_SOLUTION") or Path(os.environ.get("SOLUTIONS_DIR", ROOT / "solutions")) / "lesson03" / "assignment.py"
    spec = importlib.util.spec_from_file_location("lesson03_solution", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def solution():
    pytest.importorskip("mujoco")
    return load_solution()


def load_g1():
    pytest.importorskip("mujoco")
    from g1course.model import default_model_path, load_model

    if not default_model_path().exists():
        pytest.skip("G1 не скачана: python lessons/00-setup/fetch_model.py")
    return load_model()


def test_pd_control_formula(solution):
    # kp*(5-1) + kd*(0-2) = 10*4 + 3*(-2) = 34
    assert solution.pd_control(1.0, 2.0, 5.0, 10.0, 3.0) == pytest.approx(34.0), (
        "pd_control должен возвращать kp*(q_target - q) + kd*(dq_target - dq)"
    )
    # С нужной скоростью: 10*4 + 3*(1-2) = 37
    assert solution.pd_control(1.0, 2.0, 5.0, 10.0, 3.0, dq_target=1.0) == pytest.approx(37.0), (
        "учтите dq_target: D-часть равна kd*(dq_target - dq)"
    )


def test_pd_control_zero_at_target(solution):
    assert solution.pd_control(0.7, 0.0, 0.7, 50.0, 5.0) == pytest.approx(0.0)


@pytest.mark.parametrize("name", CASES)
def test_hold_pose_reaches_target(solution, name):
    import mujoco

    model, data = load_g1()
    pose = CASES[name]
    solution.hold_pose(model, data, pose, KP, KD, DURATION)

    assert data.time == pytest.approx(DURATION, abs=0.01), (
        "hold_pose должна честно считать физику: время симуляции должно вырасти на duration секунд"
    )
    assert not (data.qpos != data.qpos).any(), "в углах появились NaN: симуляция разошлась, уменьшите kp или kd"
    for joint, target in pose.items():
        j = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, joint)
        q = data.qpos[model.jnt_qposadr[j]]
        dq = data.qvel[model.jnt_dofadr[j]]
        assert abs(q - target) < ANGLE_TOL, f"{joint}: угол {q:.3f} рад, нужен {target} рад (допуск {ANGLE_TOL} рад)"
        assert abs(dq) < SPEED_TOL, f"{joint}: сустав ещё движется, скорость {dq:.3f} рад/с"


def test_other_joints_stay_and_base_is_pinned(solution):
    import mujoco

    model, data = load_g1()
    start = data.qpos.copy()
    pose = {"left_elbow_joint": 1.2}
    solution.hold_pose(model, data, pose, KP, KD, DURATION)
    moved = abs(data.qpos[7:] - start[7:])
    elbow = model.jnt_qposadr[mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "left_elbow_joint")]
    moved[elbow - 7] = 0.0
    assert moved.max() < ANGLE_TOL, "суставы, которых нет в pose, должны остаться на месте"
    assert abs(data.qpos[:3] - start[:3]).max() < 0.01, "корпус должен быть закреплён и не сдвигаться"


def test_unknown_joint_is_reported(solution):
    model, data = load_g1()
    with pytest.raises(Exception):
        solution.hold_pose(model, data, {"нет_такого_сустава": 0.5}, KP, KD, 0.1)
