"""Проверки структуры курса. Работают без mujoco и без модели G1."""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
# Код для студентов и преподавателя. Тексты занятий лежат в docs/lessons/,
# их проверяет tools/check_course.py.
CODE_FILES = [
    "lessons/00-setup/check_env.py",
    "lessons/03-pd-control/assignment.py",
    "lessons/07-walking/assignment.py",
    "lessons/06-balance/assignment.py",
    "lessons/06-balance/practice.ipynb",
    "lessons/06-balance/practice.en.ipynb",
    "lessons/05-trajectories/assignment.py",
    "lessons/04-kinematics/assignment.py",
    "src/g1course/model.py",
    "src/g1course/walking.py",
    "tools/grade.py",
]
SITE_PAGES = ["index.md", "course.md", "syllabus.md", "grading.md", "prerequisites.md", "teacher.md"]


@pytest.mark.parametrize("path", CODE_FILES)
def test_code_file_exists(path):
    assert (ROOT / path).is_file(), f"нет {path}"


def test_site_config_exists():
    assert (ROOT / "mkdocs.yml").is_file(), "нет mkdocs.yml: сайт курса не соберётся"


@pytest.mark.parametrize("page", SITE_PAGES)
def test_site_page_is_in_the_menu(page):
    """Меню строится из файлов: страница попадает в него, если она есть и у неё есть заголовок."""
    path = ROOT / "docs" / page
    assert path.is_file(), f"нет docs/{page}"
    first = path.read_text(encoding="utf-8").lstrip().splitlines()[0]
    assert first.startswith("# "), f"docs/{page}: первая строка должна быть заголовком «# »"


def test_default_model_path_points_to_xml(monkeypatch):
    monkeypatch.delenv("G1_MODEL_PATH", raising=False)
    from g1course.model import default_model_path

    path = default_model_path()
    assert path.suffix == ".xml"
    assert "unitree_g1" in path.parts


RU_NOTEBOOKS = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "lessons").glob("*/practice.ipynb"))


@pytest.mark.parametrize("notebook", RU_NOTEBOOKS)
def test_notebook_has_english_version(notebook):
    """Английский текст занятия ссылается на practice.en.ipynb: он должен быть и быть на английском."""
    import json
    import re

    english = ROOT / notebook.replace("practice.ipynb", "practice.en.ipynb")
    assert english.is_file(), f"нет английского ноутбука {english.relative_to(ROOT)}"
    cells = json.loads(english.read_text(encoding="utf-8"))["cells"]
    russian = [line for cell in cells for line in "".join(cell["source"]).splitlines() if re.search("[А-Яа-яЁё]", line)]
    assert not russian, f"в {english.name} остался русский текст: {russian[:3]}"
