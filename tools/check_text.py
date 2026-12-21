"""Finds broken local links and citations that are missing from references.bib."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

CODE = re.compile(r"```.*?```|`[^`\n]*`", re.DOTALL)
LINK = re.compile(r"\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)")
GROUP = re.compile(r"\[([^\[\]]*@[^\[\]]*)\]")
MARKDOWN_KEY = re.compile(r"(?<![\w.])@([\w:./-]*\w)")
TEX_KEYS = re.compile(r"\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}")
ENTRY = re.compile(r"^\s*@\w+\s*\{\s*([^,\s]+)\s*,", re.MULTILINE)
SKIP = {"node_modules", "dist", "build"}


def files(root: Path, pattern: str) -> list[Path]:
    found = []
    for path in sorted(root.rglob(pattern)):
        parts = path.relative_to(root).parts
        if not any(part.startswith(".") or part in SKIP for part in parts):
            found.append(path)
    return found


def problems(root: Path) -> list[str]:
    known = {key for path in files(root, "*.bib") for key in ENTRY.findall(path.read_text("utf-8"))}
    found = []
    for path in files(root, "*.md"):
        name = path.relative_to(root)
        text = CODE.sub("", path.read_text("utf-8"))
        for target in LINK.findall(text):
            if re.match(r"[a-z][a-z0-9+.-]*:|#|/", target, re.IGNORECASE):
                continue
            if not (path.parent / unquote(target.split("#")[0])).exists():
                found.append(f"{name}: нет файла {target}")
        # Not a citation: [text](link) with an @ inside.
        plain = re.sub(r"\[[^\[\]]*\]\([^)]*\)", "", text)
        for group in GROUP.findall(plain):
            for key in MARKDOWN_KEY.findall(group):
                if key not in known:
                    found.append(f"{name}: нет записи для [@{key}]")
    for path in files(root, "*.tex"):
        for group in TEX_KEYS.findall(path.read_text("utf-8")):
            for key in (part.strip() for part in group.split(",")):
                if key not in known:
                    found.append(f"{path.relative_to(root)}: нет записи для {key}")
    return found


if __name__ == "__main__":
    errors = problems(Path.cwd())
    print("\n".join(errors) or "Ссылки в порядке")
    sys.exit(bool(errors))
