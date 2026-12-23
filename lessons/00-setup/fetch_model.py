"""Скачивает модель G1 из MuJoCo Menagerie на закреплённом коммите.

Запуск из корня репозитория: python lessons/00-setup/fetch_model.py
Качается только папка unitree_g1 (около 40 МБ), история Menagerie не нужна.
Результат: third_party/mujoco_menagerie/unitree_g1/scene.xml
"""

import subprocess
import sys
from pathlib import Path

REPO_URL = "https://github.com/google-deepmind/mujoco_menagerie.git"
# Коммит от 22.12.2026. Меняется только вместе с занятием и образцом решения (скил pin-versions).
COMMIT = "0b8773ab17a2472e819ac366cd9f73d4df352435"
TARGET = Path(__file__).resolve().parents[2] / "third_party" / "mujoco_menagerie"


def git(*args: str) -> None:
    subprocess.run(["git", *args], cwd=TARGET, check=True)


def main() -> int:
    scene = TARGET / "unitree_g1" / "scene.xml"
    TARGET.mkdir(parents=True, exist_ok=True)
    try:
        if not (TARGET / ".git").exists():
            git("init", "-q")
            git("remote", "add", "origin", REPO_URL)
        git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", COMMIT)
        git("sparse-checkout", "set", "unitree_g1")
        git("checkout", "-q", "--detach", COMMIT)
    except FileNotFoundError:
        print("Не найдена команда git. Поставьте Git (git-scm.com) и запустите скрипт снова.")
        return 1
    except subprocess.CalledProcessError as err:
        print(f"Команда git не сработала (код {err.returncode}). Проверьте интернет и запустите скрипт снова.")
        return 1
    if not scene.exists():
        print(f"После загрузки нет файла {scene}.")
        return 1
    print(f"Готово: {scene}")
    print(f"Коммит Menagerie: {COMMIT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
