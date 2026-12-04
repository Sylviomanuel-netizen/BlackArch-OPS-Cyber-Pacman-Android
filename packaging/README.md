# Packaging status

## Current state

- No production PKGBUILD is included.
- No production package or installer is published.
- Laboratory binaries and synthetic packages are not release artifacts.
- The exact official ARM recipe provenance discrepancy remains unresolved.
- A08.1 is the planned Android release-preparation checkpoint; it is not marked complete.

## Release gates

1. Reconcile the exact upstream source revision and patch context.
2. Resolve and document ARM package recipe provenance.
3. Review dependencies, build flags, install paths and package file ownership.
4. Build in a clean, reproducible AArch64 environment.
5. Validate signature creation, trust distribution and verification.
6. Test upgrades, downgrades, interruption recovery and official rollback in disposable roots.
7. Validate HTTPS repository transport and repository metadata.
8. Independently review the underlying device evidence.
9. Publish only after the release scope and authorization are explicitly reviewed.

Do not use the current laboratory binaries or test packages on a live system. Do not replace the installed Pacman.