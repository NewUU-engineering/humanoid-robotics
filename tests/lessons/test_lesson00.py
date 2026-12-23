"""Проверка скрипта окружения занятия 0 на маленькой модели: G1 для теста не нужна."""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "lessons" / "00-setup" / "check_env.py"
ARM = """<mujoco><worldbody><body><joint name="a" type="hinge"/><geom size="0.1"/>
<body pos="0 0 1"><joint name="b" type="hinge"/><geom size="0.1"/>
<body pos="0 0 1"><joint name="c" type="hinge"/><geom size="0.1"/></body></body></body></worldbody>
<actuator><motor joint="a"/><motor joint="b"/></actuator></mujoco>"""


def run(env_path: Path):
    pytest.importorskip("mujoco")
    env = {"PATH": "", "G1_MODEL_PATH": str(env_path)}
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


def test_sample_report_matches_script_output_format():
    sample = (ROOT / "solutions" / "lesson00" / "report.txt").read_text(encoding="utf-8")
    for key in ("Python:", "MuJoCo:", "Суставов (njnt):", "Приводов (nu):", "Окружение готово."):
        assert key in sample
