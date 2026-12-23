"""Открывает модель G1 в интерактивном просмотрщике MuJoCo.

Все системы: python lessons/00-setup/view_g1.py
(на macOS не проверено; если окно не открылось, попробуйте mjpython)
Закройте окно, чтобы выйти.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))


def main() -> int:
    import mujoco.viewer

    from g1course.model import load_model

    try:
        model, data = load_model()
    except FileNotFoundError as err:
        print(err)
        return 1
    mujoco.viewer.launch(model, data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
