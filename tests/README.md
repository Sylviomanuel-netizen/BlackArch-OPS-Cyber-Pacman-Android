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
| Installed-mode visual and terminal regressions | A09.2–A09.3 | Both modes, width, ASCII fallback, Unicode rendering, color, precedence, noninteractive output and dynamic resize. 20 transactions and 40/40 payload checks. |
| Lifecycle and recovery baselines | A09.4 | Pre-commit interruption, lock handling and restoration. Signed `1.2-1` and `1.2-2` lifecycle passed 4/4 transactions and 36/36 payload checks. |
| Local reconstruction | A10.1 | 57/57 clean build tasks, two final binaries and nine payload files byte-identical. Archive metadata differences remain documented. |
| Private candidate integrity and static audit | C4-D.2–D.3 | Package and original ABI hashes passed, all nine payload files verified, ELF and checked local library dependencies reviewed. |
| Candidate isolation and staging | C4-D.4.1–D.4.2 | Privileged filesystem/network isolation with an unprivileged process established; candidate staging authenticated. |
| Candidate launchers and ABI guard | C4-D.4.3 | Both mode directives and both intentional mismatch rejection paths passed with exit 78. |
| Fixture keyring diagnostic | C4-D.4.4 | Key present but expired; same default/explicit key lookup and EXPKEYSIG with and without fakeroot. Zero candidate transactions; original-system preservation passed. |
| Preservation after failed rendering attempt | C4-D.4.4 | Original binaries, libalpm, configuration and active `1.2-2` matched after the key lookup failure. This is not a successful rendering transaction. |

All outcomes are operator-supplied transcripts, not independently reproduced tests. Earlier private-root transactions intentionally omitted dependencies or scriptlets in specific fixtures; the native installation did not.

## Pending coverage

- Obtain scoped approval for fresh laboratory fixture signatures and validate their lifetime, signer and trust before retrying C4-D.4.4. The completed diagnostic identified the existing key as expired; repeating the same lookup tests is unnecessary. See [checkpoints](../docs/CHECKPOINTS.md#c4-d--private-android-aarch64-candidate).
- After resolving that cause, complete the two signed-fixture rendering transactions for the exact `1.2-3` candidate and the final preservation checks. The launchers, mode configurations and ABI rejection paths already passed. Existing visual and lifecycle campaigns remain historical baselines; do not repeat them solely for this harness failure.
- Extend the recovery tests to native upgrade and downgrade, mid-write interruption and full OS restoration if pursued.
- Verify HTTPS repository transport, metadata and keyring lifecycle if distribution is planned.
- Independently reproduce the AArch64 build and review source provenance.
- Defer further ThinkPad testing until after the Android release and separate Central Command authorization.

## Evidence policy

Do not publish raw device logs, internal research paths, account identifiers, IP addresses, private keys, signing tokens or internal Central Command records. Use sanitized summaries only. See [checkpoints](../docs/CHECKPOINTS.md) and [deployment](../docs/ANDROID_RELEASE.md).
