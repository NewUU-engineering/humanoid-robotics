"""Проверка окружения: загружает модель G1 и печатает число суставов.

Запуск из корня репозитория: python lessons/00-setup/check_env.py
Код выхода 0 — всё в порядке, 1 — есть проблема (сообщение объясняет, что делать).
"""

import sys
from pathlib import Path

# Позволяет запускать скрипт без установки пакета g1course.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

NEED_PYTHON = (3, 12)


def main() -> int:
    print("Python:", sys.version.split()[0])
    if sys.version_info < NEED_PYTHON:
        print("Нужен Python 3.12 или новее. Поставьте его и создайте окружение заново (занятие 0, шаг установки).")
        return 1

    try:
        import mujoco
        import numpy
    except ImportError as err:
        print(f"Не найден пакет: {err.name}. Активируйте окружение (.venv) и выполните: pip install -r requirements.txt")
        return 1

    from g1course.model import default_model_path, load_model

    print("MuJoCo:", mujoco.__version__)
    print("NumPy:", numpy.__version__)
    print("Модель:", default_model_path())

    try:
        model, _data = load_model()
    except FileNotFoundError as err:
        print(err)
        return 1
    except ValueError as err:  # MuJoCo не смог разобрать XML или найти файлы модели
        print(f"Модель не загрузилась (MuJoCo {mujoco.__version__}): {err}")
        print("Проверьте, что в папке unitree_g1 есть папка assets (запустите fetch_model.py снова)")
        print("и что версия MuJoCo совпадает с requirements.txt.")
        return 1

    # njnt включает свободный сустав корпуса, если он есть в модели.
    print("Суставов (njnt):", model.njnt)
    print("Приводов (nu):", model.nu)
    print("Окружение готово.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
