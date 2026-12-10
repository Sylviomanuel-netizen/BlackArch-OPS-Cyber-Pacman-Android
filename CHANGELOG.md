## C4-I.4-A.5 / C4-I.5 | Android cryptographic closure and private readiness | 2026-12-10

- Record operator-reported C4-I.4-A.5 cryptographic operational closure, including positive and negative isolated libalpm signature tests.
- Preserve active Android 1.2-2 and the original unsigned 1.2-3 candidate; production keyring/configuration unchanged in supplied evidence.
- Update [Android keyring validation](docs/ANDROID_KEYRING_VALIDATION.md), [Android release status](docs/ANDROID_RELEASE.md), and [packaging status](packaging/README.md).
- Open [C4-I.5 private release-readiness preparation](docs/ANDROID_RELEASE_READINESS.md): source completeness, ARM recipe provenance, license review, reproducibility, package integrity and trust-plan gates documented.
- No production signing, live installation, binary upload, public release, repository visibility change, or x86_64 development.

Earlier entries below are historical snapshots, not current status.

# Changelog

## C4-G.4 | Android laboratory closure | 2026-12-08

- Supersede the expired fixture-key hold with successful C4-D.4.4-R1 and D.4.5 laboratory validation.
- Record integrated source reconstruction, native archive generation, both rendering modes, launcher and ABI rejection tests, mandatory signature enforcement, isolated installation and removal.
- Six evidence manifests, 13 protected originals, nine installed payloads and ownership checks passed; 19 inventory entries, zero altered.
- Original final candidate unsigned; active 1.2-2 preserved. No host installation, desktop development or public release.
- See [bilingual closure record](docs/ANDROID_CLOSURE.md) for hashes, limitations and remaining release gates.

Earlier entries below are historical snapshots, not current status.

## C4-D.4.4 diagnostic | expired fixture key | 2026-12-07

- Record GnuPG 2.4.9 finding the laboratory key in both keyring selection modes, with and without fakeroot. The key expired on 2026-12-04 at 23:12:24 UTC; verification reported KEYEXPIRED and EXPKEYSIG despite VALIDSIG and exit 0.
- Correct the interpretation of earlier gpgv prechecks: they authenticated the known fixture bytes/signatures but did not check key expiry or revocation.
- Record zero candidate transactions during the diagnostic and successful post-diagnostic original-system/version checks. C4-D.4.4 remains HOLD; no functional acceptance is claimed.
- Prepare, but do not execute, a revision requiring explicit laboratory-signing authorization. It would sign only unchanged alpha/bravo fixture copies with a temporary 30-day key, reject expired/revoked/untrusted signatures, and retry only the two incomplete rendering transactions. The candidate remains unsigned; no clock or signature-policy weakening is proposed.

## V1.2-3 private Android validation | C4-D.4.2–C4-D.4.4 | 2026-12-07

Historical first-attempt snapshot; the subsequent keyring diagnosis is recorded above.

- Record operator-reported privileged network/filesystem isolation, authenticated staging, launcher and mode checks, and both ABI rejection paths with exit 78.
- Record the first isolated rendering attempt as HOLD. Both fixtures passed external `gpgv` authentication, but Pacman could not locate the laboratory key inside the isolated transaction. CyberProgress stopped during package loading; no fixture installation completed and StealthMatrix was not reached. The cause remains unconfirmed.
- Record successful post-failure checks of the original Pacman, pacman-conf, libalpm, pacman.conf and the active `1.2-2` version. Final C4-D.4.5 closure after successful rendering transactions remains pending.
- Continue with focused local keyring diagnostics before retrying C4-D.4.4. Existing historical test campaigns remain recorded and are not scheduled for repetition.
- Documentation only. The candidate remains unsigned and uninstalled on the active system; private laboratory execution has occurred. No public release, source-patch change or BlackArch Termux change.

## V1.2-3 private Android candidate | C4-D.1–C4-D.4.1

Historical checkpoint snapshot, superseded by the validation update above.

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