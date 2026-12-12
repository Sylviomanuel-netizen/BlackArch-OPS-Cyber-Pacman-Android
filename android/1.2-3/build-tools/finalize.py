#!/usr/bin/env python3
# Copyright (C) 2026 BLACKARCH OPS
# SPDX-License-Identifier: GPL-2.0-or-later

import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

DEPFIXER_SHA = (
    "56b185be7369c767b5f500392821749b4"
    "ce83683be5d2c942db76e8d3b87bad1"
)

ENV = {
    "PATH": "/usr/bin:/bin",
    "LC_ALL": "C",
    "TZ": "UTC"
}

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def sha(path):
    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

def readelf(option, path):
    return subprocess.check_output(
        ["/usr/bin/readelf", option, str(path)],
        env=ENV,
        text=True
    )

def validate_elf(path, name):
    header = readelf("-hW", path)
    dynamic = readelf("-dW", path)
    program = readelf("-lW", path)

    require("ELF64" in header, "Wrong ELF class")
    require("AArch64" in header, "Wrong architecture")

    require(
        re.search(r"Type:\s+DYN\b", header),
        "Wrong ELF type"
    )

    require(
        re.search(r"\(FLAGS_1\).*\bPIE\b", dynamic),
        "PIE missing"
    )

    require(
        "BIND_NOW" in dynamic,
        "BIND_NOW missing"
    )

    require(
        "GNU_RELRO" in program,
        "RELRO missing"
    )

    require(
        "(RPATH)" not in dynamic
        and "(RUNPATH)" not in dynamic,
        "Runtime search path remains"
    )

    require(
        "Requesting program interpreter: "
        "/lib/ld-linux-aarch64.so.1" in program,
        "Unexpected interpreter"
    )

    stacks = []
    loads = []

    for line in program.splitlines():
        parts = line.split()

        if not parts:
            continue

        if parts[0] in ("GNU_STACK", "LOAD"):
            require(
                len(parts) >= 8,
                "Malformed program header"
            )

            flags = "".join(parts[6:-1])

            if parts[0] == "GNU_STACK":
                stacks.append(flags)
            else:
                loads.append(flags)

    require(
        len(stacks) == 1 and "E" not in stacks[0],
        "Executable stack"
    )

    require(
        loads and all(
            not ("W" in x and "E" in x)
            for x in loads
        ),
        "Writable executable segment"
    )

    needed = sorted(re.findall(
        r"\(NEEDED\).*?\[(.*?)\]",
        dynamic
    ))

    expected = [
        "libalpm.so.16",
        "libc.so.6",
        "ld-linux-aarch64.so.1"
    ]

    if name == "pacman":
        expected.append("libarchive.so.13")

    require(
        needed == sorted(expected),
        "Unexpected dynamic dependencies"
    )

    return header, dynamic, program, needed

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--raw-dir", type=Path, required=True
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

    spec = importlib.util.find_spec("mesonbuild")

    require(
        spec and spec.origin,
        "Meson unavailable"
    )

    module = (
        Path(spec.origin).parent
        / "scripts/depfixer.py"
    )

    require(
        sha(module) == DEPFIXER_SHA,
        "Meson depfixer mismatch"
    )

    raw = args.raw_dir.resolve(strict=True)
    parent = args.output_parent.resolve(strict=True)

    require(raw.is_dir(), "Invalid raw directory")
    require(parent.is_dir(), "Invalid output parent")

    expected = json.loads(
        (raw / "RAW-SHA256.json").read_text()
    )

    require(
        set(expected) == {"pacman", "pacman-conf"},
        "Unexpected binary inventory"
    )

    for name, digest in expected.items():
        src = raw / name

        require(
            src.is_file() and not src.is_symlink(),
            "Invalid raw binary"
        )

        require(
            sha(src) == digest,
            "Raw binary integrity mismatch"
        )

    if not args.execute:
        print("PREVIEW ONLY")
        print("RAW INTEGRITY: PASS")
        print("DEPFIXER: PASS")
        return

    from mesonbuild.scripts import depfixer

    lab = Path(tempfile.mkdtemp(
        prefix="finalized.",
        dir=parent
    ))

    print("FINAL_LAB:", lab)

    results = {}

    for name, digest in expected.items():
        src = raw / name
        dst = lab / name

        dynamic = readelf("-dW", src)

        paths = re.findall(
            r"\((?:RUNPATH|RPATH)\).*?\[(.*?)\]",
            dynamic
        )

        require(
            paths == ["$ORIGIN/"],
            "Unexpected raw runtime path"
        )

        shutil.copy2(src, dst)

        depfixer.fix_rpath(
            fname=str(dst),
            rpath_dirs_to_remove={b"$ORIGIN/"},
            new_rpath=b"",
            final_path=str(dst),
            install_name_mappings={},
            system="linux",
            verbose=False
        )

        header, dynamic, program, needed = (
            validate_elf(dst, name)
        )

        require(
            sha(src) == digest,
            "Original RAW changed"
        )

        results[name] = {
            "raw_sha256": digest,
            "final_sha256": sha(dst),
            "needed": needed,
            "elf_validation": "PASS"
        }

        (lab / (name + ".elf.txt")).write_text(
            header + "\n" + dynamic + "\n" + program
        )

        print(f"PASS: ELF {name}")

    report = {
        "status": "PASS",
        "architecture": "aarch64",
        "binaries": results,
        "finalizer_sha256": sha(Path(__file__)),
        "depfixer_sha256": DEPFIXER_SHA,
        "installation": False,
        "signing": False,
        "distribution": "HOLD"
    }

    (lab / "FINAL-RESULT.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )

    print("FINALIZATION: PASS")

if __name__ == "__main__":
    main()
