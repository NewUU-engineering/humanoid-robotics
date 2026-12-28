"""Запуск готовой политики ходьбы для G1 (занятие 7). Работает на процессоре, видеокарта и PyTorch не нужны.

Политика: `deploy/pre_train/g1/motion.pt` из репозитория unitree_rl_gym (Unitree Robotics, лицензия BSD 3-Clause).
Это нейросеть LSTM(47 → 64) → Linear(64 → 32) → ELU → Linear(32 → 12). Файл `.pt` — zip-архив
с весами в сыром виде, поэтому мы читаем его напрямую и считаем сеть на NumPy.
Скачивает политику `lessons/07-walking/fetch_policy.py`.

Политику обучали на 12 суставах ног. Остальные 17 суставов G1 (поясница, руки) мы держим в нулевой позе
собственным PD-регулятором.
"""

from __future__ import annotations

import math
import zipfile
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
POLICY_RELATIVE = Path("third_party/unitree_rl_gym/deploy/pre_train/g1/motion.pt")

# Всё ниже взято из deploy/deploy_mujoco/configs/g1.yaml того же коммита.
DEFAULT_ANGLES = np.array([-0.1, 0.0, 0.0, 0.3, -0.2, 0.0] * 2)  # рад, поза «действие = 0»
KP = np.array([100.0, 100.0, 100.0, 150.0, 40.0, 40.0] * 2)  # Н·м/рад
KD = np.array([2.0, 2.0, 2.0, 4.0, 2.0, 2.0] * 2)  # Н·м·с/рад
ACTION_SCALE = 0.25
CMD_SCALE = np.array([2.0, 2.0, 0.25])
ANG_VEL_SCALE = 0.25
DOF_VEL_SCALE = 0.05
GAIT_PERIOD = 0.8  # с, период шага: политика видит его как sin и cos фазы
CONTROL_DECIMATION = 10  # шагов физики (по 0,002 с) на один шаг политики: 50 Гц

# Удержание не-ножных суставов (поясница и руки).
HOLD_KP = 200.0
HOLD_KD = 10.0
START_HEIGHT = 0.78  # м, высота таза при старте
FALL_HEIGHT = 0.4  # м: таз ниже — робот упал

# Пределы команд: обучение шло на диапазоне ±1, но уверенно робот идёт на меньших скоростях.
MAX_VX = 0.6  # м/с
MAX_VY = 0.3  # м/с
MAX_WZ = 0.8  # рад/с


def default_policy_path() -> Path:
    return REPO_ROOT / POLICY_RELATIVE


class LstmPolicy:
    """Нейросеть политики на NumPy. Хранит состояние LSTM между вызовами."""

    # Номера файлов с весами внутри архива .pt (порядок из data.pkl) и их формы.
    _TENSORS = {
        "w1": (2, (32, 64)),
        "b1": (3, (32,)),
        "w2": (4, (12, 32)),
        "b2": (5, (12,)),
        "w_ih": (6, (256, 47)),
        "w_hh": (7, (256, 64)),
        "b_ih": (8, (256,)),
        "b_hh": (9, (256,)),
    }

    def __init__(self, path: str | Path | None = None):
        path = Path(path) if path else default_policy_path()
        if not path.exists():
            raise FileNotFoundError(
                f"Политика не найдена: {path}. Скачайте её: python lessons/07-walking/fetch_policy.py"
            )
        with zipfile.ZipFile(path) as archive:
            for name, (index, shape) in self._TENSORS.items():
                raw = archive.read(f"policy_lstm_1/data/{index}")
                setattr(self, name, np.frombuffer(raw, dtype="<f4").reshape(shape).astype(np.float64))
        self.reset()

    def reset(self) -> None:
        self.h = np.zeros(64)
        self.c = np.zeros(64)

    def __call__(self, obs: np.ndarray) -> np.ndarray:
        """47 чисел наблюдения → 12 действий."""
        gates = self.w_ih @ obs + self.b_ih + self.w_hh @ self.h + self.b_hh
        i, f, g, o = np.split(gates, 4)
        sigmoid = lambda x: 1.0 / (1.0 + np.exp(-x))
        self.c = sigmoid(f) * self.c + sigmoid(i) * np.tanh(g)
        self.h = sigmoid(o) * np.tanh(self.c)
        hidden = self.w1 @ self.h + self.b1
        hidden = np.where(hidden > 0, hidden, np.expm1(hidden))  # ELU
        return self.w2 @ hidden + self.b2


def gravity_in_body(quat: np.ndarray) -> np.ndarray:
    """Направление силы тяжести в системе корпуса (из кватерниона w, x, y, z)."""
    w, x, y, z = quat
    return np.array([2 * (-z * x + w * y), -2 * (z * y + w * x), 1 - 2 * (w * w + z * z)])


def yaw_of(quat: np.ndarray) -> float:
    """Курс робота, рад: 0 — вдоль оси x, положительный — против часовой стрелки."""
    w, x, y, z = quat
    return math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))


def clip_command(cmd) -> np.ndarray:
    """Обрезать команду (vx, vy, wz) до пределов, на которых робот ходит устойчиво."""
    vx, vy, wz = cmd
    return np.array(
        [np.clip(vx, -MAX_VX, MAX_VX), np.clip(vy, -MAX_VY, MAX_VY), np.clip(wz, -MAX_WZ, MAX_WZ)]
    )


class Walker:
    """G1 из Menagerie, идущий по командам скорости.

    Команда `(vx, vy, wz)` задаётся в системе корпуса: vx — вперёд (м/с), vy — влево (м/с),
    wz — поворот против часовой стрелки (рад/с). Один вызов `step` — 0,02 с симуляции.
    """

    def __init__(self, model, data, policy: LstmPolicy | None = None):
        import mujoco

        self._mujoco = mujoco
        self.model, self.data = model, data
        self.policy = policy or LstmPolicy()
        self._prepare_model()
        self.reset()

    def _prepare_model(self) -> None:
        model = self.model
        # Приводы Menagerie позиционные. Нам нужен момент напрямую: усиление 1, смещение 0,
        # и без ограничения управляющего сигнала углами сустава. Предел момента остаётся.
        model.actuator_gainprm[:, 0] = 1.0
        model.actuator_gainprm[:, 1:3] = 0.0
        model.actuator_biasprm[:, :3] = 0.0
        model.actuator_ctrllimited[:] = 0
        # Трение и демпфирование в суставах, как в модели, на которой училась политика.
        model.dof_damping[6:] = 0.001
        model.dof_frictionloss[6:] = 0.1

    def reset(self) -> None:
        """Поставить робота в начальную позу и обнулить память политики."""
        mj, model, data = self._mujoco, self.model, self.data
        mj.mj_resetData(model, data)
        data.qpos[2] = START_HEIGHT
        data.qpos[3] = 1.0
        data.qpos[7:19] = DEFAULT_ANGLES
        self._hold = np.zeros(17)
        self.policy.reset()
        self.action = np.zeros(12)
        self.target = DEFAULT_ANGLES.copy()
        self.steps = 0
        mj.mj_forward(model, data)

    @property
    def time(self) -> float:
        return float(self.data.time)

    def pose(self) -> tuple[float, float, float]:
        """Положение таза на полу: (x, y, курс). x и y в метрах, курс в радианах."""
        q = self.data.qpos
        return float(q[0]), float(q[1]), yaw_of(q[3:7])

    @property
    def fallen(self) -> bool:
        return bool(self.data.qpos[2] < FALL_HEIGHT)

    def _observation(self, cmd: np.ndarray) -> np.ndarray:
        data = self.data
        phase = (self.steps * CONTROL_DECIMATION * self.model.opt.timestep % GAIT_PERIOD) / GAIT_PERIOD
        return np.concatenate(
            [
                data.qvel[3:6] * ANG_VEL_SCALE,
                gravity_in_body(data.qpos[3:7]),
                cmd * CMD_SCALE,
                data.qpos[7:19] - DEFAULT_ANGLES,
                data.qvel[6:18] * DOF_VEL_SCALE,
                self.action,
                [math.sin(2 * math.pi * phase), math.cos(2 * math.pi * phase)],
            ]
        )

    def step(self, cmd=(0.0, 0.0, 0.0)) -> None:
        """Пройти 0,02 с с командой cmd = (vx, vy, wz). Команда обрезается до безопасных пределов."""
        cmd = clip_command(cmd)
        data = self.data
        self.action = self.policy(self._observation(cmd))
        self.target = self.action * ACTION_SCALE + DEFAULT_ANGLES
        for _ in range(CONTROL_DECIMATION):
            tau = np.empty(self.model.nu)
            tau[:12] = (self.target - data.qpos[7:19]) * KP - data.qvel[6:18] * KD
            tau[12:] = (self._hold - data.qpos[19:36]) * HOLD_KP - data.qvel[18:35] * HOLD_KD
            data.ctrl[:] = tau
            self._mujoco.mj_step(self.model, data)
        self.steps += 1

    def run(self, cmd, seconds: float) -> None:
        """Идти с постоянной командой `seconds` секунд или пока робот не упадёт."""
        for _ in range(round(seconds / (CONTROL_DECIMATION * self.model.opt.timestep))):
            if self.fallen:
                break
            self.step(cmd)
