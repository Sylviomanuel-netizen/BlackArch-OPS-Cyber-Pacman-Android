#!/usr/bin/env python3
# Copyright (C) 2026 BLACKARCH OPS
# SPDX-License-Identifier: GPL-2.0-or-later

import argparse
import hashlib
import json
import os
import shutil
import stat
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE = ROOT / "source"

# Private validation draft.
# Compilation remains locked.
EXECUTION_AUTHORIZED = False

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inventory(root):
    result = {}

    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        mode = path.lstat().st_mode

        if stat.S_ISLNK(mode):
            target = Path(os.readlink(path))

            require(
                not target.is_absolute(),
                f"Absolute symlink: {relative}"
            )

            require(
                path.resolve(strict=True).is_relative_to(root),
                f"Escaping symlink: {relative}"
            )

            result[relative] = {
                "type": "symlink",
                "target": str(target)
            }

        elif stat.S_ISREG(mode):
            result[relative] = {
                "type": "file",
                "sha256": sha(path),
                "mode": stat.S_IMODE(mode)
            }

        elif stat.S_ISDIR(mode):
            result[relative] = {
                "type": "directory",
                "mode": stat.S_IMODE(mode)
            }

        else:
            raise RuntimeError(
                f"Unexpected file type: {relative}"
            )

    return result

def option_value(value):
    if isinstance(value, bool):
        return str(value).lower()

    if isinstance(value, list):
        return repr(value)

    return str(value)

def run(args, env, cwd=None):
    subprocess.run(
        list(map(str, args)),
        env=env,
        cwd=cwd,
        check=True
    )

def main():
    parser = argparse.ArgumentParser(
        description="BLACKARCH OPS independent build"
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

    require(
        SOURCE.is_dir() and not SOURCE.is_symlink(),
        "Invalid source directory"
    )

    expected = json.loads(
        (HERE / "SOURCE-INVENTORY.json").read_text()
    )

    require(
        inventory(SOURCE) == expected,
        "Source inventory mismatch"
    )

    options = json.loads(
        (HERE / "BUILD-OPTIONS.json").read_text()
    )

    require(len(options) == 28, "Invalid options count")

    require(
        options["wrap_mode"] == "nodownload",
        "Dependency downloads prohibited"
    )

    require(options["b_pie"] is True, "PIE required")
    require(options["b_lto"] is False, "LTO mismatch")

    flags = [
        "-D" + key + "=" + option_value(value)
        for key, value in sorted(options.items())
    ]

    env = {
        "PATH": "/usr/bin:/bin",
        "HOME": str(Path.home()),
        "LC_ALL": "C",
        "TZ": "UTC",
        "CC": "/usr/bin/gcc"
    }

    for tool in (
        "meson", "ninja", "gcc",
        "readelf", "pkgconf", "sha256sum", "nice"
    ):
        require(
            shutil.which(tool, path=env["PATH"]),
            f"Missing tool: {tool}"
        )

    run(
        [
            "/usr/bin/sha256sum",
            "--strict",
            "-c",
            HERE / "ABI-SHA256.txt"
        ],
        env
    )

    require(
        Path("/usr/lib/libalpm.so.16").resolve(strict=True)
        == Path("/usr/lib/libalpm.so.16.0.1"),
        "Unexpected libalpm target"
    )

    print("SOURCE INTEGRITY: PASS")
    print("ABI BASELINE: PASS")
    print("ARCHITECTURE: AArch64")
    print("BUILD OPTIONS:", len(flags))

    for flag in flags:
        print(flag)

    if not args.execute:
        print("PREVIEW ONLY")
        print("COMPILATION: NONE")
        return

    require(
        EXECUTION_AUTHORIZED,
        "Compilation locked"
    )

    require(
        not Path("/var/lib/pacman/db.lck").exists(),
        "Pacman database locked"
    )

    lab = Path(tempfile.mkdtemp(
        prefix="build-run.",
        dir=ROOT
    ))

    src = lab / "source"
    build = lab / "build"

    shutil.copytree(SOURCE, src, symlinks=True)

    require(
        inventory(src) == expected,
        "Build copy integrity mismatch"
    )

    home = lab / "home"
    home.mkdir(mode=0o700)
    env["HOME"] = str(home)

    run(
        ["meson", "setup", build, src, *flags],
        env
    )

    actual = {
        item["name"]: item["value"]
        for item in json.loads(
            (
                build /
                "meson-info/intro-buildoptions.json"
            ).read_text()
        )
        if item["name"] in options
    }

    require(
        actual == options,
        "Meson configuration mismatch"
    )

    run(
        [
            "nice", "-n", "10",
            "ninja", "-C", build, "-j1",
            "pacman", "pacman-conf"
        ],
        env
    )

    targets = json.loads(
        (
            build /
            "meson-info/intro-targets.json"
        ).read_text()
    )

    results = {}

    for name in ("pacman", "pacman-conf"):
        matches = [
            item for item in targets
            if item["name"] == name
            and item["type"] == "executable"
        ]

        require(len(matches) == 1, "Target mismatch")

        names = matches[0]["filename"]

        require(len(names) == 1, "Output count mismatch")

        binary = Path(names[0])

        if not binary.is_absolute():
            binary = build / binary

        require(
            binary.is_file()
            and not binary.is_symlink()
            and binary.name == name
            and binary.resolve().is_relative_to(
                build.resolve()
            ),
            "Invalid binary output"
        )

        results[name] = {
            "sha256": sha(binary),
            "relative_output": binary.resolve().relative_to(
                build.resolve()
            ).as_posix()
        }

    require(
        inventory(SOURCE) == expected,
        "Original source changed"
    )

    report = {
        "architecture": "aarch64",
        "status": "RAW_BUILD_COMPLETE",
        "binaries": results,
        "source_inventory_sha256": sha(
            HERE / "SOURCE-INVENTORY.json"
        ),
        "build_script_sha256": sha(Path(__file__)),
        "build_options_sha256": sha(
            HERE / "BUILD-OPTIONS.json"
        ),
        "installation": False,
        "signing": False,
        "distribution": "HOLD"
    }

    (lab / "BUILD-RESULT.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )

    print("RAW BINARIES: 2/2")
    print("LABORATORY:", lab)
    print("FINALIZATION: PENDING")
    print("INSTALLATION: NONE")

if __name__ == "__main__":
    main()
