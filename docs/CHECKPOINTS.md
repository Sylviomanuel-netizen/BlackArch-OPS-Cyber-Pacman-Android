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

## Acceptance and publication state

- A07.3 was accepted as reported.
- The repository records the checkpoint summaries, not the raw logs or a forensic device image.
- Independent review of the underlying test evidence remains pending.
- A08.1 through A08.6 are complete as reported, including authorized native installation.
- Android AArch64 remains the active authorized scope.
- ThinkPad / x86_64 work remains pending separate planning and authorization.
- No public binary release or upstream submission is claimed.

## Interpretation

A passing laboratory transaction is evidence for that fixture and configuration only. It does not establish general package-manager compatibility, production safety, update reliability, HTTPS security, build reproducibility or upstream acceptance.