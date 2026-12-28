"""Запускает ходьбу G1 по команде скорости. Работает на процессоре, видеокарта NVIDIA не нужна.

Примеры (из корня репозитория):
    python lessons/07-walking/walk.py                       # вперёд 0,5 м/с, 10 с
    python lessons/07-walking/walk.py --vx 0.4 --wz 0.3     # дугой налево
    python lessons/07-walking/walk.py --vx 0.5 --view       # с окном (на macOS: mjpython вместо python)

Команда: --vx скорость вперёд (м/с), --vy скорость влево (м/с), --wz поворот против часовой (рад/с).
Нужны модель и политика: python lessons/00-setup/fetch_model.py и python lessons/07-walking/fetch_policy.py
"""

import argparse
import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from g1course.model import load_model  # noqa: E402
from g1course.walking import CONTROL_DECIMATION, MAX_VX, MAX_VY, MAX_WZ, Walker, clip_command  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Ходьба G1 по команде скорости")
    parser.add_argument("--vx", type=float, default=0.5, help=f"вперёд, м/с (до {MAX_VX})")
    parser.add_argument("--vy", type=float, default=0.0, help=f"влево, м/с (до {MAX_VY})")
    parser.add_argument("--wz", type=float, default=0.0, help=f"поворот против часовой, рад/с (до {MAX_WZ})")
    parser.add_argument("--seconds", type=float, default=10.0, help="сколько секунд симуляции")
    parser.add_argument("--view", action="store_true", help="показывать окно просмотрщика")
    args = parser.parse_args(argv)

    cmd = (args.vx, args.vy, args.wz)
    used = clip_command(cmd)
    if tuple(used) != cmd:
        print(f"Команда {cmd} слишком большая, робот получит {tuple(float(v) for v in used)}.")

    try:
        model, data = load_model()
        walker = Walker(model, data)
    except FileNotFoundError as err:
        print(err)
        return 1

    steps = round(args.seconds / (CONTROL_DECIMATION * model.opt.timestep))
    if args.view:
        import mujoco.viewer

        with mujoco.viewer.launch_passive(model, data) as viewer:
            for _ in range(steps):
                if not viewer.is_running() or walker.fallen:
                    break
                started = time.time()
                walker.step(cmd)
                viewer.sync()
                # Не быстрее реального времени: один шаг — 0,02 с.
                time.sleep(max(0.0, CONTROL_DECIMATION * model.opt.timestep - (time.time() - started)))
    else:
        walker.run(cmd, args.seconds)

    x, y, yaw = walker.pose()
    print(f"Прошло {walker.time:.1f} с симуляции. Таз в точке x = {x:.2f} м, y = {y:.2f} м, курс {math.degrees(yaw):.0f}°.")
    if walker.fallen:
        print("Робот упал.")
        return 1
    print(f"Средняя скорость по прямой: {math.hypot(x, y) / walker.time:.2f} м/с.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
