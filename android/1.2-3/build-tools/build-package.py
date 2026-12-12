#!/usr/bin/env python3
# Copyright (C) 2026 BLACKARCH OPS
# SPDX-License-Identifier: GPL-2.0-or-later

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

EXECUTION_AUTHORIZED = False

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def run(script, *args):
    subprocess.run(
        [
            sys.executable,
            "-I", "-B",
            str(HERE / script),
            *map(str, args)
        ],
        check=True
    )

def unique(parent, pattern):
    matches = sorted(parent.glob(pattern))

    require(
        len(matches) == 1,
        f"Expected exactly one {pattern}"
    )

    result = matches[0]

    require(
        result.is_dir()
        and not result.is_symlink(),
        "Invalid output directory"
    )

    return result

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--execute", action="store_true"
    )

    args = parser.parse_args()

    require(os.getuid() != 0, "Root prohibited")

    require(
        os.uname().machine == "aarch64",
        "AArch64 required"
    )

    require(
        not list(ROOT.glob("build-run.*")),
        "Existing build output detected"
    )

    run("build.py")

    print("PIPELINE:")
    print("1. Verified source compilation")
    print("2. RAW binary adaptation")
    print("3. ELF finalization")
    print("4. Nine-file payload staging")

    if not args.execute:
        print("PREVIEW ONLY")
        print("COMPILATION: NONE")
        return

    require(
        EXECUTION_AUTHORIZED,
        "HOLD: orchestration execution locked"
    )

    work = Path(tempfile.mkdtemp(
        prefix="pipeline.",
        dir=ROOT
    ))

    run("build.py", "--execute")

    build = unique(ROOT, "build-run.*")

    run(
        "prepare-raw.py",
        "--build-lab", build,
        "--output-parent", work,
        "--execute"
    )

    raw = unique(work, "raw-input.*")

    run(
        "finalize.py",
        "--raw-dir", raw,
        "--output-parent", work,
        "--execute"
    )

    final = unique(work, "finalized.*")

    run(
        "stage-package.py",
        "--final-dir", final,
        "--output-parent", work,
        "--execute"
    )

    stage = unique(work, "package-stage.*")

    payload = stage / "payload"

    require(
        payload.is_dir()
        and not payload.is_symlink(),
        "Invalid payload"
    )

    files = [
        p for p in payload.rglob("*")
        if p.is_file()
    ]

    require(len(files) == 9, "Payload mismatch")

    require(
        not any(p.is_symlink()
                for p in payload.rglob("*")),
        "Unexpected payload symlink"
    )

    print("PIPELINE: PASS")
    print("PAYLOAD_FILES: 9/9")
    print("PAYLOAD:", payload)

if __name__ == "__main__":
    main()
