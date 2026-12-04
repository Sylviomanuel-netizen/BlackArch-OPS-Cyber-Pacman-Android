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

- [ ] Capture controlled visual tests of both installed progress modes.
- [ ] Independently review underlying Android evidence.
- [ ] Resolve official ARM recipe provenance discrepancy.
- [ ] Review and preserve packaging recipe and complete source/build inputs; establish reproducible build evidence.
- [ ] Extend terminal rendering edge-case tests.
- [ ] Validate native upgrade/downgrade, interruption recovery and full backup restoration in disposable environments.
- [ ] Review HTTPS transport, repository metadata and key lifecycle if distribution is planned.
- [ ] Review optional stealth-pacman launcher for inclusion in a future signed package.

## ThinkPad / x86_64

- [ ] Reconcile current ThinkPad checkpoint and dependencies; plan a separate isolated build and validation.
- [ ] Obtain authorization for any privileged native deployment.

## Upstream and distribution

- [ ] Clean up the patch against a verified upstream revision and complete automated tests.
- [ ] Review license and source-distribution obligations before binary distribution.
- [ ] Obtain separate authorization for any public release or upstream submission.

No roadmap item authorizes system changes. Android A08.6 is a reported functional milestone, not a general compatibility or public release certification. See [deployment](docs/ANDROID_RELEASE.md).
