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

## Acceptance and publication state

- A07.3 was accepted as reported.
- The repository records the checkpoint summaries, not the raw logs or a forensic device image.
- Independent review of the underlying test evidence remains pending.
- A08.1 remains a proposed Android research checkpoint. It has not started and is not a completed result.
- Android AArch64 remains the active authorized scope.
- ThinkPad / x86_64 work remains deferred until the Android edition is functional.
- No production release or upstream submission is claimed.

## Interpretation

A passing laboratory transaction is evidence for that fixture and configuration only. It does not establish general package-manager compatibility, production safety, update reliability, HTTPS security, build reproducibility or upstream acceptance.