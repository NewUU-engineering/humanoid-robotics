"""Скачивает готовую политику ходьбы G1 из unitree_rl_gym на закреплённом коммите.

Запуск из корня репозитория: python lessons/07-walking/fetch_policy.py
Качаются только файлы LICENSE и deploy/pre_train/g1/motion.pt (около 150 КБ), история не нужна.
Результат: third_party/unitree_rl_gym/deploy/pre_train/g1/motion.pt
Источник и лицензия: https://github.com/unitreerobotics/unitree_rl_gym (BSD 3-Clause).
"""

import hashlib
import subprocess
import sys
from pathlib import Path

REPO_URL = "https://github.com/unitreerobotics/unitree_rl_gym.git"
# Коммит от 25.07.2025 (последний на момент написания занятия). Меняется только вместе с занятием и образцом решения.
COMMIT = "276801e46c5d433564f24658bac64f254b7d2d4b"
POLICY_SHA256 = "cf668f75b90d1abf73d2b87612a6e76bccc61ff7e083b63582d3f6aaa3c1759d"
TARGET = Path(__file__).resolve().parents[2] / "third_party" / "unitree_rl_gym"
POLICY = TARGET / "deploy" / "pre_train" / "g1" / "motion.pt"


def git(*args: str) -> None:
    subprocess.run(["git", *args], cwd=TARGET, check=True)


def main() -> int:
    TARGET.mkdir(parents=True, exist_ok=True)
    try:
        if not (TARGET / ".git").exists():
            git("init", "-q")
            git("remote", "add", "origin", REPO_URL)
        git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", COMMIT)
        git("sparse-checkout", "set", "--no-cone", "/LICENSE", "/deploy/pre_train/g1/")
        git("checkout", "-q", "--detach", COMMIT)
    except FileNotFoundError:
        print("Не найдена команда git. Поставьте Git (git-scm.com) и запустите скрипт снова.")
        return 1
    except subprocess.CalledProcessError as err:
        print(f"Команда git не сработала (код {err.returncode}). Проверьте интернет и запустите скрипт снова.")
        return 1
    if not POLICY.exists():
        print(f"После загрузки нет файла {POLICY}.")
        return 1
    digest = hashlib.sha256(POLICY.read_bytes()).hexdigest()
    if digest != POLICY_SHA256:
        print(f"Контрольная сумма файла не совпала: {digest}. Удалите папку {TARGET} и запустите скрипт снова.")
        return 1
    print(f"Готово: {POLICY}")
    print(f"Коммит unitree_rl_gym: {COMMIT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
