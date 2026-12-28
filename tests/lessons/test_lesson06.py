"""Автопроверка занятия 6: центр масс и поза, в которой G1 стоит без закрепления корпуса.

Путь к решению берётся из STUDENT_SOLUTION, без неё проверяется образец из SOLUTIONS_DIR/lesson06/ (без SOLUTIONS_DIR тесты пропускаются).
Нужна модель G1 (python lessons/00-setup/fetch_model.py), иначе тесты пропускаются.
"""

import importlib.util
import os
from pathlib import Path

import numpy as np
import pytest
from _samples import solution_path

ROOT = Path(__file__).resolve().parents[2]

# Допуск на центр масс, м: формула суммы масса * положение даёт совпадение с MuJoCo до 1e-9 м,
# 1e-4 м (0,1 мм) оставляет запас на округление, но не пропускает ошибку в массах или в системе координат.
COM_TOL = 1e-4
# Сколько секунд симуляции робот должен простоять без закрепления корпуса: ответ автора курса.
STAND_SECONDS = 5.0
# Углы вытянутых вперёд рук, рад: весь диапазон, который обещает заготовка (от -3 до -0,5). В примере занятия -1,5.
# На -1,5 и -2,0 стойка с опущенными руками падает, на -2,5 падает поза, подогнанная под -1,5.
ARM_PITCHES = [-3.0, -2.5, -2.0, -1.5, -1.0, -0.5]
# Позы для проверки центра масс: ни одной нет в примере занятия.
COM_POSES = {
    "standing": {},
    "one_arm_forward": {"left_shoulder_pitch_joint": -1.8},
    "knee_and_waist": {"left_knee_joint": 0.9, "waist_pitch_joint": 0.4},
    "right_arm_side": {"right_shoulder_roll_joint": -1.2, "waist_roll_joint": 0.3},
}


def load_solution():
    path = solution_path("lesson06/assignment.py")
    spec = importlib.util.spec_from_file_location("lesson06_solution", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def solution():
    pytest.importorskip("mujoco")
    return load_solution()


@pytest.fixture()
def g1():
    pytest.importorskip("mujoco")
    from g1course.model import default_model_path, load_model

    if not default_model_path().exists():
        pytest.skip("G1 не скачана: python lessons/00-setup/fetch_model.py")
    return load_model()


@pytest.mark.parametrize("name", COM_POSES)
def test_center_of_mass_matches_mujoco(solution, g1, name):
    from g1course.balance import set_pose

    model, data = g1
    set_pose(model, data, COM_POSES[name])
    com = np.asarray(solution.center_of_mass(model, data), dtype=float)
    assert com.shape == (3,), "center_of_mass должна вернуть три числа: x, y, z"
    expected = data.subtree_com[1]
    assert np.abs(com - expected).max() < COM_TOL, (
        f"поза {name}: центр масс {com.round(4)} м, а MuJoCo считает {expected.round(4)} м. "
        "Проверьте: берёте ли вы массы всех тел, кроме мира, и положения центров масс тел (data.xipos)"
    )


@pytest.mark.parametrize("arm_pitch", ARM_PITCHES)
def test_balanced_pose_stands_alone(solution, g1, arm_pitch):
    from g1course.balance import stand_test

    model, data = g1
    pose = solution.balanced_pose(model, data, arm_pitch)
    for name in ("left_shoulder_pitch_joint", "right_shoulder_pitch_joint"):
        assert pose.get(name) == pytest.approx(arm_pitch), (
            f"в позе обе руки должны быть подняты вперёд: {name} = {arm_pitch} рад"
        )
    result = stand_test(model, data, pose, STAND_SECONDS)
    assert result["stood"], (
        f"руки {arm_pitch} рад: робот упал через {result['time']:.2f} с, а должен простоять {STAND_SECONDS} с. "
        "Сдвиньте центр масс к середине стоп: проверьте угол поясницы или ног"
    )


@pytest.mark.parametrize("arm_pitch", ARM_PITCHES)
def test_pose_angles_are_inside_joint_ranges(solution, g1, arm_pitch):
    import mujoco

    model, data = g1
    pose = solution.balanced_pose(model, data, arm_pitch)
    for name, angle in pose.items():
        joint = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, name)
        assert joint >= 0, f"в модели нет сустава {name}"
        low, high = model.jnt_range[joint]
        assert low <= angle <= high, f"{name}: угол {angle:.2f} рад вне диапазона [{low:.2f}; {high:.2f}] рад"
