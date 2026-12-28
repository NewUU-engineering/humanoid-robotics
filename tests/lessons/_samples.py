"""Общий поиск образцов решений для автопроверок.

Образцы лежат в закрытом репозитории humanoid-robotics-solutions, не в этом.
Путь к его клону задаёт переменная SOLUTIONS_DIR. Решение студента задаёт STUDENT_SOLUTION.
Если не задана ни одна из них, проверка образца пропускается через pytest.skip.
Если SOLUTIONS_DIR задан, но нужного файла нет (опечатка в пути), тест падает.
"""

import os
from pathlib import Path

import pytest


def solution_path(relative: str) -> Path:
    """Путь к решению: STUDENT_SOLUTION, иначе SOLUTIONS_DIR/<relative>, иначе пропуск теста."""
    student = os.environ.get("STUDENT_SOLUTION")
    if student:
        return Path(student)
    return sample_path(relative)


def sample_path(relative: str) -> Path:
    """Путь к образцу SOLUTIONS_DIR/<relative>; без SOLUTIONS_DIR тест пропускается, а при заданном SOLUTIONS_DIR и отсутствующем файле падает."""
    root = os.environ.get("SOLUTIONS_DIR")
    if not root:
        pytest.skip("образцы решений не подключены: задайте SOLUTIONS_DIR (клон закрытого репозитория) или STUDENT_SOLUTION")
    path = Path(root) / relative
    if not path.exists():
        pytest.fail(f"SOLUTIONS_DIR задан, но файла {relative} в нём нет: проверьте путь {root}")
    return path
