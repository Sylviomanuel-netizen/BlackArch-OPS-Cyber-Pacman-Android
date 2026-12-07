# Changelog

## V1.2-3 private Android candidate | C4-D.1–C4-D.4.1

- Verified the staging payload and built the private AArch64 package. All nine payload files passed inspection.
- Completed the static package audit, including archive contents, ELF hardening, checks against local library dependencies and review of the launchers and mode configurations. The installed `1.2-2` owns all nine existing paths.
- Verified package and original ABI integrity for the C4-D.4.1 preflight. Two Android network namespace attempts failed, so isolation and functional validation of the packaged `1.2-3` remain pending.
- The signed `1.2-2` remains the reported native Android deployment. The `1.2-3` archive is unsigned, has not been installed or executed, and remains on public release hold.

## V1.2-2 Android research documentation | A09–A10.2-B4

- Record native signed deployment (A08.5-B-R2/A08.6) and preserve original Pacman/libalpm boundaries.
- A09.2–A09.3: isolated installed-mode visual tests and 20 terminal regression transactions, 40/40 payload checks.
- A09.4: pre-commit cancellation and interruption, stale-lock and consistency exercises, signed revision lifecycle, selective restoration of 3,077 files and 1,008 DB records.
- A10.1: clean 57-task rebuild, two raw and two staged binary matches, nine identical payloads. Full archive remains non-identical; BUILDINFO and dependent MTREE differences isolated.
- A10.2-B3: local upstream archive tree identity, combined distribution patch and Cyber Pacman patch reversibility, five exact tree checkpoints; GPL license copies identical.
- A10.2-B4: official HTTPS upstream fetch, exact commit/tree identity and Git fsck passed; no embedded signature found.
- Preserve compiler warnings, official recipe discrepancy, GPL compliance, third-party review and final audit as open items.
- Documentation only; no binary release, upstream submission, source patch or banner changes. Public release HOLD.

## V1.2 research snapshot | 2026-12-03

- Preserve the original four-file CyberProgress / StealthMatrix patch.
- Record reported AArch64 build and runtime validation, strict signature cases, private recovery exercises, signed local-HTTP download and removal tests.
- Document the unresolved Arch Linux ARM PKGBUILD provenance discrepancy.
- Keep the Android AArch64 edition as the active research scope.
- Keep ThinkPad / x86_64 development deferred until Android reaches its functional milestone.
- No production release or upstream submission.

## Repository publication | 2026-12-04

- Establish the BLACKARCH OPS README architecture and bilingual navigation.
- Add a repository-native matte-black / tactical-red SVG banner.
- Add architecture, Android laboratory, rendering, checkpoint, provenance, packaging and test documentation.
- Preserve the V1.2 patch and its recorded SHA-256.