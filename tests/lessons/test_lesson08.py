"""Автопроверка итогового проекта (занятие 8): движение G1 по варианту A, B или C.

Путь к решению берётся из STUDENT_SOLUTION, без неё проверяется образец из SOLUTIONS_DIR/final/ (без SOLUTIONS_DIR тесты пропускаются).
Нужна модель G1 (python lessons/00-setup/fetch_model.py), иначе тесты с моделью пропускаются.
Видео my_project.gif и отчёт оценивает преподаватель; тут проверяется то, что можно посчитать.
"""

import importlib.util
import os
from pathlib import Path

import numpy as np
import pytest
from _samples import sample_path, solution_path

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = "final/assignment.py"  # в SOLUTIONS_DIR

KP, KD = 200.0, 8.0  # при них образец устойчив на всех суставах G1 (как в занятии 5)
# Допуски выбраны по прогону образца (G1 из Menagerie на закреплённом коммите) и дают запас.
NODE_TOL = 0.15  # рад: ошибка угла в момент, когда поза должна быть достигнута
SMOOTH_TOL = 0.1  # рад: за один кадр (0,02 с) угол меняется не больше этого
LIMIT_TOL = 0.02  # рад: позы не должны выходить за диапазон сустава
MIN_POSES = 4
MAX_TOTAL_TIME = 30.0  # с: длина всего движения
SEGMENT_RANGE = (0.5, 5.0)  # с на один переход

# Вариант A: рука выше плеча и в это время заметно движется.
WAVE_HEIGHT = 0.10  # м: кисть выше плеча не меньше чем на столько
WAVE_PATH = 0.30  # м: путь кисти по горизонтали, пока она выше плеча
# Вариант B: оба колена согнуты.
SQUAT_KNEE = 1.0  # рад
SQUAT_ASYMMETRY = 0.2  # рад: разница углов левого и правого колена
# Вариант C: кисть доходит до точки (мировые координаты, м; та же точка в тексте занятия).
REACH_TARGET = np.array([0.36, 0.21, 1.03])
REACH_TOL = 0.05  # м

# Движение, которого нет в примерах занятия: проверяет, что follow_trajectory работает на любых суставах.
HIDDEN_CASE = [
    {"left_hip_pitch_joint": 0.0, "right_shoulder_pitch_joint": 0.0, "waist_yaw_joint": 0.0},
    {"left_hip_pitch_joint": -0.6, "right_shoulder_pitch_joint": -0.9, "waist_yaw_joint": 0.3},
    {"left_hip_pitch_joint": -0.3, "right_shoulder_pitch_joint": -0.4, "waist_yaw_joint": -0.3},
    {"left_hip_pitch_joint": 0.0, "right_shoulder_pitch_joint": 0.0, "waist_yaw_joint": 0.0},
]

# Образцы для вариантов B и C: проверяют сами проверки, на образце решения занятия.
REFERENCE_B = [
    {"left_hip_pitch_joint": 0.0, "right_hip_pitch_joint": 0.0, "left_knee_joint": 0.0, "right_knee_joint": 0.0},
    {"left_hip_pitch_joint": -0.5, "right_hip_pitch_joint": -0.5, "left_knee_joint": 0.9, "right_knee_joint": 0.9},
    {"left_hip_pitch_joint": -0.9, "right_hip_pitch_joint": -0.9, "left_knee_joint": 1.5, "right_knee_joint": 1.5},
    {"left_hip_pitch_joint": 0.0, "right_hip_pitch_joint": 0.0, "left_knee_joint": 0.0, "right_knee_joint": 0.0},
]
_REACH = {"left_shoulder_pitch_joint": -1.0, "left_shoulder_roll_joint": 0.4, "left_elbow_joint": 0.9}
REFERENCE_C = [
    {k: 0.0 for k in _REACH},
    {k: 0.5 * v for k, v in _REACH.items()},
    dict(_REACH),
    {k: 0.0 for k in _REACH},
]


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_solution():
    return load_module(solution_path(SAMPLE), "final_solution")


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


def joint_adr(model, name):
    import mujoco

    return model.jnt_qposadr[mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, name)]


def body_track(model, data, qpos, body):
    """Положение звена в мировых координатах для каждого кадра qpos, м: массив (n, 3)."""
    import mujoco

    bid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, body)
    points = []
    for q in qpos:
        data.qpos[:] = q
        mujoco.mj_forward(model, data)
        points.append(data.xpos[bid].copy())
    return np.array(points)


def check_wave(model, data, times, qpos):
    hand = body_track(model, data, qpos, "right_wrist_yaw_link")
    shoulder = body_track(model, data, qpos, "right_shoulder_yaw_link")
    above = (hand[:, 2] - shoulder[:, 2]) >= WAVE_HEIGHT
    assert above.any(), f"вариант A: правая кисть должна подняться выше плеча хотя бы на {WAVE_HEIGHT} м"
    xy = hand[above][:, :2]
    path = np.linalg.norm(np.diff(xy, axis=0), axis=1).sum()
    assert path >= WAVE_PATH, f"вариант A: поднятая рука почти не двигается ({path:.2f} м), нужно помахать: {WAVE_PATH} м и больше"


def check_squat(model, data, times, qpos):
    left, right = (qpos[:, joint_adr(model, f"{s}_knee_joint")] for s in ("left", "right"))
    assert left.max() >= SQUAT_KNEE and right.max() >= SQUAT_KNEE, (
        f"вариант B: оба колена должны согнуться не меньше чем на {SQUAT_KNEE} рад "
        f"(сейчас {left.max():.2f} и {right.max():.2f} рад)"
    )
    assert np.abs(left - right).max() <= SQUAT_ASYMMETRY, "вариант B: колени сгибаются по-разному, приседание должно быть симметричным"


def check_reach(model, data, times, qpos):
    hand = body_track(model, data, qpos, "left_wrist_yaw_link")
    best = np.linalg.norm(hand - REACH_TARGET, axis=1).min()
    assert best <= REACH_TOL, f"вариант C: левая кисть подошла к точке {REACH_TARGET.tolist()} только на {best:.3f} м, нужно {REACH_TOL} м"


VARIANT_CHECKS = {"A": check_wave, "B": check_squat, "C": check_reach}


def run(solution, model, data, waypoints, segment):
    times, qpos = solution.follow_trajectory(model, data, waypoints, segment, KP, KD)
    total = segment * (len(waypoints) - 1)
    assert len(times) == len(qpos) and qpos.shape[1] == model.nq, "верните времена (n,) и кадры qpos (n, nq)"
    assert data.time == pytest.approx(total, abs=0.01), "время симуляции должно вырасти на segment_time на каждый переход"
    assert not np.isnan(qpos).any(), "в углах появились NaN: симуляция разошлась, проверьте kd и обрезку момента"
    assert np.diff(times).max() < 0.05, "кадры должны идти примерно каждые 0,02 с"
    return np.asarray(times), np.asarray(qpos)


def check_motion(model, data, times, qpos, waypoints, segment):
    """Общие требования ко всем вариантам: позы достигнуты, движение плавное, корпус закреплён."""
    for joint in waypoints[0]:
        adr = joint_adr(model, joint)
        for k, pose in enumerate(waypoints):
            i = int(np.argmin(abs(times - k * segment)))
            assert abs(qpos[i, adr] - pose[joint]) < NODE_TOL, (
                f"{joint}: в момент {k * segment:.1f} с угол {qpos[i, adr]:.3f} рад, нужен {pose[joint]} рад"
            )
        assert np.abs(np.diff(qpos[:, adr])).max() < SMOOTH_TOL, f"{joint}: рывок, движение должно быть плавным"
    assert np.abs(qpos[:, :3] - qpos[0, :3]).max() < 0.01, "корпус должен быть закреплён"


def test_project_declaration(solution):
    assert getattr(solution, "VARIANT", "") in VARIANT_CHECKS, "в VARIANT нужна одна из букв: 'A', 'B' или 'C'"
    waypoints, segment = solution.WAYPOINTS, solution.SEGMENT_TIME
    assert len(waypoints) >= MIN_POSES, f"нужно не меньше {MIN_POSES} поз, сейчас {len(waypoints)}"
    assert SEGMENT_RANGE[0] <= segment <= SEGMENT_RANGE[1], f"SEGMENT_TIME от {SEGMENT_RANGE[0]} до {SEGMENT_RANGE[1]} с"
    assert segment * (len(waypoints) - 1) <= MAX_TOTAL_TIME, f"движение длиннее {MAX_TOTAL_TIME} с"
    assert all(set(w) == set(waypoints[0]) for w in waypoints), "во всех позах должны быть одни и те же суставы"
    assert len(waypoints[0]) >= 2, "в позах нужно не меньше 2 суставов"
    assert all(abs(w[j] - waypoints[0][j]) <= NODE_TOL for w in waypoints[-1:] for j in w), "последняя поза должна быть равна первой"


def test_poses_inside_joint_limits(solution):
    import mujoco

    model, _ = load_g1()
    for pose in solution.WAYPOINTS:
        for joint, angle in pose.items():
            j = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, joint)
            assert j >= 0, f"в модели нет сустава {joint}"
            low, high = model.jnt_range[j]
            assert low - LIMIT_TOL <= angle <= high + LIMIT_TOL, f"{joint}: угол {angle} рад вне диапазона [{low:.2f}; {high:.2f}]"


def test_my_motion(solution):
    model, data = load_g1()
    variant = getattr(solution, "VARIANT", "")
    if variant not in VARIANT_CHECKS:
        pytest.fail("в VARIANT нужна одна из букв: 'A', 'B' или 'C'")
    times, qpos = run(solution, model, data, solution.WAYPOINTS, solution.SEGMENT_TIME)
    check_motion(model, data, times, qpos, solution.WAYPOINTS, solution.SEGMENT_TIME)
    VARIANT_CHECKS[variant](model, data, times, qpos)


def test_follow_trajectory_on_other_joints(solution):
    model, data = load_g1()
    times, qpos = run(solution, model, data, HIDDEN_CASE, 1.0)
    check_motion(model, data, times, qpos, HIDDEN_CASE, 1.0)


def test_unknown_joint_is_reported(solution):
    model, data = load_g1()
    with pytest.raises(Exception):
        solution.follow_trajectory(model, data, [{"нет_такого": 0.0}, {"нет_такого": 1.0}], 0.1, KP, KD)


@pytest.mark.parametrize("variant, waypoints", [("B", REFERENCE_B), ("C", REFERENCE_C)])
def test_variant_checks_accept_reference(variant, waypoints):
    """Проверки вариантов B и C не должны быть строже реальных движений: гоняем их на образцовой функции."""
    sample = load_module(sample_path(SAMPLE), "final_sample")
    model, data = load_g1()
    times, qpos = run(sample, model, data, waypoints, 1.0)
    VARIANT_CHECKS[variant](model, data, times, qpos)


def test_variant_checks_reject_empty_motion():
    """Неподвижный робот не проходит ни один вариант."""
    sample = load_module(sample_path(SAMPLE), "final_sample_idle")
    model, data = load_g1()
    still = [{"right_elbow_joint": 0.0, "left_knee_joint": 0.0}] * 4
    times, qpos = run(sample, model, data, still, 1.0)
    for check in VARIANT_CHECKS.values():
        with pytest.raises(AssertionError):
            check(model, data, times, qpos)
