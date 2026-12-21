"""Проверки структуры курса. Работают без mujoco и без модели G1."""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "lessons"
REQUIRED_SECTIONS = [
    "## Цели",
    "## Материал",
    "## Практика",
    "## Задание",
    "## Критерии оценки",
    "## Время",
]


def lesson_dirs():
    return sorted(
        p for p in LESSONS.iterdir()
        if p.is_dir() and not p.name.startswith((".", "_"))
    )


def test_first_and_final_lessons_exist():
    names = [p.name for p in lesson_dirs()]
    assert "00-setup" in names
    assert "final" in names


@pytest.mark.parametrize("lesson", lesson_dirs(), ids=lambda p: p.name)
def test_lesson_readme_has_required_sections(lesson):
    readme = lesson / "README.md"
    assert readme.exists(), f"нет {readme}"
    text = readme.read_text(encoding="utf-8")
    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    assert not missing, f"{lesson.name}: нет разделов {missing}"


def test_syllabus_lists_every_lesson():
    text = (ROOT / "docs" / "syllabus.md").read_text(encoding="utf-8")
    for lesson in lesson_dirs():
        assert lesson.name in text, f"{lesson.name} нет в docs/syllabus.md"


def test_default_model_path_points_to_xml(monkeypatch):
    monkeypatch.delenv("G1_MODEL_PATH", raising=False)
    from g1course.model import default_model_path

    path = default_model_path()
    assert path.suffix == ".xml"
    assert "unitree_g1" in path.parts
