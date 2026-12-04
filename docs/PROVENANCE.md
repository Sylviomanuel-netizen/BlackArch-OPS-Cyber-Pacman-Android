# Source provenance

## Upstream reference

- Project: [Pacman](https://gitlab.archlinux.org/pacman/pacman)
- Reported upstream anchor: 54d94116164b0b2202c6061c4a59c6f3e70820d8
- Reported Android downstream reference tree: b63e8a7adb1b6c969d1171822fc7010045a970db
- Reported candidate tree: e7828313444e3563e30d71c4f4fa1225f018b104

The identifiers above are recorded as source-tree identifiers in the research notes, not release commit identifiers.

## Preserved patch

- File: patches/cyber-pacman-v1.2.patch
- Size: 4,941 bytes
- Recorded SHA-256: 5a5c4866bc78b50fd1e8ba2944543f24b087ba5cb0ce23b52987fdda326de884
- Scope: callback.c, conf.c, conf.h and pacman-conf.c
- Recorded change count: 66 insertions, 3 deletions

The checksum manifest is SHA256SUMS. A matching digest identifies the preserved patch bytes; it does not prove that the patch applies cleanly to every Pacman revision.

## ARM package recipe discrepancy

The official installed package was reported as pacman-7.1.0.r9.g54d9411-4-aarch64.

The recovery package BUILDINFO recorded a PKGBUILD SHA-256 of:

~~~text
0bb04fd4474f2709d6ef65e01f76e507d7bc294b298a906e3f1e19626f184dc0
~~~

The retrieved public recipe was reported with SHA-256:

~~~text
bc9cc8ad709ced9fdac85b779c867723ba3e5f8be4eccd3417d1b04bf852bf95
~~~

The public recipe reference was recorded as commit 9234c345c2af760eaf12b7f50d41a689bef1743f. The discrepancy remains unresolved. It is a provenance verification item, not evidence of malicious tampering.

## Signed Android deployment

The operator reports native installation of independently built, signed 1.2-2 with official Pacman and official libalpm unchanged. Revision 1.2-2 retains the validated compiled binaries; only launchers and package metadata were revised from 1.2-1. The exact official recipe discrepancy remains open; the candidate is not a certified reproduction of the official build. See [deployment evidence summary](ANDROID_RELEASE.md).

## Snapshot limitations

This repository contains the preserved patch and documentation. It does not contain a complete upstream source checkout, the full downstream source tree, a validated PKGBUILD, production binaries, private signing keys or raw device logs. Preservation of those materials on the research device is reported but not independently verified here.