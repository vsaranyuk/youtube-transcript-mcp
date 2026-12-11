#!/usr/bin/env python3
"""Validate all Agent Skills and bundled shell scripts in this repository."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
EXPECTED_SKILLS = (
    "youtube-transcript",
    "youtube-comment-mining",
    "youtube-video-to-notes",
    "youtube-repurpose",
    "youtube-fact-check",
)
ALLOWED_HOSTS = {"subtextapi.com", "github.com", "static.modelcontextprotocol.io", "youtu.be"}


def main() -> int:
    found = sorted(p.parent.name for p in SKILLS_DIR.glob("*/SKILL.md"))
    if set(found) != set(EXPECTED_SKILLS):
        print(f"ERROR: expected skills {sorted(EXPECTED_SKILLS)}, found {found}", file=sys.stderr)
        return 1

    for name in EXPECTED_SKILLS:
        path = SKILLS_DIR / name / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        head = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
        if not head:
            print(f"ERROR: missing YAML frontmatter in {path}", file=sys.stderr)
            return 1
        fields = dict(re.findall(r"^([a-z]+): (.+)$", head.group(1), flags=re.M))
        if fields.get("name") != name:
            print(f"ERROR: name mismatch in {path}: {fields.get('name')!r}", file=sys.stderr)
            return 1
        if not (1 <= len(fields.get("description", "")) <= 1024):
            print(f"ERROR: description out of bounds in {path}", file=sys.stderr)
            return 1
        if not (1 <= len(fields.get("compatibility", "")) <= 500):
            print(f"ERROR: compatibility out of bounds in {path}", file=sys.stderr)
            return 1
        if "openclaw:" not in head.group(1) or "primaryEnv: SUBTEXT_API_KEY" not in head.group(1):
            print(f"ERROR: missing OpenClaw metadata in {path}", file=sys.stderr)
            return 1
        hosts = set(re.findall(r"https://([A-Za-z0-9.-]+)", text))
        bad_hosts = hosts - ALLOWED_HOSTS
        if bad_hosts:
            print(f"ERROR: unexpected hosts {bad_hosts} in {path}", file=sys.stderr)
            return 1
        print(f"OK skill: {name}")

    scripts_dir = SKILLS_DIR / "youtube-transcript" / "scripts"
    for script in sorted(scripts_dir.glob("*.sh")):
        if not os.access(script, os.X_OK):
            print(f"ERROR: {script} is not executable", file=sys.stderr)
            return 1
        res = subprocess.run(["bash", "-n", str(script)], capture_output=True, text=True)
        if res.returncode != 0:
            print(f"ERROR: bash -n failed on {script}: {res.stderr}", file=sys.stderr)
            return 1
        if script.name != "_common.sh":
            h = subprocess.run([str(script), "--help"], capture_output=True, text=True)
            if h.returncode != 0:
                print(f"ERROR: {script} --help failed: {h.stderr}", file=sys.stderr)
                return 1
        print(f"OK script: {script.name}")

    print("All 5 skills and 5 shell scripts validated cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
