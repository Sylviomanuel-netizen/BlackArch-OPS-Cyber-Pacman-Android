# Source provenance

## Upstream reference

- Project: [Pacman](https://gitlab.archlinux.org/pacman/pacman)
- Reported upstream anchor: 54d94116164b0b2202c6061c4a59c6f3e70820d8
- Reported Android downstream reference tree: b63e8a7adb1b6c969d1171822fc7010045a970db
- Reported candidate tree: e7828313444e3563e30d71c4f4fa1225f018b104

The reported upstream anchor is a commit identifier; the downstream reference and candidate identifiers are Git tree object IDs, not commit IDs. A10.2-B2 independently calculated the local archive's Git tree ID from its contents in memory (operator-reported), matching the historical upstream record: `9dc1e247c594720387187fb50ef709c87a4ab4a3`. A10.2-B4 subsequently confirmed this relationship through an official HTTPS fetch, as reported by the operator.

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

## A10.2-B3 / Local source lineage

| Step | Tree ID | Reported result |
|---|---|---|
| Upstream archive | `9dc1e247c594720387187fb50ef709c87a4ab4a3` | PASS |
| Apply combined ARM64 distribution patch | `b63e8a7adb1b6c969d1171822fc7010045a970db` | PASS |
| Apply Cyber Pacman patch | `e7828313444e3563e30d71c4f4fa1225f018b104` | PASS |
| Reverse Cyber Pacman patch | `b63e8a7adb1b6c969d1171822fc7010045a970db` | PASS |
| Reverse combined distribution patch | `9dc1e247c594720387187fb50ef709c87a4ab4a3` | PASS |

- Historical upstream TAR SHA-256: `49e9f94553e8d3589830e2023ac0f536389cc01356a349236ea45770d482940f`.
- Combined ARM64 distribution patch SHA-256: `ace5cfc6bce3ef873c70d59e94a7ea762e756ae795279c92f4fb48b0bdba0b9f`.
- Patch-chain evidence manifest SHA-256: `3cc4e45457d2aa5da6fac6358d8fb2a753e5fa3f64bdf016150f257887844e71`.
- The local upstream archive had 824 regular files and six symlinks; 830 Git blob entries. The reference and candidate each had 831. Combined distribution patch changed exactly 11 paths, Cyber Pacman patch exactly four.
- All five tree IDs and both reversals matched; original inputs and system integrity checks passed. The seven constituent distribution patches were not replayed individually.
- Four GPL COPYING copies (archive, release source, recipe and installed file) shared SHA-256 `ab15fd526bd8dd18a9e77ebc139656bf4d33e97fc7238cd11bf60e2b9b8666c6`. Original notices were present in all four modified frontend files. This is not a completed GPL compliance audit.
- Historical embedded PROVENANCE.txt predates native installation and says deployment was not executed. This statement is historical, superseded by the reported A08.5-B-R2 and A08.6 deployment checkpoints. The signed package is not rewritten.
## A10.2-B4 / External upstream identity (reported)

- Authorized shallow fetch from https://gitlab.archlinux.org/pacman/pacman.git with TLS verification enabled.
- Commit: `54d94116164b0b2202c6061c4a59c6f3e70820d8`; tree: `9dc1e247c594720387187fb50ef709c87a4ab4a3`. Both object hashes and their relationship matched; Git fsck passed.
- COPYING SHA-256 matched the historical license. No embedded commit signature found; author signature authentication is not established.
- Evidence manifest SHA-256: `7ef55f329fa03be2426368b4568b41e3578f35e22d90a1f78f737ce5e708ff4f`. Five listed evidence files verified in the operator transcript; the bare repository itself is not covered by that manifest.
- Original ABI checks passed; installed package reported 19 entries, zero altered. No installation or keyring changes reported.
- Exact official ARM PKGBUILD discrepancy remains unresolved. Independent evidence review and GPL compliance remain pending.

## Signed Android deployment

The operator reports native installation of independently built, signed 1.2-2 with official Pacman and official libalpm unchanged. Revision 1.2-2 retains the validated compiled binaries; only launchers and package metadata were revised from 1.2-1. The exact official recipe discrepancy remains open; the candidate is not a certified reproduction of the official build. See [deployment evidence summary](ANDROID_RELEASE.md).

## Snapshot limitations

This repository contains the preserved patch and documentation. It does not contain a complete upstream source checkout, the full downstream source tree, a validated PKGBUILD, production binaries, private signing keys or raw device logs. Preservation of those materials on the research device is reported but not independently verified here.