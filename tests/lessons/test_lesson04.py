"""Автопроверка занятия 4: положение кисти и численная обратная кинематика.

Путь к решению берётся из STUDENT_SOLUTION, без неё проверяется образец solutions/lesson04/.
Нужна модель G1 (python lessons/00-setup/fetch_model.py), иначе тесты с моделью пропускаются.
"""

import importlib.util
import os
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

# Допуск 0,01 м (1 см): предложение для курса, подтверждает автор. Образец выходит на 0,005 м,
# так что запас двукратный, а решение с неверным знаком или без обрезки по пределам не проходит.
POSITION_TOL = 0.01  # м
SOLVER_TOL = 0.005  # м: tol, который тест передаёт решению

ARM = ["shoulder_pitch", "shoulder_roll", "shoulder_yaw", "elbow", "wrist_roll", "wrist_pitch", "wrist_yaw"]


def arm(side, n):
    return [f"{side}_{name}_joint" for name in ARM[:n]]


# Примеры занятия: левая рука, 4 сустава, точка (0,3; 0,2; 1,05) м. Здесь другие случаи:
# цель получена прямой кинематикой из заданных углов, так что она достижима по построению.
CASES = {
    "правая рука, 4 сустава": ("right", 4, {"shoulder_pitch": -0.5, "shoulder_roll": -0.4, "elbow": 1.0}),
    "левая рука, 7 суставов": (
        "left",
        7,
        {"shoulder_pitch": -0.8, "shoulder_yaw": 0.5, "elbow": 0.9, "wrist_roll": 0.6, "wrist_pitch": -0.4},
    ),
    # Цели у границ диапазона: решение без обрезки углов уходит за предел, а с жёстко заданным
    # малым числом итераций не успевает дойти (образцу нужно больше десяти итераций).
    "левая рука, локоть у нижнего предела": ("left", 4, {"shoulder_pitch": -1.2, "elbow": -1.0472}),
    "левая рука, плечо у верхнего предела": ("left", 4, {"shoulder_pitch": -1.8, "shoulder_roll": 2.2515, "elbow": 0.0}),
}


def load_solution():
    path = os.environ.get("STUDENT_SOLUTION") or Path(os.environ.get("SOLUTIONS_DIR", ROOT / "solutions")) / "lesson04" / "assignment.py"
    spec = importlib.util.spec_from_file_location("lesson04_solution", path)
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


def mj_hand(model, data, side):
    import mujoco

    mujoco.mj_forward(model, data)
    return data.xpos[mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, f"{side}_wrist_yaw_link")].copy()


def test_hand_position_matches_mujoco(solution):
    import numpy as np

    model, data = load_g1()
    data.qpos[model.jnt_qposadr[model.joint("right_elbow_joint").id]] = 1.2
    got = solution.hand_position(model, data, "right_wrist_yaw_link")
    assert np.allclose(got, mj_hand(model, data, "right"), atol=1e-9), (
        "hand_position должна вернуть data.xpos звена после mj_forward (изменённый угол должен учитываться)"
    )


@pytest.mark.parametrize("name", CASES)
def test_solve_ik_reaches_reachable_target(solution, name):
    import numpy as np

    side, n, angles = CASES[name]
    model, data = load_g1()
    for joint, q in angles.items():
        data.qpos[model.jnt_qposadr[model.joint(f"{side}_{joint}_joint").id]] = q
    target = mj_hand(model, data, side)

    model, data = load_g1()  # руку вернули в исходную позу
    result = solution.solve_ik(model, data, target, arm(side, n), f"{side}_wrist_yaw_link", tol=SOLVER_TOL)
    dist = float(np.linalg.norm(mj_hand(model, data, side) - target))
    assert dist < POSITION_TOL, f"кисть в {dist:.3f} м от точки, нужно ближе {POSITION_TOL} м"
    assert abs(result - dist) < 1e-3, "solve_ik должна вернуть расстояние от кисти до точки в конце"
    for joint in arm(side, n):
        j = model.joint(joint)
        lo, hi = model.jnt_range[j.id]
        q = data.qpos[model.jnt_qposadr[j.id]]
        assert lo - 1e-9 <= q <= hi + 1e-9, f"{joint}: угол {q:.3f} рад вне диапазона [{lo:.2f}; {hi:.2f}]"
    assert not np.isnan(data.qpos).any(), "в углах появились NaN"


def test_other_joints_do_not_move(solution):
    import numpy as np

    model, data = load_g1()
    start = data.qpos.copy()
    solution.solve_ik(model, data, [0.3, -0.2, 1.05], arm("right", 4), "right_wrist_yaw_link", tol=SOLVER_TOL)
    changed = np.flatnonzero(abs(data.qpos - start) > 1e-12)
    allowed = {model.jnt_qposadr[model.joint(j).id] for j in arm("right", 4)}
    assert set(changed) <= allowed, "solve_ik должна менять только суставы из списка joints"


def test_unreachable_target_is_reported_by_distance(solution):
    model, data = load_g1()
    dist = solution.solve_ik(model, data, [1.5, 0.0, 1.0], arm("left", 4), "left_wrist_yaw_link", max_iter=100)
    assert dist > 0.5, "точка в 1,5 м недостижима: solve_ik должна вернуть большое расстояние, а не «успех»"
    for joint in arm("left", 4):
        j = model.joint(joint)
        lo, hi = model.jnt_range[j.id]
        q = data.qpos[model.jnt_qposadr[j.id]]
        assert lo - 1e-9 <= q <= hi + 1e-9, f"{joint}: угол {q:.3f} рад вне диапазона [{lo:.2f}; {hi:.2f}]"


def test_unknown_joint_is_reported(solution):
    model, data = load_g1()
    with pytest.raises(KeyError):
        solution.solve_ik(model, data, [0.3, 0.2, 1.0], ["нет_такого_сустава"], "left_wrist_yaw_link")
