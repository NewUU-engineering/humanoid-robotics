#!/bin/sh
# Проверки перед pull request. Их же запускает CI.
set -e
found=
if [ -f pyproject.toml ]; then
    found=1
    # Только настоящие ошибки: порядок импортов и стиль не мешают работе.
    uv run --with ruff ruff check --select E4,E7,E9,F .
    uv run --with pytest python -m pytest
fi
if [ -f package.json ]; then
    found=1
    if [ -f package-lock.json ]; then npm ci; else npm install; fi
    npm test
fi
if [ -f tools/check_text.py ]; then
    found=1
    uv run --no-project python tools/check_text.py
fi
if [ -z "$found" ]; then
    echo "Нет pyproject.toml или package.json: добавьте проверки в check.sh" >&2
    exit 1
fi
