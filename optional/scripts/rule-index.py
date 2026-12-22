#!/usr/bin/env python3
"""Zero-dep rule router: python3 scripts/rule-index.py <write|check|for <paths...>>"""

import os
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
SCAN_DIRS = ["docs/rules", "docs/architecture"]
INDEX_PATH = ROOT / "docs/rules/rule-index.md"


def walk_md(d: Path) -> list[Path]:
    if not d.exists():
        return []
    return [p for p in sorted(d.rglob("*.md")) if p.resolve() != INDEX_PATH.resolve()]


def parse_rule(abs_path: Path) -> dict | None:
    rel = abs_path.relative_to(ROOT).as_posix()
    lines = abs_path.read_text(encoding="utf-8").splitlines()[:25]
    title, when, paths_raw = abs_path.stem, "", ""
    for line in lines:
        if line.startswith("# ") and title == abs_path.stem:
            title = line[2:].strip()
        if m := re.match(r"^>\s*\*\*读取时机\*\*[：:]\s*(.+)$", line):
            when = m.group(1).strip()
        if m := re.match(r"^>\s*\*\*适用路径\*\*[：:]\s*(.+)$", line):
            paths_raw = m.group(1).strip()
    if not when and not paths_raw:
        return None
    patterns = [
        p.strip()
        for chunk in re.findall(r"`([^`]+)`", paths_raw)
        for p in chunk.split(",")
        if p.strip() and not p.strip().startswith("<")
    ]
    return {"rel": rel, "title": title, "when": when, "patterns": patterns}


def glob_to_re(glob: str) -> re.Pattern[str]:
    g = glob.strip().removeprefix("./")
    out, i, n = ["^"], 0, len(g)
    while i < n:
        c = g[i]
        if c == "*":
            if i + 1 < n and g[i + 1] == "*":
                if i + 2 < n and g[i + 2] == "/":
                    out.append("(?:.*/)?")
                    i += 3
                    continue
                out.append(".*")
                i += 2
                continue
            out.append("[^/]*")
        elif c == "?":
            out.append("[^/]")
        else:
            out.append(re.escape(c))
        i += 1
    return re.compile("".join(out) + "$")


def collect() -> list[dict]:
    rules = [r for d in SCAN_DIRS for f in walk_md(ROOT / d) if (r := parse_rule(f))]
    return sorted(rules, key=lambda r: r["rel"])


def render(rules: list[dict]) -> str:
    rows = []
    for r in rules:
        link = Path(os.path.relpath(ROOT / r["rel"], INDEX_PATH.parent)).as_posix()
        pats = "<br>".join(f"`{p}`" for p in r["patterns"]) if r["patterns"] else "按主题"
        rows.append(f"| [{r['title']}]({link}) | {r['when'] or '-'} | {pats} |")
    return "\n".join([
        "# 规则索引",
        "",
        "> 由 `python3 scripts/rule-index.py write` 生成，勿手改。改动前运行 `python3 scripts/rule-index.py for <路径…>`。",
        "",
        "| 规则 | 读取时机 | 适用路径 |",
        "| --- | --- | --- |",
        *rows,
        "",
    ])


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/rule-index.py <write|check|for <paths...>>", file=sys.stderr)
        return 2
    cmd, args = sys.argv[1], sys.argv[2:]
    rules = collect()
    if cmd == "write":
        INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
        INDEX_PATH.write_text(render(rules), encoding="utf-8", newline="\n")
        print(f"Updated docs/rules/rule-index.md ({len(rules)} rules).")
        return 0
    if cmd == "check":
        cur = INDEX_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n") if INDEX_PATH.exists() else ""
        if cur != render(rules):
            print("docs/rules/rule-index.md out of date. Run: python3 scripts/rule-index.py write", file=sys.stderr)
            return 1
        print(f"OK ({len(rules)} rules).")
        return 0
    if cmd == "for" and args:
        norm = [p.replace("\\", "/").removeprefix("./") for p in args]
        hit = [r for r in rules if any(glob_to_re(p).match(fp) for p in r["patterns"] for fp in norm)]
        topic = [r for r in rules if not r["patterns"]]
        for r in hit:
            print(f"- {r['rel']} ({r['when']})")
        if not hit:
            print("No path-scoped rules matched.")
        if topic:
            print("Topic rules:")
            for r in topic:
                print(f"- {r['rel']} ({r['when']})")
        return 0
    print("Usage: python3 scripts/rule-index.py <write|check|for <paths...>>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
