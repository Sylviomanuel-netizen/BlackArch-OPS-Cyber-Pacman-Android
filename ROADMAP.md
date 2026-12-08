# Roadmap

## Android AArch64 | functional milestone complete (reported)

- [x] A06.1-R3 private TCP fakeroot runtime.
- [x] A06.1-R5 transactions and renderer tests.
- [x] A06.2-R1 signature-policy tests.
- [x] A07.1–A07.3 private recovery, rollback and signed loopback download/removal.
- [x] A08.1–A08.2 dependency review and ARM64 build.
- [x] A08.3–A08.3-R1 package 1.2-1 and release signing.
- [x] A08.4-A–A08.4-B2 package audit, fail-closed revision 1.2-2 and isolated lifecycle tests.
- [x] A08.5-A–A08.5-B-R2 preflight, hook review, verified backup and authorized native installation.
- [x] A08.6 installed launchers, both styles, query/repository equivalence and official integrity checks.

## Follow-up research

- [x] A09.2 controlled visual tests of both installed progress modes in isolated fixtures.
- [ ] Independently review underlying Android evidence.
- [ ] Resolve official ARM recipe provenance discrepancy.
- [x] A10.1 recover recipe, compare source inputs, clean rebuild and verify both final binaries plus all nine payloads (reported).
- [ ] Full archive byte-identical reproduction in an equivalent historical environment, if pursued; current metadata differences documented.
- [ ] Prepare and review complete corresponding source and build/install materials before distribution.
- [x] A09.3 terminal width, locale, color, precedence, noninteractive and dynamic resize cases (reported).
- [x] A09.4 isolated revision lifecycle, pre-commit interruption, stale-lock and consistency tests; selective backup restoration (reported).
- [ ] Mid-write/power-loss recovery, full OS recovery and broader lifecycle coverage, if separately authorized.
- [ ] Review HTTPS transport, repository metadata and key lifecycle if distribution is planned.
- [ ] Review optional stealth-pacman launcher for inclusion in a future signed package.

## Android AArch64 | private 1.2-3 candidate

- [x] C4-D.1 verified the staging payload and original ABI.
- [x] C4-D.2 generated the private unsigned archive and verified all nine payload files.
- [x] C4-D.3 completed static package, ELF, launcher and local library checks.
- [x] C4-D.4.1 establish privileged network/filesystem isolation with an unprivileged test process (reported).
- [x] C4-D.4.2 authenticate and extract the private candidate into Android staging (reported).
- [x] C4-D.4.3 verify launchers, mode directives and both ABI rejection paths with exit 78 (reported).
- [x] C4-D.4.4 diagnose the fixture key: present but expired in both native and fakeroot GnuPG checks; zero candidate transactions (reported).
- [x] Scoped fixture-signing authorization and successful R1 recovery (reported).
- [x] C4-D.4.4-R1 both signed-fixture rendering transactions passed (reported).
- [x] C4-D.4.5 preservation checks passed (reported).
- [x] C4-E technical source/license inventory (reported); final distribution review remains pending.
- [x] C4-F portable build materials prepared (reported).
- [x] C4-G integrated reconstruction, native package, functional and lifecycle validation; final closure PASS (reported).
- [ ] C4-H final GPL review, release audit and upgrade/rollback preparation. Production signing requires separate authorization.

## ThinkPad / x86_64

- [x] Verified that the locally staged QEMU 11.1.3 exposes the ARM `virt` machine.
- [ ] Plan further ThinkPad validation after the Android release and separate Central Command authorization.
- [ ] Obtain authorization for any privileged native deployment.

## Upstream and distribution

- [x] A10.2-B3 local patch-chain reproduction: five exact tree IDs, both combined transformations reversible (reported).
- [x] A10.2-B4 official HTTPS upstream commit/tree identity match (reported); no embedded signature.
- [ ] Review remaining compiler warnings and complete appropriate automated tests.
- [ ] A10.3 final release audit.
- [ ] Review license and source-distribution obligations before binary distribution.
- [ ] Obtain separate authorization for any public release or upstream submission.

Public release remains on HOLD. The latest completed checkpoint is [C4-G.4](docs/ANDROID_CLOSURE.md); desktop development remains on HOLD. See the [checkpoint record](docs/CHECKPOINTS.md) and the [reported `1.2-2` deployment](docs/ANDROID_RELEASE.md).
