"""Вспомогательные функции для занятия 3: момент на суставы и закреплённый корпус."""

from __future__ import annotations

import mujoco
import numpy as np


# Инерция корпуса, кг и кг·м². Много больше массы робота (около 33 кг).
BASE_ARMATURE = 1.0e6


def torque_mode(model) -> None:
    """Подготовить модель к управлению моментом «напрямую».

    В G1 из Menagerie приводы позиционные: у них уже есть свой встроенный PD-регулятор.
    Мы его отключаем (усиление и смещение приводов в ноль), а момент подаём сами через
    `data.qfrc_applied`. Столкновения тоже отключаем: робот «висит» на подвесе,
    ноги не упираются в пол.

    Корпус закрепляем так: свободному суставу корпуса даём огромную инерцию (armature),
    и корпус почти не сдвигается, когда конечности тянут его силами реакции. Просто
    возвращать корпус на место после каждого шага нельзя: за шаг он успевает падать
    вместе с конечностями, и гравитация перестаёт действовать на суставы.
    """
    model.dof_armature[:6] = BASE_ARMATURE
    model.actuator_gainprm[:, :3] = 0.0
    model.actuator_biasprm[:, :3] = 0.0
    model.opt.disableflags |= mujoco.mjtDisableBit.mjDSBL_CONTACT


def hinge_joints(model) -> dict:
    """Вернуть {имя сустава: (адрес в qpos, адрес в qvel, предел момента в Н·м)} для всех шарнирных суставов."""
    result = {}
    for j in range(model.njnt):
        if model.jnt_type[j] != mujoco.mjtJoint.mjJNT_HINGE:
            continue
        name = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, j)
        # Предел момента берём из привода этого сустава.
        limit = np.inf
        for a in range(model.nu):
            if model.actuator_trnid[a][0] == j:
                limit = float(model.actuator_forcerange[a][1])
        result[name] = (int(model.jnt_qposadr[j]), int(model.jnt_dofadr[j]), limit)
    return result


def step_with_pinned_base(model, data, base_qpos) -> None:
    """Один шаг симуляции, после которого корпус возвращён на место и остановлен."""
    mujoco.mj_step(model, data)
    data.qpos[:7] = base_qpos
    data.qvel[:6] = 0.0
