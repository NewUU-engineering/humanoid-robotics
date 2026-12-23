"""Запись видео из симулятора: кадры из массива поз сохраняются в анимированный GIF."""

from __future__ import annotations

from pathlib import Path

import mujoco
import numpy as np


def render_frames(model, qpos_frames, width: int = 480, height: int = 360, camera: str | int | None = None):
    """Нарисовать кадр для каждой позы из qpos_frames. Нужен OpenGL (на Linux без экрана: MUJOCO_GL=egl).

    Модель при этом не меняется: рисуем на копии данных.
    """
    data = mujoco.MjData(model)
    frames = []
    with mujoco.Renderer(model, height=height, width=width) as renderer:
        for qpos in qpos_frames:
            data.qpos[:] = qpos
            mujoco.mj_forward(model, data)
            if camera is None:
                renderer.update_scene(data)
            else:
                renderer.update_scene(data, camera=camera)
            frames.append(renderer.render().copy())
    return frames


def save_gif(frames, path, fps: float = 25.0) -> Path:
    """Сохранить список кадров (массивы высота×ширина×3, uint8) в GIF с частотой fps кадров/с."""
    from PIL import Image  # Pillow ставится вместе с matplotlib

    if len(frames) == 0:
        raise ValueError("Нет кадров для записи")
    images = [Image.fromarray(np.asarray(f, dtype=np.uint8)) for f in frames]
    path = Path(path)
    # В GIF длительность кадра задаётся в миллисекундах, браузеры округляют её до 10 мс.
    images[0].save(path, save_all=True, append_images=images[1:], duration=round(1000 / fps), loop=0)
    return path


def record_gif(model, qpos_frames, path, fps: float = 25.0, **render_kwargs) -> Path:
    """Нарисовать позы и сохранить GIF одним вызовом."""
    return save_gif(render_frames(model, qpos_frames, **render_kwargs), path, fps)
