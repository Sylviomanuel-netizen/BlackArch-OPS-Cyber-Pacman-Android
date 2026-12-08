# Research checkpoints

**Evidence classification:** operator-supplied terminal transcripts. The underlying Android device evidence has not been independently reviewed for this repository publication.

| **PHASE** | **REPORTED RESULT** | **LIMITATION / NOTE** |
|:---|:---|:---|
| A06.1-R3 | Private TCP fakeroot runtime passed. Simulated UID was 0 while kernel UID remained 1001. Socket bind/listen succeeded on 127.0.0.1. Original Pacman, pacman-conf and pacman.conf hashes matched before and after. | Demonstrates the reported test process and loopback behavior, not a security sandbox or real root privilege. |
| A06.1-R5 | Six transactions passed; twelve package installation operations passed; six progress-rendering checks passed. NoProgressBar produced zero captured progress frames. | Two synthetic packages were used in each transaction. Raw transcripts are not included. |
| A06.2-R1 | Trusted package accepted. Unsigned, tampered and untrusted-signature package inputs rejected. Zero rejected packages installed. | Isolated test keyrings and synthetic package inputs; not a production repository trust configuration. |
| A07.1 | Official Arch Linux ARM recovery package signature reported verified. Original Pacman and related artifacts were restored in a private laboratory rehearsal. | Laboratory-only activation and rollback; no live system package replacement. |
| A07.2 | Official Pacman package installed, experimental candidate staged, then official package reinstalled in a private root. Original binaries and saved configuration were verified. | Used -dd and --noscriptlet in an empty private root; dependency resolution and scriptlet execution were intentionally not tested. |
| A07.3 | Two signed local-HTTP download/install/removal cycles passed. Custom glyphs and ANSI colors were observed. Temporary loopback HTTP server was stopped. | HTTP fixture bound to loopback; no production HTTPS repository or remote transport test. |

## A08 / Android deployment

| Phase | Reported outcome |
|---|---|
| A08.1–A08.3-R1 | Dependency inventory, 295/295 build tasks, private packaging and signing |
| A08.4-A | Signed 1.2-1 payload and tamper checks |
| A08.4-B1 | Signed 1.2-2, fail-closed exit 78, unchanged compiled binaries |
| A08.4-B2 | Private signed install/upgrade/removal/reinstallation; unsigned rejected |
| A08.5-A–A-R3 | Preflight, 43 effective hooks reviewed, collision checks, 38 MiB recovery archive verified against live files |
| A08.5-B / B-R1 | Safe stops on repository signature key mismatch and equivalent DBPath spelling |
| A08.5-B-R2 | Native signed install with dependencies and hooks active; nine payload files matched; 19 entries, zero altered |
| A08.6 | Installed launchers, style directives, query/repository equivalence, invalid style rejection and original checksums passed |

See [Android deployment](ANDROID_RELEASE.md) for limitations and operational usage.

## A09 / Native regression and recovery

| Phase | Reported outcome | Boundary |
|---|---|---|
| A09.1 | Official ABI hash checks; 19 package entries, zero altered; configuration differs from historical backup in ILoveCandy setting | Origin of config difference unconfirmed |
| A09.2 | Both installed frontends used in isolated signed-fixture PTY transactions; CyberProgress and StealthMatrix distinct glyph counts and completion frames | Private laboratory, direct frontend execution |
| A09.3 | Widths 40/60/120, locale and color fallback, precedence, NoProgressBar, noninteractive output and dynamic resizing; 20/20 reported regression transactions and 40/40 payload checks | 40-column text may exceed terminal width; no universal rendering certification |
| A09.4 | Cancellation and SIGINT at confirmation, stale-lock tests, consistency detection/restoration, signed revision lifecycle and selective backup restore passed | Not mid-write interruption, full OS recovery or live rollback |

See [Recovery](RECOVERY.md).

## A10 / Reproducibility and source lineage

| Phase | Reported outcome | Boundary |
|---|---|---|
| A10.1-A–B3 | Recovered toolchain and recipe; 831 source entries matched; historical staging matched both signed binaries | Exact official ARM recipe discrepancy open |
| A10.1-C1-R1–C3 | Manifest ordering reconciled; 57/57 clean build tasks; raw and final binary pairs 2/2 byte-identical | Same Android environment; no independent third-party reproduction |
| A10.1-D1–D3 | Independent local package generation; 9/9 payloads; 22 archive entries in same order, 20 identical; differences isolated to BUILDINFO and its MTREE record | Full archive NOT byte-identical |
| A10.2-A–B2 | Patch and reference checksums, reverse applicability, 830 upstream blob entries, four identical GPL license copies | Local archive identity, not external authentication |
| A10.2-B3 | Five exact Git tree matches; combined ARM64 distribution patch scope 11 paths; Cyber Pacman scope four paths; both transformations reversible | Individual seven distribution patch transitions not replayed |
| A10.2-B4 | Official HTTPS fetch, exact commit/tree hashes and relationship, Git fsck and license match | No embedded commit signature; author authentication not established |

See [Reproducibility](REPRODUCIBILITY.md) and [Provenance](PROVENANCE.md).

## C4-D / Private Android AArch64 candidate (historical)

The initial hold and pending actions below describe the historical attempt. C4-D.4.4-R1 and D.4.5 subsequently passed; see [C4-G.4 closure](ANDROID_CLOSURE.md).

| Phase | Reported result | Boundary |
|---|---|---|
| C4-D.1 | PASS. Staging payload and original Pacman ABI verified. | Private staging. |
| C4-D.2 | PASS. Generated the `1.2-3` package and verified nine payload files, ownership and modes. | Private, unsigned build. |
| C4-D.3 | PASS. Static archive and ELF review, local SONAME and ALPM symbol checks, launcher and configuration review. The installed `1.2-2` owns all nine existing paths. | Static evidence only; later runtime observations are recorded below. |
| C4-D.4.1 | Isolation established as reported after the initial rootless namespace failures. Privileged network/mount isolation was followed by privilege dropping for the test process. | The kernel lacks user/PID namespaces. Tests use filesystem and network boundaries; active loopback inside the private namespace serves fakeroot. |
| C4-D.4.2 | PASS. Candidate archive authenticated and extracted into private Android staging. | Active installation remains `1.2-2`. |
| C4-D.4.3 | PASS. Launchers, both mode directives and intentional ABI mismatch checks passed; both launchers rejected the mismatch with exit 78. | Private functional checks; no host installation. |
| C4-D.4.4 | HOLD. Both fixtures passed external `gpgv` authentication. Inside the isolated transaction, Pacman could not locate the laboratory signing key and CyberProgress exited 1 during package loading. | No fixture installation completed; StealthMatrix was not reached. The later diagnostic found the fixture key present but expired. |
| C4-D.4.4 / keyring diagnostic | Completed as reported. GnuPG found the same key with default and explicit keyrings, both with and without fakeroot; listings marked it expired and signature status included KEYEXPIRED and EXPKEYSIG. | Key expired on 2026-12-04 at 23:12:24 UTC. Zero candidate transactions ran during the diagnostic; original-system checks passed. |
| C4-D.4.5 | Final closure pending. Post-failure checks matched the original Pacman, pacman-conf, libalpm, pacman.conf and active `1.2-2` version. | Preservation of the failed attempt passed; successful rendering transactions are still required before closing the functional sequence. |

Archive `blackarch-ops-cyber-pacman-1.2-3-aarch64.pkg.tar.zst` measures **123,078 bytes**. Its recorded SHA-256 is `4bae556180e7c9bc6fc05374be79448452ee092339e52c2ce7d1d0a86f995405`. See [packaging](../packaging/README.md) for the candidate metadata.

C4-D.3 found ELF64 AArch64 PIE binaries with full RELRO, non-executable stacks and no RPATH or RUNPATH entries. The local `libalpm.so.16` and `libarchive.so.13` SONAMEs matched, `GLIBC_2.38` was present, and the checked `alpm_*` imports matched local exports. Two installed files matched the candidate payload byte for byte and seven differed. The reported audit left the installed package and the original Pacman binaries and libalpm intact.

The diagnostic identifies an expired fixture key, not an absent public key. GnuPG's [gpgv documentation](https://gnupg.org/documentation/manuals/gnupg/gpgv.html) explains why the earlier cryptographic verification did not establish key validity: gpgv does not check key expiration or revocation. A zero exit code or VALIDSIG alone is insufficient for the laboratory acceptance gate.

Prepare fresh fixture signatures and explicit validity checks before retrying the two blocked rendering transactions. Creation of any new laboratory key/signatures awaits a narrowly scoped authorization because the current C4-D.4 grant excludes signing. The proposed revision signs only unchanged synthetic alpha/bravo package copies, using a temporary 30-day key; the candidate remains unsigned. Keep signature enforcement, the real system clock and isolation intact. The launchers and ABI guard already passed; earlier rendering/lifecycle campaigns remain historical baselines. Keep the lab separate from BlackArch Termux.

ThinkPad preparation verified that a private copy of QEMU 11.1.3 exposes the ARM `virt` machine. No AArch64 guest boot or candidate execution was reported there. Further ThinkPad testing follows the Android release milestone with separate Central Command authorization.

## Acceptance and publication state

- A07.3 was accepted as reported.
- The repository records the checkpoint summaries, not the raw logs or a forensic device image.
- Independent review of the underlying test evidence remains pending.
- A08.1 through A08.6 are complete as reported, including authorized native installation.
- Latest checkpoint is C4-G.4 PASS (2026-12-08). Both rendering modes, final native package lifecycle and preservation passed as reported. See [closure](ANDROID_CLOSURE.md).
- C4-E/F technical source review and build materials prepared as reported; final GPL compliance and release audit remain pending. Production signing and public release require separate authorization.
- Android AArch64 remains the active validation scope. ThinkPad testing is deferred until after the Android release milestone.
- No public binary release or upstream submission is claimed.

## Interpretation

A passing laboratory transaction is evidence for that fixture and configuration only. It does not establish general package-manager compatibility, production safety, update reliability, HTTPS security, universal build reproducibility or upstream acceptance. The narrower local reproducibility result is documented separately in A10.1.