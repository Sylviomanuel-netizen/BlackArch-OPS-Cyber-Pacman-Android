# Roadmap

## Active scope: Android AArch64

- [x] A06.1-R3 private TCP fakeroot runtime checkpoint (reported).
- [x] A06.1-R5 transaction and renderer checkpoint (reported).
- [x] A06.2-R1 signature-policy checkpoint (reported).
- [x] A07.1 private recovery rehearsal (reported).
- [x] A07.2 package-level rollback rehearsal (reported).
- [x] A07.3 local download and removal checkpoint (accepted as reported).
- [ ] Independently review the underlying Android device evidence.
- [ ] Proposed: A08.1 Android release preparation and dependency inventory (not started).
- [ ] Resolve the Arch Linux ARM package recipe provenance discrepancy.
- [ ] Complete renderer edge-case coverage and regression tests.
- [ ] Validate reproducible AArch64 packaging, signatures, repository metadata and HTTPS transport.
- [ ] Validate upgrade, interruption recovery and official rollback behavior in disposable roots.
- [ ] Review release readiness before any permanent activation.

## Deferred scope: ThinkPad / x86_64

- [ ] Resume x86_64 development only after the Android edition reaches its functional milestone and a separate checkpoint is reconciled.

## Upstream contribution

- [ ] Clean up the patch against a verified upstream revision.
- [ ] Complete code review and automated tests.
- [ ] Submit an upstream proposal only after separate review and explicit publication authorization.

No roadmap item implies a production deployment or authorizes changes to the live system.