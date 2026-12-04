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

## Remaining distribution gates

- Resolve the exact official ARM recipe provenance discrepancy.
- Preserve and review the actual recipe and full source/build inputs; independently reproduce the build.
- Review license/source distribution obligations before distributing binaries.
- Complete native upgrade/downgrade and interrupted-transaction recovery coverage.
- Validate HTTPS repository metadata, trust distribution and key lifecycle if a repository is planned.
- Independently review sanitized device evidence and exercise recovery restoration in a disposable environment.
- Obtain separate authorization before publishing package artifacts or beginning x86_64 deployment.

No public binary release or official upstream endorsement is claimed. Do not replace installed Pacman or reuse laboratory trust material for operational repositories.
