"""Проверка окружения: загружает модель G1 и печатает число суставов.

Заготовка, дорабатывает задача 2: понятные сообщения об ошибках для каждой ОС,
проверка версий из requirements.txt.

Запуск: python lessons/00-setup/check_env.py
"""

import sys


def main() -> int:
    try:
        import mujoco
    except ImportError:
        print("Пакет mujoco не установлен. См. занятие 0 на сайте курса: там установка для Windows, macOS и Linux.")
        return 1

    from g1course.model import default_model_path, load_model

    print("Python:", sys.version.split()[0])
    print("MuJoCo:", mujoco.__version__)
    print("Модель:", default_model_path())

    try:
        model, _data = load_model()
    except FileNotFoundError as err:
        print(err)
        return 1

    # njnt включает свободный сустав корпуса, если он есть в модели.
    print("Суставов (njnt):", model.njnt)
    print("Приводов (nu):", model.nu)
    print("Окружение готово.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
