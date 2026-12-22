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
# Тесты репозитория: структура курса, загрузка модели G1, автопроверки на образцах решений.
if command -v uv >/dev/null 2>&1; then
    uv pip install -q --python .venv/bin/python pytest
else
    .venv/bin/pip install -q pytest
fi
.venv/bin/python -m pytest -q
