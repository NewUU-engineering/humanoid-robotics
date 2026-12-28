"""Автопроверка задания занятия 1: таблица суставов ноги или руки.

Путь к таблице берётся из STUDENT_SOLUTION; без неё проверяется образец SOLUTIONS_DIR/lesson01/table.md (без SOLUTIONS_DIR тесты пропускаются).
Запуск для студента: uv run python tools/grade.py 1 путь/к/table.md
"""

import os
import re
from pathlib import Path

import pytest
from _samples import sample_path, solution_path

ROOT = Path(__file__).resolve().parents[2]
RANGE_TOL = 0.01  # рад: в таблице два знака после запятой, округление даёт до 0.005
FORCE_TOL = 0.5  # Н·м: в модели пределы целые
LIMBS = {"leg": ("hip", "knee", "ankle"), "arm": ("shoulder", "elbow", "wrist")}


def table_path() -> Path:
    return solution_path("lesson01/table.md")


def parse_table(text: str):
    """Строки Markdown-таблицы -> [(сустав, мин, макс, привод, момент)]. Заголовок и разделитель пропускаются."""
    rows = []
    for line in text.splitlines():
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if not line.strip().startswith("|") or len(cells) != 5:
            continue
        try:
            lo, hi, force = (float(cells[i].replace(",", ".")) for i in (1, 2, 4))
        except ValueError:
            continue
        rows.append((cells[0], lo, hi, cells[3], force))
    return rows


def expected_rows(model, side, limb):
    import mujoco

    rows = []
    for j in range(model.njnt):
        name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, j)
        if name.startswith(side + "_") and name.split("_")[1] in LIMBS[limb] and name.endswith("_joint"):
            act = next(i for i in range(model.nu) if model.actuator_trnid[i][0] == j)
            lo, hi = model.jnt_range[j]
            rows.append(
                (name, lo, hi, mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, act), model.actuator_forcerange[act][1])
            )
    return rows


def render(rows) -> str:
    return "\n".join(f"| {n} | {lo:.2f} | {hi:.2f} | {a} | {f:.0f} |" for n, lo, hi, a, f in rows)


@pytest.fixture(scope="module")
def model():
    pytest.importorskip("mujoco")
    from g1course.model import default_model_path, load_model

    if not default_model_path().exists():
        import subprocess
        import sys

        done = subprocess.run([sys.executable, str(ROOT / "lessons" / "00-setup" / "fetch_model.py")], capture_output=True)
        if done.returncode != 0 and os.environ.get("CI"):
            pytest.fail("Не удалось скачать модель G1 в CI: " + done.stdout.decode(errors="replace"))
    if not default_model_path().exists():
        pytest.skip("G1 не скачана: python lessons/00-setup/fetch_model.py")
    return load_model()[0]


def check(model, text):
    """Вернуть список замечаний по таблице; пустой список — таблица верна."""
    rows = parse_table(text)
    if not rows:
        return ["В файле нет таблицы с 5 столбцами: сустав | мин, рад | макс, рад | привод | момент, Н·м."]
    names = [r[0] for r in rows]
    parts = names[0].split("_")
    side = parts[0]
    limb = next((k for k, v in LIMBS.items() if len(parts) > 1 and parts[1] in v), None)
    if side not in ("left", "right") or limb is None:
        return [f"Не удалось понять, какая конечность в таблице: первый сустав «{names[0]}»."]
    want = {r[0]: r for r in expected_rows(model, side, limb)}
    problems = []
    for dup in sorted({n for n in names if names.count(n) > 1}):
        problems.append(f"Сустав {dup} записан в таблице несколько раз.")
    if len({n.split("_")[0] for n in names}) > 1:
        problems.append("В таблице суставы разных сторон: оставьте одну конечность (первый сустав задаёт, какую).")
    for missing in sorted(set(want) - set(names)):
        problems.append(f"Не хватает сустава {missing}.")
    for name, lo, hi, act, force in rows:
        if name not in want:
            problems.append(f"Сустава {name} нет в этой конечности модели (или имя написано с ошибкой).")
            continue
        _, wlo, whi, wact, wforce = want[name]
        if abs(lo - wlo) > RANGE_TOL or abs(hi - whi) > RANGE_TOL:
            problems.append(f"{name}: диапазон должен быть [{wlo:.2f}; {whi:.2f}] рад, а в таблице [{lo}; {hi}].")
        if act != wact:
            problems.append(f"{name}: привод должен называться {wact}, а в таблице {act}.")
        if abs(force - wforce) > FORCE_TOL:
            problems.append(f"{name}: предел момента {wforce:.0f} Н·м, а в таблице {force}.")
    return problems


def test_table(model):
    path = table_path()
    assert path.exists(), f"Файл с таблицей не найден: {path}"
    problems = check(model, path.read_text(encoding="utf-8"))
    assert not problems, "\n".join(problems)


@pytest.mark.parametrize("side,limb", [("right", "leg"), ("left", "arm"), ("right", "arm")])
def test_checker_accepts_any_limb(model, side, limb):
    """Проверяющий принимает верную таблицу любой конечности, в том числе той, которой нет в образце."""
    assert check(model, render(expected_rows(model, side, limb))) == []


def test_checker_rejects_wrong_range_and_missing_joint(model):
    rows = expected_rows(model, "right", "arm")
    name, lo, hi, act, force = rows[1]
    broken = rows[:1] + [(name, -hi, -lo, act, force)] + rows[2:-1]  # знак перепутан, последний сустав потерян
    problems = check(model, render(broken))
    assert any("диапазон" in p for p in problems)
    assert any("Не хватает" in p for p in problems)


def test_checker_rejects_duplicates_and_mixed_sides(model):
    rows = expected_rows(model, "right", "leg")
    assert any("несколько раз" in p for p in check(model, render(rows + rows[:1])))
    mixed = rows[:2] + expected_rows(model, "left", "leg")[2:]
    assert any("разных сторон" in p for p in check(model, render(mixed)))


def test_sample_answer_names_narrowest_joint(model):
    """Фраза «самый узкий диапазон … `сустав`» в образце называет сустав, который самый узкий в модели."""
    text = sample_path("lesson01/table.md").read_text(encoding="utf-8")
    named = re.findall(r"[Сс]амый узкий диапазон[^`\n]*`([^`]+)`", text)
    expected = [
        min(expected_rows(model, side, limb), key=lambda r: r[2] - r[1])[0]
        for side, limb in [("left", "leg"), ("right", "leg"), ("left", "arm")]
    ]
    assert named == expected
