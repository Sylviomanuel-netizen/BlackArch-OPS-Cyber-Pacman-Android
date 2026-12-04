# Test inventory

## Reported completed exercises

| **TEST AREA** | **CHECKPOINT** | **REPORTED OUTCOME** |
|:---|:---|:---|
| Private fakeroot TCP runtime | A06.1-R3 | Simulated ownership; real kernel UID unchanged; loopback bind/listen |
| Transaction and installation | A06.1-R5 | 6/6 transactions; 12/12 package installation operations |
| Progress rendering | A06.1-R5 | 6/6 style checks; zero progress frames with NoProgressBar |
| Signature policy | A06.2-R1 | Trusted accepted; unsigned, altered and untrusted rejected |
| Recovery rehearsal | A07.1 | Official package authentication and private-root rollback rehearsal |
| Package-level rollback | A07.2 | Official package restored in a private root |
| Download and removal | A07.3 | 2/2 signed local-HTTP download/install/removal cycles |

All outcomes are based on operator-provided transcripts and have not been independently reproduced for this publication.

## Pending test coverage

- Narrow terminal widths and terminal resize behavior.
- Unicode wcwidth differences across terminals, fonts and locales.
- Color enabled/disabled and redirected/non-interactive output.
- ASCII fallback and missing glyph behavior.
- Simultaneous option settings and precedence regression tests.
- Package upgrades, downgrades and interrupted transactions.
- Dependency resolution and scriptlet behavior in a disposable full root.
- HTTPS transport, repository metadata and keyring lifecycle.
- Clean reproducible AArch64 packaging and complete provenance.
- x86_64 testing after the Android milestone is complete.

## Evidence policy

Do not publish raw device logs, internal file paths, account identifiers, IP addresses, private keys, signing tokens or internal Central Command records. Publish sanitized, reproducible summaries only.