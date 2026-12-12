![BLACKARCH OPS | Cyber Pacman](Cyber%20Pacman_%20BlackArch%20Neon%20Ops.png)

<h1 align="center">BlackArch OPS | Cyber Pacman</h1>
<p align="center"><strong>BLACKARCH OPS | Research &amp; Investigation</strong></p>

<p align="center">
  <a href="https://blackarch.org/"><img alt="BlackArch" src="https://img.shields.io/badge/BlackArch-101015?style=for-the-badge&amp;logo=archlinux&amp;logoColor=E82127"></a>
  <a href="https://archlinux.org/"><img alt="Arch Linux" src="https://img.shields.io/badge/Arch_Linux-101015?style=for-the-badge&amp;logo=archlinux&amp;logoColor=E82127"></a>
  <a href="https://gitlab.archlinux.org/pacman/pacman"><img alt="Pacman" src="https://img.shields.io/badge/Pacman-101015?style=for-the-badge&amp;logo=archlinux&amp;logoColor=E82127"></a>
  <img alt="AArch64 research" src="https://img.shields.io/badge/AArch64-ANDROID_RESEARCH-101015?style=for-the-badge&amp;logo=android&amp;logoColor=E82127">
  <img alt="C language" src="https://img.shields.io/badge/C-101015?style=for-the-badge&amp;logo=c&amp;logoColor=E82127">
  <img alt="GPL-2.0-or-later" src="https://img.shields.io/badge/GPL-2.0--or--later-101015?style=for-the-badge&amp;logo=gnu&amp;logoColor=E82127">
</p>

[English](README.md) · [Español](README.es.md) · [BLACKARCH OPS profile](https://github.com/Sylviomanuel-netizen)

Independent research into optional Pacman terminal progress-rendering modes: **CyberProgress** and **StealthMatrix**. The repository preserves a four-file downstream patch and documents the signed V1.2-2 native deployment on BlackArch Android AArch64.

> **ANDROID AARCH64 · OPERATIONAL (REPORTED):** A08.6 passed on the operator's Android chroot; A09 validation and recovery, A10.1 local reproducibility and A10.2-B4 upstream identity and source lineage checks are now complete as reported. The original Pacman remains intact. This private repository documents the deployment; it does not distribute an installer or an official Arch Linux / BlackArch release.

## Latest checkpoint | 2026-12-10

C4-I.4-A.5 PASS (operator-reported): [cryptographic validation](docs/ANDROID_KEYRING_VALIDATION.md). C4-I.5 private release-readiness preparation is in progress: [readiness gates](docs/ANDROID_RELEASE_READINESS.md). Production signing, live installation, binary upload, public distribution and desktop development remain on HOLD.

## Project at a glance

| **FIELD** | **DETAILS** |
|:---|:---|
| Installed Android version | Cyber Pacman `1.2-2` (reported) |
| Private Android candidate | Cyber Pacman `1.2-3` AArch64, unsigned |
| Upstream project | [Pacman](https://gitlab.archlinux.org/pacman/pacman) |
| Current research target | AArch64 / BlackArch Android |
| Current checkpoint | C4-I.4-A.5 cryptographic closure PASS (reported); C4-I.5 private readiness preparation in progress. [Validation](docs/ANDROID_KEYRING_VALIDATION.md) · [Readiness](docs/ANDROID_RELEASE_READINESS.md) |
| Patch scope | Four Pacman frontend files; 66 insertions and 3 deletions |
| Library boundary | This patch does not modify libalpm |
| x86_64 / ThinkPad | Further testing deferred until after Android release and separate Central Command authorization |
| Release status | Signed `1.2-2` installed as reported. `1.2-3` remains unsigned and uninstalled. Production signing, live installation and distribution HOLD. |
| Evidence status | Owner-supplied terminal transcripts; independent device-evidence review pending |

## Quick usage (installed Android edition)

~~~bash
cyber-pacman --version
cyber-pacman-conf CyberProgress
CYBER_PACMAN_STYLE=stealth cyber-pacman-conf StealthMatrix
CYBER_PACMAN_STYLE=stealth cyber-pacman -Q pacman
~~~

The optional local `stealth-pacman` launcher was also reported working; it is not part of the signed package. See the [Android deployment and usage guide](docs/ANDROID_RELEASE.md) for configuration, authorized upgrade commands, compatibility checks and rollback.

## 01 / Features

| **MODE** | **RENDERING** | **BEHAVIOR** |
|:---|:---|:---|
| **CyberProgress** | ▓ filled · ▒ remaining · ◆ marker | Red/grey cyber progress treatment when terminal width and Unicode support permit |
| **StealthMatrix** | · cells · ◆ marker | Minimal matrix-style progress treatment; takes priority over CyberProgress |
| **ASCII fallback** | # filled · - remaining · > marker | Used when the required Unicode glyph widths are unavailable |
| **NoProgressBar** | No progress bar | Existing Pacman behavior; suppresses progress display |

Illustrative preview only:

~~~text
CyberProgress  [▓▓▓▓▓▓▓◆▒▒▒▒▒▒]  50%
StealthMatrix  [·······◆······]  50%
~~~

These examples are not captured screenshots. Color output depends on Pacman's color setting; Unicode rendering depends on terminal glyph-width checks. See [Rendering behavior](docs/RENDERING.md).

## 02 / Technical modules

| **MODULE** | **DOCUMENTATION** | **PURPOSE** |
|:---|:---|:---|
| **01 / Architecture** | [Architecture](docs/ARCHITECTURE.md) | Patch boundaries, configuration parsing and renderer flow |
| **02 / Android lab** | [Android laboratory](docs/ANDROID_LAB.md) | AArch64 test scope and isolation model |
| **03 / Rendering** | [Rendering matrix](docs/RENDERING.md) | Glyphs, colors, precedence and fallback behavior |
| **04 / Checkpoints** | [Research checkpoints](docs/CHECKPOINTS.md) | Reported test results and limitations |
| **05 / Provenance** | [Source provenance](docs/PROVENANCE.md) | Upstream anchors, patch identity and unresolved recipe discrepancy |
| **06 / Packaging** | [Packaging status](packaging/README.md) | Release blockers and package boundaries |
| **07 / Tests** | [Test inventory](tests/README.md) | Laboratory exercises and coverage |
| **08 / Reproducibility** | [Reproducibility report](docs/REPRODUCIBILITY.md) | Clean rebuild, final binary and package comparisons |
| **09 / Recovery** | [Recovery report](docs/RECOVERY.md) | Cancellation, revision lifecycle and selective backup restoration |

## 03 / Reported validation

**A08.6 milestone:** signed 1.2-2 installed natively using official Pacman; 19 package entries, zero altered; nine payload files verified; both installed launchers and repository/query equivalence passed. See [Android deployment](docs/ANDROID_RELEASE.md).

The following results are transcribed from operator-provided terminal output. They have not been independently reproduced or forensically reviewed from the Android device.

| **CHECKPOINT** | **REPORTED RESULT** |
|:---|:---|
| A06.1-R3 | Private TCP fakeroot runtime; simulated UID 0 while kernel UID remained 1001; successful bind/listen on 127.0.0.1; original system files unchanged |
| A06.1-R5 | 6/6 transactions; 12/12 package installations; 6/6 progress-rendering checks; NoProgressBar produced zero captured progress frames |
| A06.2-R1 | Trusted package accepted; unsigned, tampered and untrusted-signature packages rejected; zero rejected packages installed |
| A07.1 | Official recovery package signature verified; activation and rollback rehearsed in a private laboratory |
| A07.2 | Official Pacman package installed and reinstalled in a private root; original payload and saved configuration verified |
| A07.3 | 2/2 signed local-HTTP download/install/removal cycles; custom glyph and ANSI color output observed; temporary loopback server stopped |

**Important test boundaries:** A07.3 used a temporary HTTP server bound to loopback, not a production HTTPS repository. A07.2 used **-dd** and **--noscriptlet** in an empty laboratory root, so it does not establish dependency-resolution or scriptlet behavior. The private fakeroot helper is not a security sandbox and is not part of the Pacman patch.

### Latest research milestones (reported)

| Checkpoint | Result |
|---|---|
| A09.2–A09.3 | Installed-mode visual validation and 20 isolated terminal regression transactions; 40/40 payload checks |
| A09.4 | Cancellation, pre-commit interruption, stale-lock handling, revision lifecycle and selective recovery; 3,077 restored files and 1,008 historical DB records |
| A10.1 | 831 source entries verified; 57/57 clean build tasks; 2/2 final binaries and 9/9 payloads byte-identical |
| A10.1-D3 | 20/22 archive entries identical for tested attributes/content; only BUILDINFO and MTREE differ; complete archive not byte-identical |
| A10.2-B3 | 5/5 exact Git tree checkpoints; distribution and Cyber Pacman patches applied and reversed in isolation |
| C4-D.2–D.3 | Private AArch64 `1.2-3` package built. All nine payload files and static audit checks passed. |
| C4-D.4.1–D.4.3 | Android isolation and authenticated staging established; launchers, mode directives and both ABI rejection paths passed as reported. |
| C4-D.4.4 | HOLD: the isolated transaction could not locate the laboratory signing key. No fixture installation completed; original system checks passed afterward. |

Local reproducibility and source lineage are established as reported for the examined environment. A10.2-B4 matched the official HTTPS-fetched commit and tree; no embedded commit signature was found. Independent device-evidence review, GPL compliance and final release audit remain pending. ThinkPad remains deferred and public distribution is on HOLD.

See the complete [checkpoint record](docs/CHECKPOINTS.md), [reproducibility report](docs/REPRODUCIBILITY.md) and [recovery report](docs/RECOVERY.md).

## 04 / Security and release status

- The original system /usr/bin/pacman, /usr/bin/pacman-conf and /etc/pacman.conf were checked against recorded hashes in the supplied test transcripts.
- The patch is a frontend experiment; it does not replace libalpm or provide package-signing infrastructure.
- Signature-policy tests were performed with isolated keyrings and test packages.
- A signed package was built and installed on the Android chroot; no package binary, installer or signing key files are distributed in this repository.
- The exact official ARM package recipe provenance remains unresolved. This is an open verification issue, not evidence of malicious activity.
- The Android `1.2-2` deployment reached its reported functional milestone. The final `1.2-3` candidate passed isolated rendering, launcher, signature-enforced installation and removal checks as reported. The historical key lookup failure was superseded by successful laboratory recovery.

Read [SECURITY.md](SECURITY.md), [source provenance](docs/PROVENANCE.md), and the [roadmap](ROADMAP.md) before reusing any artifact.

## 05 / Source patch

The preserved patch is [patches/cyber-pacman-v1.2.patch](patches/cyber-pacman-v1.2.patch).

From the repository root, verify its recorded digest:

~~~bash
sha256sum -c SHA256SUMS
~~~

Expected SHA-256:

~~~text
5a5c4866bc78b50fd1e8ba2944543f24b087ba5cb0ce23b52987fdda326de884  patches/cyber-pacman-v1.2.patch
~~~

This initial snapshot does not include a complete upstream source checkout, a validated PKGBUILD, production binaries, signing keys, or raw device logs. A matching patch digest establishes file identity only; it does not prove build reproducibility or upstream compatibility.

## 06 / References and independence

[Pacman upstream](https://gitlab.archlinux.org/pacman/pacman) · [Pacman contribution guide](https://pacman.archlinux.page/submitting-patches.html) · [Arch Linux](https://archlinux.org/) · [BlackArch](https://blackarch.org/) · [GNU GPL](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html)

This is an independent research project. It is not affiliated with, endorsed by, or an official distribution of Arch Linux, Arch Linux ARM, BlackArch or the Pacman maintainers. Preserve upstream copyright and license notices when redistributing derived source.

**BLACKARCH OPS | Research. Render. Verify. Preserve.**

[BLACKARCH OPS profile](https://github.com/Sylviomanuel-netizen) · [Hydra Lab](https://github.com/Sylviomanuel-netizen/BlackArch-OPS-Hydra-Lab) · [Traffic Ops](https://github.com/Sylviomanuel-netizen/BlackArch-OPS-Traffic-Ops) · [SimpleX](https://github.com/Sylviomanuel-netizen/BlackArch-OPS-SimpleX)


## Android AArch64 | V1.2-3 Source Distribution

- [Source code](android/1.2-3/)
- [Distribution status and limitations](docs/ANDROID_SOURCE_DISTRIBUTION.md)
- [Build documentation](android/1.2-3/BUILDING.md)
- [Release status](android/1.2-3/RELEASE-STATUS.md)

V1.2-3 is a privately validated Android candidate.
Independent recipient reconstruction remains unverified.
Production deployment and desktop x86_64 compatibility
are not established.
