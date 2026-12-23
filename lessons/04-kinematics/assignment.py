"""Задание занятия 4: численная обратная кинематика руки.

Допишите функции. Проверка: python tools/grade.py 4 lessons/04-kinematics/assignment.py
Образец решения у преподавателя.
"""

import mujoco
import numpy as np  # noqa: F401


def hand_position(model, data, body):
    """Вернуть положение начала системы координат звена `body` в мировой системе, м (массив из 3 чисел).

    Не забудьте вызвать mujoco.mj_forward(model, data): без него xpos устарел.
    """
    raise NotImplementedError("Верните положение кисти из данных MuJoCo")


def solve_ik(model, data, target, joints, body, tol=0.005, max_iter=500):
    """Подвести звено `body` к точке `target` (мировые координаты, м), меняя углы суставов `joints`.

    joints   -- список имён суставов руки, например ["left_shoulder_pitch_joint", ...]
    tol      -- остановиться, когда расстояние до точки меньше tol, м
    max_iter -- максимум итераций

    Меняет data.qpos на месте. Возвращает расстояние от звена до точки в конце, м.
    Неизвестное имя сустава или звена сообщите исключением KeyError.

    План (подробно в тексте занятия):
      1. mj_forward, ошибка e = target - положение кисти; если |e| < tol, готово
      2. mujoco.mj_jacBody(model, data, jacp, None, body_id): jacp размера (3, model.nv);
         оставьте столбцы суставов руки: адреса model.jnt_dofadr
      3. шаг dq = Jᵀ (J Jᵀ + λ² I)⁻¹ e, обрежьте шаг, прибавьте к data.qpos
         по адресам model.jnt_qposadr и обрежьте углы по model.jnt_range
    """
    raise NotImplementedError("Напишите обратную кинематику")
