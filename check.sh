#!/bin/sh
# Проверки перед pull request. Их же запускает CI.
set -e
# Пакеты сайта ставятся в .venv, она в .gitignore.
if command -v uv >/dev/null 2>&1; then
    [ -d .venv ] || uv venv -q .venv
    uv pip install -q --python .venv/bin/python -r requirements.txt
else
    [ -d .venv ] || python3 -m venv .venv
    .venv/bin/pip install -q -r requirements.txt
fi
.venv/bin/python tools/check_course.py
# --strict: битые ссылки и страницы вне nav становятся ошибками.
.venv/bin/python -m mkdocs build --strict --quiet
# Студент ставит окружение только по requirements.txt: пакет курса должен
# импортироваться и вне pytest (ноутбуки, python lessons/.../assignment.py).
(cd / && "$OLDPWD/.venv/bin/python" -c "import g1course, pytest")
# Тесты репозитория: структура курса, загрузка модели G1, автопроверки на образцах решений.
.venv/bin/python -m pytest -q
