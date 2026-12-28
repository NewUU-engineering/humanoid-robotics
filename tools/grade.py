"""Автопроверка решения студента по номеру занятия.

Запуск: uv run python tools/grade.py 3 путь/к/assignment.py

Соглашение: тест tests/lessons/test_lessonNN.py берёт путь к решению
из переменной STUDENT_SOLUTION. Без неё тест берёт образец из каталога SOLUTIONS_DIR
(клон закрытого репозитория с образцами), а если и она не задана, пропускается.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Автопроверка задания")
    parser.add_argument("lesson", type=int, help="номер занятия, например 3")
    parser.add_argument("solution", help="путь к файлу решения студента")
    args = parser.parse_args(argv)

    test_file = ROOT / "tests" / "lessons" / f"test_lesson{args.lesson:02d}.py"
    if not test_file.exists():
        print(f"Для занятия {args.lesson} автопроверки нет: {test_file}")
        return 2

    solution = Path(args.solution).resolve()
    if not solution.exists():
        print(f"Файл решения не найден: {solution}")
        return 2

    env = os.environ.copy()
    env["STUDENT_SOLUTION"] = str(solution)
    cmd = [sys.executable, "-m", "pytest", str(test_file), "-q"]
    return subprocess.call(cmd, env=env, cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main())
