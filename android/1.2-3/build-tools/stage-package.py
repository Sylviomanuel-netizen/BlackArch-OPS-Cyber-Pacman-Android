#!/usr/bin/env python3
# Copyright (C) 2026 BLACKARCH OPS
# SPDX-License-Identifier: GPL-2.0-or-later

import argparse
import hashlib
import json
import os
import runpy
import shutil
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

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
        "--final-dir", type=Path, required=True
    )

    parser.add_argument(
        "--output-parent", type=Path, required=True
    )

    parser.add_argument(
        "--execute", action="store_true"
    )

    args = parser.parse_args()

    require(os.getuid() != 0, "Root prohibited")

    require(
        os.uname().machine == "aarch64",
        "AArch64 required"
    )

    final = args.final_dir.resolve(strict=True)
    parent = args.output_parent.resolve(strict=True)

    require(final.is_dir(), "Invalid final directory")
    require(parent.is_dir(), "Invalid output parent")

    report_path = final / "FINAL-RESULT.json"

    require(
        report_path.is_file()
        and not report_path.is_symlink(),
        "Invalid finalization report"
    )

    report = json.loads(report_path.read_text())

    require(
        report["status"] == "PASS",
        "Finalization not validated"
    )

    require(
        report["architecture"] == "aarch64",
        "Architecture mismatch"
    )

    require(
        report["finalizer_sha256"]
        == sha(HERE / "finalize.py"),
        "Finalizer provenance mismatch"
    )

    validate = runpy.run_path(
        str(HERE / "finalize.py")
    )["validate_elf"]

    for name in ("pacman", "pacman-conf"):
        binary = final / name

        require(
            binary.is_file()
            and not binary.is_symlink(),
            "Invalid final binary"
        )

        require(
            sha(binary)
            == report["binaries"][name]["final_sha256"],
            "Final binary hash mismatch"
        )

        validate(binary, name)

        print(f"PASS: final binary {name}")

    lib = "usr/lib/blackarch-ops/cyber-pacman"
    share = "usr/share/blackarch-ops/cyber-pacman"

    entries = [
        (final / "pacman",
         f"{lib}/pacman", 0o755),

        (final / "pacman-conf",
         f"{lib}/pacman-conf", 0o755),

        (ROOT / "launcher/cyber-launcher",
         "usr/bin/cyber-pacman", 0o755),

        (ROOT / "launcher/cyber-launcher",
         "usr/bin/cyber-pacman-conf", 0o755),

        (ROOT / "configuration/cyber.conf",
         f"{share}/cyber.conf", 0o644),

        (ROOT / "configuration/stealth.conf",
         f"{share}/stealth.conf", 0o644),

        (HERE / "ABI-SHA256.txt",
         f"{share}/ABI-SHA256.txt", 0o644),

        (ROOT / "licenses/COPYING",
         "usr/share/licenses/"
         "blackarch-ops-cyber-pacman/COPYING",
         0o644)
    ]

    for source, relative, mode in entries:
        require(
            source.is_file()
            and not source.is_symlink(),
            f"Invalid source: {source.name}"
        )

        print(f"{mode:04o} {relative}")

    print(f"0644 {share}/PROVENANCE.txt")

    if not args.execute:
        print("PREVIEW ONLY")
        return

    lab = Path(tempfile.mkdtemp(
        prefix="package-stage.",
        dir=parent
    ))

    payload = lab / "payload"

    payload.mkdir()

    for source, relative, mode in entries:
        target = payload / relative

        target.parent.mkdir(
            parents=True, exist_ok=True
        )

        shutil.copyfile(source, target)
        target.chmod(mode)

        require(
            sha(source) == sha(target),
            "Payload copy mismatch"
        )

    provenance = payload / share / "PROVENANCE.txt"

    lines = [
        "BLACKARCH OPS | CYBER PACMAN",
        "Version: 1.2-3",
        "Architecture: AArch64",
        "Distribution: PRIVATE VALIDATION",
        "Source inventory SHA256: "
        + sha(HERE / "SOURCE-INVENTORY.json"),
        "Finalizer SHA256: "
        + sha(HERE / "finalize.py"),
        "Finalization report SHA256: "
        + sha(report_path),
        "Public release: HOLD"
    ]

    for name in ("pacman", "pacman-conf"):
        lines.append(
            name + " SHA256: " + sha(final / name)
        )

    provenance.write_text(
        "\n".join(lines) + "\n"
    )

    provenance.chmod(0o644)

    files = sorted(
        x for x in payload.rglob("*")
        if x.is_file()
    )

    require(len(files) == 9, "Payload count mismatch")

    manifest = {}

    for file in files:
        relative = file.relative_to(payload).as_posix()

        manifest[relative] = {
            "sha256": sha(file),
            "mode": oct(file.stat().st_mode & 0o777)
        }

    (lab / "PAYLOAD-RESULT.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )

    print("PAYLOAD_FILES: 9/9")
    print("STAGING:", lab)
    print("PACKAGING ENGINE: PASS")

if __name__ == "__main__":
    main()
