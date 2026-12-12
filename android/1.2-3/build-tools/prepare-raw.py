#!/usr/bin/env python3
# Copyright (C) 2026 BLACKARCH OPS
# SPDX-License-Identifier: GPL-2.0-or-later

import argparse
import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def sha(path):
    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--build-lab",
        type=Path,
        required=True
    )

    parser.add_argument(
        "--output-parent",
        type=Path,
        required=True
    )

    parser.add_argument(
        "--execute",
        action="store_true"
    )

    args = parser.parse_args()

    require(os.getuid() != 0, "Root prohibited")

    require(
        os.uname().machine == "aarch64",
        "AArch64 required"
    )

    root = args.build_lab.resolve(strict=True)
    parent = args.output_parent.resolve(strict=True)

    report = root / "BUILD-RESULT.json"

    require(
        report.is_file()
        and not report.is_symlink(),
        "Invalid build report"
    )

    data = json.loads(report.read_text())

    records = data.get("binaries", data)

    build = root / "build"

    require(
        build.is_dir()
        and not build.is_symlink(),
        "Invalid build directory"
    )

    sources = {}

    for name in ("pacman", "pacman-conf"):
        record = records[name]

        relative = Path(record["relative_output"])

        require(
            not relative.is_absolute()
            and ".." not in relative.parts
            and relative.name == name,
            "Invalid binary path"
        )

        binary = build / relative

        require(
            binary.is_file()
            and not binary.is_symlink(),
            "Invalid binary"
        )

        require(
            binary.resolve(strict=True).is_relative_to(
                build.resolve()
            ),
            "Binary escapes build directory"
        )

        digest = sha(binary)

        require(
            digest == record["sha256"],
            "Raw binary hash mismatch"
        )

        sources[name] = (binary, digest)

        print(f"PASS: RAW {name}")

    if not args.execute:
        print("PREVIEW ONLY")
        return

    lab = Path(tempfile.mkdtemp(
        prefix="raw-input.",
        dir=parent
    ))

    manifest = {}

    for name, (source, digest) in sources.items():
        target = lab / name

        shutil.copy2(source, target)

        require(
            sha(target) == digest,
            "Copied binary mismatch"
        )

        require(
            sha(source) == digest,
            "Original binary changed"
        )

        manifest[name] = digest

    (lab / "RAW-SHA256.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )

    print("RAW_LAB:", lab)
    print("RAW ADAPTER: PASS")

if __name__ == "__main__":
    main()
