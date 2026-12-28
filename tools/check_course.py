"""Checks a course site: ru/en page pairs, lesson structure, no TODO, alt text for images."""

import re
import sys
from pathlib import Path

# Russian is the default language of the site, English lives next to it as NN-slug.en.md.
HEADINGS = {
    "ru": ["Зачем это вам", "Что вы узнаете", "Практика", "Проверь себя", "Итог"],
    "en": ["Why this matters", "What you will learn", "Practice", "Check yourself", "Summary"],
    "uz": ["Bu sizga nima uchun kerak", "Nimalarni o'rganasiz", "Amaliyot", "O'zingizni tekshiring", "Xulosa"],
}
MAX_OUTCOMES = 7
LESSON = re.compile(r"^\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*(?:\.[a-z]{2})?\.md$")
OTHER_LANGUAGE = re.compile(r"\.[a-z]{2}\.md$")
FENCE = re.compile(r"^(```|~~~).*?^\1", re.MULTILINE | re.DOTALL)
MARKER = re.compile(r"\b(TODO|FIXME|TBD)\b")
NO_ALT = re.compile(r"!\[\s*\]\s*[(\[]")
IMG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
ALT = re.compile(r"\balt\s*=\s*(\"[^\"]*\S[^\"]*\"|'[^']*\S[^']*')", re.IGNORECASE)
# Not published on the site (exclude_docs in mkdocs.yml): factory documents and snippets.
NOT_SITE = ("includes/", "factory/", "PRD.md", "PLAN.md", "HYPOTHESIS.md", "ORIGIN.md", "lesson-template.md")
BULLET = re.compile(r"^(?:[-*+]|\d+\.)\s+\S")


def sections(text: str) -> dict[str, list[str]]:
    """Level-2 heading → its lines, in the order of the page."""
    found: dict[str, list[str]] = {}
    lines: list[str] = []
    for line in FENCE.sub("", text).splitlines():
        if line.startswith("## "):
            lines = found.setdefault(line[3:].strip(), [])
        else:
            lines.append(line)
    return found


def lesson_problems(name: str, text: str, language: str) -> list[str]:
    found = []
    parts = sections(text)
    order = list(parts)
    required = HEADINGS[language]
    for heading in required:
        if heading not in parts:
            found.append(f"{name}: нет раздела «## {heading}»")
    present = [order.index(heading) for heading in required if heading in parts]
    if present != sorted(present):
        found.append(f"{name}: разделы идут не по порядку: {', '.join(required)}")
    learn, practice = required[1], required[2]
    if learn in parts:
        count = sum(bool(BULLET.match(line)) for line in parts[learn])
        if not 1 <= count <= MAX_OUTCOMES:
            found.append(f"{name}: в «{learn}» {count} пунктов, нужно от 1 до {MAX_OUTCOMES}")
    if learn in parts and practice in parts and order.index(practice) - order.index(learn) < 2:
        found.append(f"{name}: между «{learn}» и «{practice}» нет раздела с материалом")
    check = required[3]
    if check in parts and not any(line.lstrip().startswith("???") for line in parts[check]):
        found.append(f"{name}: в «{check}» нет ответов в блоке ??? note")
    return found


def problems(root: Path) -> list[str]:
    docs = root / "docs"
    if not docs.is_dir():
        return ["нет папки docs"]
    found = []
    pages = [
        path
        for path in sorted(docs.rglob("*.md"))
        if not path.relative_to(docs).as_posix().startswith(NOT_SITE)
    ]
    for path in pages:
        name = path.relative_to(root)
        text = path.read_text("utf-8")
        english = path.name.endswith(".en.md")
        pair = path.with_name(
            path.name[: -len(".en.md")] + ".md" if english else path.stem + ".en.md"
        )
        if (english or not OTHER_LANGUAGE.search(path.name)) and not pair.exists():
            language = "русской" if english else "английской"
            found.append(f"{name}: нет {language} страницы {pair.name}")
        if not OTHER_LANGUAGE.search(path.name):
            uzbek = path.with_name(path.stem + ".uz.md")
            if not uzbek.exists():
                found.append(f"{name}: нет узбекской страницы {uzbek.name}")
        for number, line in enumerate(text.splitlines(), 1):
            if marker := MARKER.search(line):
                found.append(f"{name}:{number}: пометка {marker[0]}, вместо неё задайте вопрос")
        plain = FENCE.sub("", text)
        if NO_ALT.search(plain):
            found.append(f"{name}: у картинки нет описания: ![что на ней](файл)")
        for tag in IMG.findall(plain):
            if not ALT.search(tag):
                found.append(f"{name}: у <img> нет alt: {tag[:60]}")
    config = root / "mkdocs.yml"
    if config.exists() and re.search(r"^nav:", config.read_text("utf-8"), re.MULTILINE):
        found.append("mkdocs.yml: уберите nav, меню строится из файлов и заголовков страниц")
    for path in pages:
        if not re.search(r"^# \S", path.read_text("utf-8"), re.MULTILINE):
            found.append(f"{path.relative_to(root)}: нет заголовка «# », он нужен для меню")
    lessons = docs / "lessons"
    for path in sorted(lessons.glob("*.md")) if lessons.is_dir() else []:
        lesson = str(path.relative_to(root))
        if not LESSON.match(path.name):
            found.append(f"{lesson}: имя урока должно быть NN-slug.md или NN-slug.en.md")
            continue
        language = path.name.split(".")[-2] if OTHER_LANGUAGE.search(path.name) else "ru"
        if language in HEADINGS:
            found += lesson_problems(lesson, path.read_text("utf-8"), language)
    return found


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    errors = problems(root)
    print("\n".join(errors) or "Курс в порядке")
    sys.exit(bool(errors))
