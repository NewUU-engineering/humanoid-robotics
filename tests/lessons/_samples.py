"""Общий поиск образцов решений для автопроверок.

Образцы лежат в закрытом репозитории humanoid-robotics-solutions, не в этом.
Путь к его клону задаёт переменная SOLUTIONS_DIR. Решение студента задаёт STUDENT_SOLUTION.
Если не задана ни одна из них, проверка образца пропускается через pytest.skip.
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
    """Путь к образцу SOLUTIONS_DIR/<relative>; без SOLUTIONS_DIR или без файла тест пропускается."""
    root = os.environ.get("SOLUTIONS_DIR")
    if not root:
        pytest.skip("образцы решений не подключены: задайте SOLUTIONS_DIR (клон закрытого репозитория) или STUDENT_SOLUTION")
    path = Path(root) / relative
    if not path.exists():
        pytest.skip(f"в SOLUTIONS_DIR нет файла {relative}: проверьте путь {root}")
    return path
