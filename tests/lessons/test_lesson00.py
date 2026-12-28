"""Проверка скрипта окружения занятия 0 на маленькой модели: G1 для теста не нужна."""

import os
import subprocess
import sys
from pathlib import Path

import pytest
from _samples import solution_path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "lessons" / "00-setup" / "check_env.py"
ARM = """<mujoco><worldbody><body><joint name="a" type="hinge"/><geom size="0.1"/>
<body pos="0 0 1"><joint name="b" type="hinge"/><geom size="0.1"/>
<body pos="0 0 1"><joint name="c" type="hinge"/><geom size="0.1"/></body></body></body></worldbody>
<actuator><motor joint="a"/><motor joint="b"/></actuator></mujoco>"""


def run(env_path: Path):
    pytest.importorskip("mujoco")
    env = {**os.environ, "G1_MODEL_PATH": str(env_path)}
    return subprocess.run([sys.executable, "-I", str(SCRIPT)], env=env, capture_output=True, text=True)


def test_prints_joint_and_actuator_count(tmp_path):
    xml = tmp_path / "arm.xml"
    xml.write_text(ARM, encoding="utf-8")
    result = run(xml)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Суставов (njnt): 3" in result.stdout
    assert "Приводов (nu): 2" in result.stdout


def test_missing_model_gives_hint(tmp_path):
    result = run(tmp_path / "нет.xml")
    assert result.returncode == 1
    assert "Модель не найдена" in result.stdout


def test_broken_model_reports_mujoco_version(tmp_path):
    xml = tmp_path / "broken.xml"
    xml.write_text("<mujoco><worldbody><geom type='mesh' mesh='нет'/></worldbody></mujoco>", encoding="utf-8")
    result = run(xml)
    assert result.returncode == 1
    assert "Модель не загрузилась (MuJoCo" in result.stdout


# Отчёт студента: STUDENT_SOLUTION=путь/к/report.txt (вывод check_env.py), иначе образец.
def test_real_g1_counts_match_sample_report():
    """Настоящая G1: запускается, если модель скачана fetch_model.py или задана G1_MODEL_PATH."""
    from g1course.model import default_model_path

    path = default_model_path()
    if not path.exists():
        pytest.skip("G1 не скачана: python lessons/00-setup/fetch_model.py")
    result = run(path)
    assert result.returncode == 0, result.stdout + result.stderr
    sample = solution_path("lesson00/report.txt").read_text(encoding="utf-8")
    for line in sample.splitlines():
        if line.startswith(("MuJoCo:", "NumPy:", "Суставов", "Приводов")):
            assert line in result.stdout


def test_sample_report_matches_script_output_format():
    sample = solution_path("lesson00/report.txt").read_text(encoding="utf-8")
    for key in ("Python:", "MuJoCo:", "Суставов (njnt):", "Приводов (nu):", "Окружение готово."):
        assert key in sample, f"в отчёте нет строки «{key}»: вставьте полный вывод check_env.py"
