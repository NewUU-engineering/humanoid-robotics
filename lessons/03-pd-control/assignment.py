"""Задание занятия 3: PD-регулятор и постановка в позу.

Допишите две функции. Проверка: python tools/grade.py 3 lessons/03-pd-control/assignment.py
Образец решения у преподавателя.
"""

# Готовые помощники занятия: они отключают встроенные приводы G1, закрепляют корпус
# и подают момент на суставы. Читать их полезно, переписывать не нужно.
from g1course.control import hinge_joints, step_with_pinned_base, torque_mode  # noqa: F401


def pd_control(q, dq, q_target, kp, kd, dq_target=0.0):
    """Вернуть момент PD-регулятора для одного сустава, Н·м.

    q, dq       -- текущий угол (рад) и скорость сустава (рад/с)
    q_target    -- нужный угол (рад)
    kp, kd      -- коэффициенты регулятора
    dq_target   -- нужная скорость (рад/с), по умолчанию 0
    """
    raise NotImplementedError("Напишите PD-регулятор")


def hold_pose(model, data, pose, kp, kd, duration):
    """Довести робота до позы и держать её duration секунд симуляции.

    pose -- словарь {имя сустава: угол в радианах}. Суставы, которых нет в pose,
            остаются в том угле, в котором стояли в начале.

    План (подробно в тексте занятия):
      1. torque_mode(model); joints = hinge_joints(model)
         joints[имя] == (адрес в data.qpos, адрес в data.qvel, предел момента)
      2. запомните base = data.qpos[:7].copy()
      3. в цикле на duration / model.opt.timestep шагов:
         для каждого сустава посчитайте момент через pd_control, обрежьте его
         по пределу момента и запишите в data.qfrc_applied[адрес в qvel];
         затем вызовите step_with_pinned_base(model, data, base)
    """
    raise NotImplementedError("Поставьте робота в позу")
