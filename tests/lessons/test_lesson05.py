"""Автопроверка занятия 5: траектория по позам.

Путь к решению берётся из STUDENT_SOLUTION, без неё проверяется образец solutions/lesson05/.
Нужна модель G1 (python lessons/00-setup/fetch_model.py), иначе тесты с моделью пропускаются.
Видео (my_motion.gif) оценивает преподаватель; тут проверяется только запись GIF из кадров.
"""

import importlib.util
import os
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]

KP, KD = 200.0, 8.0  # при них образец устойчив на всех суставах G1
SEGMENT = 1.0  # с на переход
# Допуски выбраны по прогону образца (G1 из Menagerie на закреплённом коммите, MuJoCo 4.2.0):
# ошибка в узлах траектории до 0,046 рад, шаг угла за кадр до 0,045 рад. Допуски дают запас.
NODE_TOL = 0.15  # рад: ошибка угла в момент, когда поза должна быть достигнута
SMOOTH_TOL = 0.1  # рад: за один кадр (0,02 с) угол меняется не больше этого

# Движения, которых нет в примере занятия (там правая рука машет).
CASES = {
    "приседание": [
        {"left_hip_pitch_joint": 0.0, "right_hip_pitch_joint": 0.0, "left_knee_joint": 0.0, "right_knee_joint": 0.0},
        {"left_hip_pitch_joint": -0.8, "right_hip_pitch_joint": -0.8, "left_knee_joint": 1.4, "right_knee_joint": 1.4},
        {"left_hip_pitch_joint": 0.0, "right_hip_pitch_joint": 0.0, "left_knee_joint": 0.0, "right_knee_joint": 0.0},
    ],
    "левая рука и поясница": [
        {"left_shoulder_pitch_joint": 0.0, "left_elbow_joint": 0.0, "waist_yaw_joint": 0.0},
        {"left_shoulder_pitch_joint": -1.2, "left_elbow_joint": 1.5, "waist_yaw_joint": 0.3},
        {"left_shoulder_pitch_joint": -0.4, "left_elbow_joint": 0.5, "waist_yaw_joint": -0.3},
        {"left_shoulder_pitch_joint": 0.0, "left_elbow_joint": 0.0, "waist_yaw_joint": 0.0},
    ],
}


def load_solution():
    path = os.environ.get("STUDENT_SOLUTION") or ROOT / "solutions" / "lesson05" / "assignment.py"
    spec = importlib.util.spec_from_file_location("lesson05_solution", path)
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


A = {"x": 0.0, "y": 2.0}
B = {"x": 1.0, "y": -2.0}
C = {"x": 3.0, "y": 0.0}


def test_pose_at_nodes_and_clamping(solution):
    pose = solution.pose_at
    assert pose(0.0, [A, B, C], 2.0) == pytest.approx(A), "в момент 0 нужна первая поза"
    assert pose(2.0, [A, B, C], 2.0) == pytest.approx(B), "в момент segment_time нужна вторая поза"
    assert pose(4.0, [A, B, C], 2.0) == pytest.approx(C), "в конце нужна последняя поза"
    assert pose(-1.0, [A, B, C], 2.0) == pytest.approx(A), "до начала возвращается первая поза"
    assert pose(99.0, [A, B, C], 2.0) == pytest.approx(C), "после конца возвращается последняя поза"


def test_pose_at_is_smooth_between_poses(solution):
    pose = solution.pose_at
    # Середина перехода: smoothstep(0,5) = 0,5, то есть ровно посередине между позами.
    assert pose(1.0, [A, B, C], 2.0) == pytest.approx({"x": 0.5, "y": 0.0})
    # Второй переход, середина: между B и C.
    assert pose(3.0, [A, B, C], 2.0) == pytest.approx({"x": 2.0, "y": -1.0})
    # Четверть перехода: smoothstep(0,25) = 0,15625, а не 0,25 как у прямой линии.
    assert pose(0.5, [A, B, C], 2.0)["x"] == pytest.approx(0.15625), "используйте smoothstep, а не линейную интерполяцию"


def test_pose_at_single_pose(solution):
    assert solution.pose_at(0.7, [A], 1.0) == pytest.approx(A)


def test_pose_at_returns_new_dict(solution):
    result = solution.pose_at(0.0, [A, B], 1.0)
    result["x"] = 100.0
    assert A["x"] == 0.0, "pose_at должна возвращать новый словарь, а не менять позу из списка"


@pytest.mark.parametrize("name", CASES)
def test_follow_trajectory_reaches_every_pose(solution, name):
    import mujoco

    model, data = load_g1()
    waypoints = CASES[name]
    times, qpos = solution.follow_trajectory(model, data, waypoints, SEGMENT, KP, KD)

    total = SEGMENT * (len(waypoints) - 1)
    assert data.time == pytest.approx(total, abs=0.01), "время симуляции должно вырасти на segment_time на переход"
    assert len(times) == len(qpos) and qpos.shape[1] == model.nq, "верните времена (n,) и кадры qpos (n, nq)"
    assert times[0] == pytest.approx(0.0, abs=1e-6) and times[-1] == pytest.approx(total, abs=0.01)
    assert not np.isnan(qpos).any(), "в углах появились NaN: симуляция разошлась, уменьшите kd"
    assert np.diff(times).max() < 0.05, "кадры должны идти примерно каждые 0,02 с"

    for joint in waypoints[0]:
        j = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, joint)
        adr = model.jnt_qposadr[j]
        for k, pose in enumerate(waypoints):
            i = int(np.argmin(abs(times - k * SEGMENT)))
            assert abs(qpos[i, adr] - pose[joint]) < NODE_TOL, (
                f"{joint}: в момент {k * SEGMENT} с угол {qpos[i, adr]:.3f} рад, нужен {pose[joint]} рад"
            )
        steps = np.abs(np.diff(qpos[:, adr]))
        assert steps.max() < SMOOTH_TOL, f"{joint}: рывок {steps.max():.3f} рад за кадр; движение должно быть плавным"


def test_follow_trajectory_keeps_other_joints_and_base(solution):
    import mujoco

    model, data = load_g1()
    start = data.qpos.copy()
    waypoints = [{"left_elbow_joint": 0.0}, {"left_elbow_joint": 1.2}]
    _, qpos = solution.follow_trajectory(model, data, waypoints, SEGMENT, KP, KD)
    elbow = model.jnt_qposadr[mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "left_elbow_joint")]
    moved = np.abs(qpos[-1][7:] - start[7:])
    moved[elbow - 7] = 0.0
    assert moved.max() < NODE_TOL, "суставы, которых нет в позах, должны остаться на месте"
    assert np.abs(qpos[:, :3] - start[:3]).max() < 0.01, "корпус должен быть закреплён"


def test_unknown_joint_is_reported(solution):
    model, data = load_g1()
    try:
        solution.follow_trajectory(model, data, [{"нет_такого": 0.0}, {"нет_такого": 1.0}], 0.1, KP, KD)
    except NotImplementedError:
        pytest.fail("follow_trajectory не написана: заготовка с NotImplementedError не считается решением")
    except Exception:
        return  # любая другая ошибка: неизвестный сустав замечен
    pytest.fail("неизвестное имя сустава должно давать ошибку")


def test_save_gif(tmp_path):
    from PIL import Image

    from g1course.video import save_gif

    frames = [np.full((8, 8, 3), v, dtype=np.uint8) for v in (0, 100, 200)]
    path = save_gif(frames, tmp_path / "x.gif", fps=25)
    with Image.open(path) as gif:
        assert gif.n_frames == 3


def test_render_frames_logic(monkeypatch):
    """Логика render_frames без OpenGL: подменяем Renderer, проверяем позы и число кадров."""
    import mujoco

    from g1course import video

    seen = []

    class FakeRenderer:
        def __init__(self, model, height, width):
            self.shape = (height, width, 3)

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def update_scene(self, data, **kwargs):
            seen.append(data.qpos.copy())

        def render(self):
            return np.zeros(self.shape, dtype=np.uint8)

    monkeypatch.setattr(mujoco, "Renderer", FakeRenderer)
    model, data = load_g1()
    qpos = np.tile(data.qpos, (4, 1))
    qpos[:, 7] = [0.0, 0.1, 0.2, 0.3]
    frames = video.render_frames(model, qpos, width=16, height=8)
    assert len(frames) == 4 and frames[0].shape == (8, 16, 3)
    assert [round(q[7], 2) for q in seen] == [0.0, 0.1, 0.2, 0.3]


def test_render_frames_real():
    """Настоящая отрисовка: нужен OpenGL. Без него (например, в CI) тест пропускается."""
    model, data = load_g1()
    from g1course import video

    try:
        frames = video.render_frames(model, [data.qpos.copy()] * 2, width=64, height=48)
    except Exception as err:  # нет EGL/OSMesa/экрана
        pytest.skip(f"OpenGL недоступен: {type(err).__name__}")
    assert len(frames) == 2 and frames[0].shape == (48, 64, 3) and frames[0].std() > 0
