# Курс по гуманоидной робототехнике

Онлайн-курс: работа с гуманоидным роботом Unitree G1 в симуляторе MuJoCo, по шагам от простого к сложному. Всё выполняется на своём компьютере, видеокарта NVIDIA не нужна.

Для кого: студенты 1–2 курса технических специальностей и инженеры, которые знают Python.

## С чего начать

1. Входные требования: `docs/prerequisites.md`.
2. Порядок занятий и результаты обучения: `docs/syllabus.md`.
3. Установка: занятие 0 в `docs/lessons/` (его пишет задача 2).
4. Оценивание: `docs/grading.md`.

## Для разработчиков курса

```
uv sync
uv run pytest
```

Модель G1 берётся из MuJoCo Menagerie (каталог `unitree_g1`). Клон лежит в `third_party/mujoco_menagerie` или по пути из переменной `G1_MODEL_PATH`. Закреплённый коммит добавит задача 2.

Преподавателю: `docs/teacher.md`.

## Сайт курса

Сайт собирается из `docs/` на шаблоне документации NewUU (MkDocs Material) и публикуется на GitHub Pages: https://newuu-engineering.github.io/humanoid-robotics/. Русские страницы лежат без суффикса, английские рядом как `*.en.md`.

```
uv sync
uv run mkdocs serve          # сайт на http://127.0.0.1:8000, обновляется при правке
uv run mkdocs build --strict # сборка, как в CI: битые ссылки становятся ошибками
```

Без uv: `pip install -r requirements.txt`, затем `mkdocs serve`.

Перед pull request запустите `./check.sh`: он проверяет страницы курса (`tools/check_course.py`), собирает сайт и прогоняет тесты. Как писать страницы и что можно менять в теме: `CONTRIBUTING.md` и `DESIGN-DECISIONS.md`.
