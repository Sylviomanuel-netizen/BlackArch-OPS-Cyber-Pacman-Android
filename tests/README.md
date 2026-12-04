# Test inventory

## Reported completed exercises

| Test area | Checkpoint | Reported outcome |
|---|---|---|
| Private TCP fakeroot | A06.1-R3 | Simulated UID 0; real UID unchanged; loopback bind/listen |
| Transactions and rendering | A06.1-R5 | 6/6 transactions, 12/12 installs, 6/6 rendering checks; NoProgressBar zero frames |
| Signature policy | A06.2-R1 | Trusted accepted; unsigned, altered and untrusted rejected |
| Recovery rehearsal | A07.1–A07.2 | Official package authentication and private-root rollback |
| Download and removal | A07.3 | 2/2 signed local-HTTP cycles |
| Build and package hardening | A08.1–A08.4-A | 295/295 build tasks; PIE, RELRO, NX; signed payload validated |
| Compatibility gate | A08.4-B1 | Both launchers reject simulated mismatch with exit 78 |
| Package lifecycle | A08.4-B2 | Unsigned rejected; private install, upgrade, removal and reinstall passed |
| Native deployment | A08.5-B-R2 | Dependencies, signatures and hooks active; 9/9 payload files verified; 19 entries, 0 altered |
| Installed frontend | A08.6 | Both mode directives, full query and repository equivalence, invalid style rejection; official checksums matched |

All outcomes are operator-supplied transcripts, not independently reproduced tests. Earlier private-root transactions intentionally omitted dependencies or scriptlets in specific fixtures; the native installation did not.

## Pending coverage

- Controlled visual capture of both installed launcher animations.
- Narrow terminals, resize, locale/font width, no-color and redirected output.
- Complete ASCII fallback, simultaneous option and precedence regressions.
- Native upgrade/downgrade, interruption recovery and full restoration rehearsal.
- HTTPS repository transport, metadata and keyring lifecycle.
- Independent reproducible AArch64 build and provenance review.
- Separate x86_64 tests after planning and authorization.

## Evidence policy

Do not publish raw device logs, internal research paths, account identifiers, IP addresses, private keys, signing tokens or internal Central Command records. Use sanitized summaries only. See [checkpoints](../docs/CHECKPOINTS.md) and [deployment](../docs/ANDROID_RELEASE.md).
