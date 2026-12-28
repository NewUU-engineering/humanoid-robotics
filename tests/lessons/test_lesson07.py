"""Автопроверка занятия 7: проведите робота по маршруту.

Путь к решению берётся из STUDENT_SOLUTION, без неё проверяется образец из SOLUTIONS_DIR/lesson07/ (без SOLUTIONS_DIR тесты пропускаются).
Нужны модель G1 (python lessons/00-setup/fetch_model.py) и политика ходьбы
(python lessons/07-walking/fetch_policy.py), иначе тесты с симуляцией пропускаются.
"""

import importlib.util
import math
import os
from pathlib import Path

import pytest
from _samples import solution_path

ROOT = Path(__file__).resolve().parents[2]

# Допуски выбраны по запускам образца (MuJoCo 4.2.0, Menagerie 0b8773a, политика unitree_rl_gym 276801e):
# образец проходит каждый маршрут за 12–19 с симуляции. Цифры предложены автором
# задания и ждут утверждения автора курса.
TOLERANCE = 0.3  # м: точка достигнута
TIMEOUT = 60.0  # с симуляции на весь маршрут

# Маршруты, которых нет в примере занятия (там квадрат 2×2 м против часовой стрелки).
ROUTES = {
    "квадрат по часовой стрелке": [(2.0, 0.0), (2.0, -2.0), (0.0, -2.0), (0.0, 0.0)],
    "зигзаг": [(1.5, 1.0), (3.0, -0.5), (1.5, -1.5)],
    "точка за спиной": [(-1.5, 0.5), (0.0, 1.5)],
}


def load_solution():
    path = solution_path("lesson07/assignment.py")
    spec = importlib.util.spec_from_file_location("lesson07_solution", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def solution():
    pytest.importorskip("mujoco")
    return load_solution()


def make_walker():
    pytest.importorskip("mujoco")
    from g1course.model import default_model_path, load_model
    from g1course.walking import Walker, default_policy_path

    if not default_model_path().exists():
        pytest.skip("G1 не скачана: python lessons/00-setup/fetch_model.py")
    if not default_policy_path().exists():
        pytest.skip("политика не скачана: python lessons/07-walking/fetch_policy.py")
    model, data = load_model()
    return Walker(model, data)


def angle_diff(a, b):
    return math.atan2(math.sin(a - b), math.cos(a - b))


def test_command_turns_toward_target(solution):
    # Цель слева (по +y): поворот против часовой, то есть wz > 0.
    _, _, wz = solution.command_for((0.0, 0.0, 0.0), (0.0, 2.0))
    assert wz > 0, "цель слева от робота: wz должна быть положительной"
    # Цель справа: wz < 0.
    _, _, wz = solution.command_for((0.0, 0.0, 0.0), (0.0, -2.0))
    assert wz < 0, "цель справа от робота: wz должна быть отрицательной"


def test_command_takes_short_way_round(solution):
    # Курс 3,0 рад, цель на курсе -3,0 рад: короткий путь — ещё чуть против часовой (через ±π), wz > 0.
    target = (math.cos(-3.0), math.sin(-3.0))
    _, _, wz = solution.command_for((0.0, 0.0, 3.0), target)
    assert wz > 0, "разность курсов нужно привести к диапазону от -π до π, иначе робот крутится длинным путём"


def test_command_goes_straight_when_aligned(solution):
    vx, vy, wz = solution.command_for((0.0, 0.0, 0.0), (3.0, 0.0))
    assert vx > 0.1, "цель прямо по курсу: нужна скорость вперёд"
    assert abs(wz) < 0.05, "цель прямо по курсу: поворот не нужен"
    assert abs(vy) < 0.05


def test_command_does_not_walk_away(solution):
    vx, _, _ = solution.command_for((0.0, 0.0, 0.0), (-3.0, 0.0))
    assert vx <= 0.05, "цель за спиной: идти вперёд нельзя, сначала разверниться"


@pytest.mark.parametrize("name", ROUTES)
def test_route_is_walked(solution, name):
    walker = make_walker()
    route = ROUTES[name]
    reached = solution.walk_route(walker, route, tolerance=TOLERANCE, timeout=TIMEOUT)
    assert not walker.fallen, f"робот упал на {reached}-й точке маршрута из {len(route)}"
    assert reached == len(route), (
        f"достигнуто {reached} точек из {len(route)} за {walker.time:.0f} с (лимит {TIMEOUT:.0f} с)"
    )
    assert walker.time < TIMEOUT
    x, y, _ = walker.pose()
    assert math.hypot(route[-1][0] - x, route[-1][1] - y) < TOLERANCE + 0.1, "в конце робот должен быть у последней точки"


def test_timeout_is_respected(solution):
    walker = make_walker()
    reached = solution.walk_route(walker, [(50.0, 0.0)], tolerance=TOLERANCE, timeout=5.0)
    assert reached == 0
    assert walker.time < 5.5, "walk_route должна остановиться, когда вышло время timeout"
