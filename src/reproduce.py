#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Entry point for the ARM `execution` modality.

This submission is a prompt-only Skill (SKILL.md), not a computational
reproduction, so there is no numeric figure to replay. The executable part of
the submission is: validate the skill package, install it the way the platform
does (<skills-dir>/<name>/SKILL.md), and verify that the body really declares
the evaluation contract it promises.

Exit 0 = the package installs and the contract checks pass.
Exit 1 = at least one check failed (details in results/report.json).

Standard library only.
"""
import json
import os
import re
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILL_PATH = os.path.join(ROOT, "SKILL.md")
OUT_DIR = os.path.join(ROOT, "results")

CONTRACT_TOKENS = [
    "/app/output/result.json",
    "source_id",
    "paragraph_id",
    "queries",
    "alias_merges",
    "conflicts",
    "case_id",
]


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    block, body = parts[1], parts[2]
    meta = {}
    key = None
    for line in block.splitlines():
        if not line.strip():
            continue
        if line[:1] in (" ", "\t") and key:
            meta[key] += " " + line.strip()
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, body


def main():
    started = time.time()
    checks = []

    def check(name, ok, detail):
        checks.append({"check": name, "ok": bool(ok), "detail": detail})
        print(("PASS" if ok else "FAIL") + " | " + name + " | " + detail)

    print("== literature-knowledge-graph | package self-check ==")
    print("skill file: " + os.path.relpath(SKILL_PATH, ROOT))

    if not os.path.exists(SKILL_PATH):
        check("skill_present", False, "SKILL.md not found next to src/")
        return finish(checks, started)

    with open(SKILL_PATH, encoding="utf-8") as fh:
        text = fh.read()
    meta, body = parse_frontmatter(text)

    check("frontmatter_present", meta is not None, "YAML frontmatter block parsed")
    staging = None
    if meta:
        name = meta.get("name", "")
        desc = meta.get("description", "")
        check("name_kebab_case", bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name or "")), "name=" + repr(name))
        check("description_present", len(desc) >= 20, "description length=%d" % len(desc))
        check("body_not_empty", len(body.strip()) > 200, "body length=%d" % len(body.strip()))

        staging = os.path.join(OUT_DIR, "install-check")
        target = os.path.join(staging, name)
        os.makedirs(target, exist_ok=True)
        shutil.copyfile(SKILL_PATH, os.path.join(target, "SKILL.md"))
        check(
            "installs_as_skill",
            os.path.exists(os.path.join(target, "SKILL.md")),
            "installed as <skills-dir>/" + name + "/SKILL.md",
        )

    missing = [tok for tok in CONTRACT_TOKENS if tok not in text]
    check("contract_declared", not missing, "missing=" + (", ".join(missing) if missing else "none"))

    big = len(text.encode("utf-8"))
    check("size_within_limit", big <= 500 * 1024, "%d bytes" % big)

    if staging:
        shutil.rmtree(staging, ignore_errors=True)

    return finish(checks, started)


def finish(checks, started):
    ok = all(c["ok"] for c in checks)
    report = {
        "skill": "literature-knowledge-graph",
        "ok": ok,
        "checks": checks,
        "wall_time_s": round(time.time() - started, 3),
    }
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "report.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print("RESULT: " + ("ok" if ok else "failed") + " | %d checks" % len(checks))
    print("report: " + os.path.relpath(os.path.join(OUT_DIR, "report.json"), ROOT))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
