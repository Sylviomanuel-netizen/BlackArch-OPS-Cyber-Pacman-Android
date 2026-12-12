import ast
import hashlib
import json
import os
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(path):
    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

def run(*args, **kwargs):
    subprocess.run(args, check=True, **kwargs)

require(os.getuid() != 0, "Root prohibited")
require(os.uname().machine == "aarch64",
        "Wrong architecture")

print("=== REVALIDATE SANDBOX ===")

runpy.run_path(
    "/input/probe.py",
    run_name="__main__"
)

original = Path("/candidate")
output = Path("/output")
work = output / "source-rebuild"

require(not work.exists(),
        "Existing build directory")

print("=== VERIFY ORIGINAL SOURCE ===")

run(
    "/usr/bin/sha256sum",
    "--strict", "--quiet", "-c",
    "SOURCE-DISTRIBUTION-SHA256.txt",
    cwd=original
)

print("=== COPY VERIFIED SOURCE ===")

shutil.copytree(
    original,
    work,
    symlinks=True
)

run(
    "/usr/bin/sha256sum",
    "--strict", "--quiet", "-c",
    "SOURCE-DISTRIBUTION-SHA256.txt",
    cwd=work
)

print("SOURCE COPY: PASS")

print("=== ACTIVATE LAB-ONLY BUILD GATES ===")

revisions = {}

for name in ("build.py", "build-package.py"):
    source = original / "build-tools" / name
    target = work / "build-tools" / name

    before = digest(target)

    require(before == digest(source),
            f"Original mismatch: {name}")

    text = target.read_text()

    old = "EXECUTION_AUTHORIZED = False"
    new = "EXECUTION_AUTHORIZED = True"

    require(text.count(old) == 1,
            f"Unexpected execution gate: {name}")

    revised = text.replace(old, new, 1)

    ast.parse(revised)

    target.write_text(revised)

    require(
        source.read_text().count(old) == 1,
        "Original gate changed"
    )

    revisions[name] = {
        "original_sha256": before,
        "lab_sha256": digest(target),
        "change": "Lab-only execution gate"
    }

    print("LAB EXECUTION ENABLED:", name)

(output / "EXECUTION-REVISION.json").write_text(
    json.dumps(revisions, indent=2) + "\n"
)

print("=== EXECUTE COMPLETE BUILD PIPELINE ===")

run(
    sys.executable,
    "-I", "-B", "-u",
    str(work / "build-tools/build-package.py"),
    "--execute",
    cwd=work
)

print("=== VALIDATE PIPELINE OUTPUT ===")

def unique(parent, pattern):
    matches = list(parent.glob(pattern))

    require(len(matches) == 1,
            f"Unexpected output count: {pattern}")

    result = matches[0]

    require(
        result.is_dir()
        and not result.is_symlink(),
        f"Invalid output: {result}"
    )

    return result

build = unique(work, "build-run.*")
pipeline = unique(work, "pipeline.*")

raw = unique(pipeline, "raw-input.*")
final = unique(pipeline, "finalized.*")
stage = unique(pipeline, "package-stage.*")

payload = stage / "payload"

expected = {
    "usr/bin/cyber-pacman",
    "usr/bin/cyber-pacman-conf",
    "usr/lib/blackarch-ops/cyber-pacman/pacman",
    "usr/lib/blackarch-ops/cyber-pacman/pacman-conf",
    "usr/share/blackarch-ops/cyber-pacman/cyber.conf",
    "usr/share/blackarch-ops/cyber-pacman/stealth.conf",
    "usr/share/blackarch-ops/cyber-pacman/ABI-SHA256.txt",
    "usr/share/blackarch-ops/cyber-pacman/PROVENANCE.txt",
    "usr/share/licenses/blackarch-ops-cyber-pacman/COPYING"
}

actual = set()

for path in payload.rglob("*"):
    require(not path.is_symlink(),
            f"Unexpected symlink: {path}")

    require(path.is_file() or path.is_dir(),
            f"Unexpected special file: {path}")

    if path.is_file():
        actual.add(
            path.relative_to(payload).as_posix()
        )

require(actual == expected,
        "Payload inventory mismatch")

historical = {
    "pacman":
    "edd7b56350380cfc76f983510c9b75a9b10c6beefe3f4f2398646ee7bf4b07a4",
    "pacman-conf":
    "b1012bc3ad25b0da46c052dee569868f1bdf45464b3791befd4d9e0dd8af596c"
}

comparison = {}

for name, expected_hash in historical.items():
    binary = final / name

    require(binary.is_file()
            and not binary.is_symlink(),
            "Missing finalized binary")

    packaged = (
        payload
        / "usr/lib/blackarch-ops/cyber-pacman"
        / name
    )

    actual_hash = digest(binary)

    require(actual_hash == digest(packaged),
            "Staged binary mismatch")

    comparison[name] = {
        "rebuilt_sha256": actual_hash,
        "previous_sha256": expected_hash,
        "exact_match": actual_hash == expected_hash
    }

    print("BINARY:", name)
    print("SHA256:", actual_hash)
    print("HISTORICAL_EXACT_MATCH:",
          actual_hash == expected_hash)

for relative in sorted(actual):
    print("PAYLOAD:", relative)

print("=== VERIFY PROTECTED ORIGINALS ===")

run(
    "/usr/bin/sha256sum",
    "--strict", "--quiet", "-c",
    "SOURCE-DISTRIBUTION-SHA256.txt",
    cwd=original
)

run(
    "/usr/bin/sha256sum",
    "--strict", "-c",
    "/candidate/build-tools/ABI-SHA256.txt"
)

report = {
    "phase": "C4-G.2-B",
    "status": "SOURCE_REBUILD_COMPLETE",
    "architecture": "aarch64",
    "build": str(build.relative_to(output)),
    "raw": str(raw.relative_to(output)),
    "final": str(final.relative_to(output)),
    "payload": str(payload.relative_to(output)),
    "payload_files": len(actual),
    "binary_comparison": comparison,
    "execution_revisions": revisions,
    "installation": False,
    "signing": False,
    "distribution": "HOLD"
}

(output / "RECONSTRUCTION-RESULT.json").write_text(
    json.dumps(report, indent=2) + "\n"
)

print("SOURCE RECONSTRUCTION: PASS")
print("PAYLOAD INVENTORY: 9/9")
print("PACKAGE GENERATION: PENDING")
