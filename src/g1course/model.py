"""Загрузка модели Unitree G1 из MuJoCo Menagerie.

Заготовка, дорабатывает задача 2: закреплённый коммит Menagerie,
подсказки по установке в тексте ошибки.
"""

from __future__ import annotations

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ENV_VAR = "G1_MODEL_PATH"
DEFAULT_RELATIVE = Path("third_party/mujoco_menagerie/unitree_g1/scene.xml")


def default_model_path() -> Path:
    """Путь к сцене G1: из переменной G1_MODEL_PATH или из third_party/."""
    env = os.environ.get(ENV_VAR)
    if env:
        return Path(env).expanduser()
    return REPO_ROOT / DEFAULT_RELATIVE


def load_model(path: str | Path | None = None):
    """Вернуть (model, data) для сцены G1."""
    import mujoco  # импорт здесь, чтобы тесты структуры работали без mujoco

    model_path = Path(path) if path else default_model_path()
    if not model_path.exists():
        raise FileNotFoundError(
            f"Модель не найдена: {model_path}. "
            f"Скачайте MuJoCo Menagerie или задайте {ENV_VAR}."
        )
    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)
    return model, data
