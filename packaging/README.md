## Current Android release-readiness state | C4-I.4-A.5 / C4-I.5 | 2026-12-10

The operator-reported C4-I.4-A.5 cryptographic closure passed. See [cryptographic validation](../docs/ANDROID_KEYRING_VALIDATION.md) and [private release-readiness checklist](../docs/ANDROID_RELEASE_READINESS.md).

- Active Android installation: 1.2-2, preserved.
- Final 1.2-3 candidate: 92,873 bytes, SHA-256 `71c7551e366e1f3fe070248dacfedac0121f5eefd9df83f58705ee22390754fa`; original archive remains unsigned.
- Isolated positive and negative Pacman/libalpm transaction tests: PASS as reported.
- Production keyring/configuration unchanged; no live 1.2-3 installation.
- Source completeness, exact ARM recipe provenance, component-level GPL review and independent reproduction remain release gates.
- Production signing, live installation, binary upload, public distribution and x86_64 work remain HOLD.

C4-I.5 is private documentation/evidence preparation only. It does not authorize a release or change the historical package records below.

---

# Packaging status

## Android AArch64 | V1.2-2

A signed downstream package was built and natively installed on the operator's Android chroot. A08.6 passed as reported. The repository does not distribute the package archive, detached signature, public key file, validated PKGBUILD or installer.

| Item | Reported value |
|---|---|
| Package | blackarch-ops-cyber-pacman |
| Version | 1.2-2 |
| Architecture | aarch64 |
| Installed size | ~0.38 MiB |
| Dependencies | pacman, glibc, libarchive, bash, coreutils |
| Signature | Ed25519, independently checked against pinned fingerprint on device |
| Native payload | Nine regular files; 19 package inventory entries; zero altered |
| Original Pacman and libalpm | Preserved |

Revision 1.2-1 was staged privately using a TCP fakeroot runtime. Revision 1.2-2 retains the compiled binaries, revises the launchers to stop on compatibility mismatch, and updates package metadata. No official executable or library is replaced.

The native transaction used official Pacman, strict local signature policy, root-owned staging and a dedicated release keyring with no remote repositories registered in the temporary configuration. Dependency checks and system hooks remained active. See [Android deployment](../docs/ANDROID_RELEASE.md) for operating and recovery details.

## Android AArch64 | final native candidate V1.2-3

Final C4-G native archive: **92,873 bytes**, SHA-256 `71c7551e366e1f3fe070248dacfedac0121f5eefd9df83f58705ee22390754fa`. Original unsigned; temporary signed copy passed isolated install/removal, nine payload and ownership checks, 19 inventory entries with zero altered. Native BUILDINFO is not makepkg-generated. See [closure](../docs/ANDROID_CLOSURE.md).

## Android AArch64 | historical C4-D candidate V1.2-3

| Item | Reported value |
|---|---|
| Archive | `blackarch-ops-cyber-pacman-1.2-3-aarch64.pkg.tar.zst` |
| Size | 123,078 bytes (compressed) |
| SHA-256 | `4bae556180e7c9bc6fc05374be79448452ee092339e52c2ce7d1d0a86f995405` |
| Dependencies | pacman, glibc, libarchive, bash, coreutils |
| Payload | Nine regular files verified against the package recipe |
| Signature and deployment | Unsigned; not installed on the active system; executed only in the private Android laboratory |
| Validation | C4-D.4.3 launchers and ABI guard passed as reported. C4-D.4.4 initially stopped during key lookup; subsequent R1 recovery passed. |

The private binary recipe packaged the staged executables without compiling them during C4-D.2. Makepkg reported a formatting warning for `PACKAGER`. The audit found all nine destination paths already owned by the installed `1.2-2`. See [the checkpoint record](../docs/CHECKPOINTS.md#c4-d--private-android-aarch64-candidate).

## Remaining distribution gates

- Resolve the exact official ARM recipe provenance discrepancy.
- Preserve and review the actual recipe and full source/build inputs; independently reproduce the build.
- Review license/source distribution obligations before distributing binaries.
- Complete native upgrade/downgrade and interrupted-transaction recovery coverage.
- Validate HTTPS repository metadata, trust distribution and key lifecycle if a repository is planned.
- Independently review sanitized device evidence and exercise recovery restoration in a disposable environment.
- Obtain separate authorization before publishing package artifacts or beginning x86_64 deployment.

No public binary release or official upstream endorsement is claimed. Do not replace installed Pacman or reuse laboratory trust material for operational repositories.
