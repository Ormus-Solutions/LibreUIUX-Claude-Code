#!/usr/bin/env python3
"""Check that relative links in tracked Markdown files point at paths that exist.

For every tracked `*.md` file (`git ls-files '*.md'`) the script reads the
markdown links `[text](target)` and the html `src="..."` and `href="..."`
values that sit outside code fences and outside inline code. A target with a
scheme (`http:`, `mailto:`), a pure `#anchor` and a placeholder (one that holds
`<`, `{` or `$`) are skipped. The `#anchor` and `?query` are cut off, and the
rest is resolved against the folder of the file, or against the repo root when
it starts with `/`.

scripts/known-missing-links.txt lists the links that were already broken when
the check was added, one `file<TAB>target` per line; a line that starts with
`#` is a comment. A broken link on the list is counted as known. Any other
broken link is printed as `file:line: target` and makes the exit code 1. An
entry of the list that is no longer broken is printed as a note, so it can be
removed, and does not fail the check.

Usage:
  python3 scripts/check-links.py   exit 1 if a broken link is not on the list
"""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
KNOWN = ROOT / "scripts" / "known-missing-links.txt"
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML = re.compile(r"(?:src|href)=\"([^\"]+)\"")
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")
SCHEME = re.compile(r"[a-zA-Z][a-zA-Z0-9+.-]*:")


def tracked() -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "-z", "*.md"], cwd=ROOT, check=True, capture_output=True
    ).stdout.decode("utf-8")
    return sorted(f for f in out.split("\0") if f and (ROOT / f).is_file())


def known() -> set[tuple[str, str]]:
    pairs = set()
    if not KNOWN.is_file():
        return pairs
    for line in KNOWN.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        file, _, target = line.partition("\t")
        pairs.add((file, target))
    return pairs


def targets(text: str):
    """Yield (line number, target) for every relative link outside code."""
    in_fence = False
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = INLINE_CODE.sub("", line)
        for t in LINK.findall(line) + HTML.findall(line):
            if SCHEME.match(t) or t.startswith("#") or t.startswith("//"):
                continue
            if "<" in t or "{" in t or "$" in t:
                continue
            yield n, t


def exists(file: str, target: str) -> bool:
    path = unquote(target.split("#")[0].split("?")[0])
    if not path:
        return True
    if path.startswith("/"):
        return (ROOT / path.lstrip("/")).exists()
    return ((ROOT / file).parent / path).exists()


def main() -> int:
    files = tracked()
    allowed = known()
    links = old = 0
    seen = set()
    new = []
    for file in files:
        text = (ROOT / file).read_text(encoding="utf-8", errors="replace")
        for n, target in targets(text):
            links += 1
            if exists(file, target):
                continue
            if (file, target) in allowed:
                seen.add((file, target))
                old += 1
            else:
                new.append(f"{file}:{n}: {target}")
    for file, target in sorted(allowed - seen):
        print(f"note: no longer broken, remove it from {KNOWN.relative_to(ROOT)}: {file}\t{target}")
    if new:
        print("Broken relative links that are not on the known list:", file=sys.stderr)
        for line in new:
            print(line, file=sys.stderr)
    print(f"check-links: files {len(files)}, links {links}, known {old}, new {len(new)}")
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main())
