#!/usr/bin/env python3
"""Self-test for ai-project-bootstrap-kit templates and zero-dep rule routers."""

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    agents = ROOT / "templates/AGENTS.md"
    lines = agents.read_text(encoding="utf-8").splitlines()
    assert len(lines) <= 60, f"templates/AGENTS.md must stay <= 60 lines (got {len(lines)})"
    assert not (ROOT / "templates/CLAUDE.md").exists(), "templates/CLAUDE.md must not exist"
    for lic_rel in ("LICENSE", "templates/LICENSE"):
        lic_text = (ROOT / lic_rel).read_text(encoding="utf-8")
        assert "LicenseRef-MITNC-1.1" in lic_text, f"{lic_rel} must use MITNC-1.1"
        assert "Copyright (c) 2026 Nian" in lic_text, f"{lic_rel} must carry owner copyright"

    for p in list((ROOT / "templates").rglob("*")) + [ROOT / "BOOTSTRAP_PROMPT.md"]:
        if p.is_file():
            lower = p.read_text(encoding="utf-8").lower()
            for word in ("orca", "antigravity", "codex", "worktree"):
                assert word not in lower, f"Platform-specific word '{word}' found in {p.relative_to(ROOT)}"

    with tempfile.TemporaryDirectory(prefix="bootstrap-kit-verify-") as tmp:
        for label, script_rel, runner in [
            ("node", "optional/scripts/rule-index.mjs", "node"),
            ("python3", "optional/scripts/rule-index.py", "python3"),
        ]:
            if shutil.which(runner) is None:
                raise RuntimeError(f"Required runtime '{runner}' not found in PATH")
            repo = Path(tmp) / f"mock-{label}"
            shutil.copytree(ROOT / "templates/docs", repo / "docs")
            (repo / "scripts").mkdir(parents=True, exist_ok=True)
            name = Path(script_rel).name
            shutil.copy2(ROOT / script_rel, repo / "scripts" / name)

            subprocess.run([runner, f"scripts/{name}", "write"], cwd=repo, check=True)
            subprocess.run([runner, f"scripts/{name}", "check"], cwd=repo, check=True)
            # Simulate Windows core.autocrlf=true checkout (CRLF) and confirm check still passes
            idx = repo / "docs/rules/rule-index.md"
            idx.write_bytes(idx.read_bytes().replace(b"\n", b"\r\n"))
            subprocess.run([runner, f"scripts/{name}", "check"], cwd=repo, check=True)
            res = subprocess.run(
                [runner, f"scripts/{name}", "for", "pkg/test_auth.py"],
                cwd=repo,
                check=True,
                capture_output=True,
                text=True,
            )
            assert "docs/rules/test-standards.md" in res.stdout, f"{label} router failed to match test-standards.md"

    print(f"ALL CHECKS PASSED (templates/AGENTS.md={len(lines)} lines, node + python3 routers verified)")


if __name__ == "__main__":
    main()
