# Security policy

## Scope

This repository is a research snapshot, not an installer, production package or supported replacement for Pacman. The current patch changes frontend progress rendering and option parsing.

## Safe use

- Do not apply the experimental patch to a live package manager.
- Do not replace or overwrite the system Pacman, pacman-conf, libalpm or pacman.conf.
- Do not weaken package signature policy or import laboratory keys into an operational keyring.
- Do not treat fakeroot as a sandbox or as a source of real root privileges.
- Do not use synthetic test packages or laboratory binaries on a production system.
- Keep testing within disposable, isolated laboratory roots.

## Reporting

Do not publish secrets, signing keys, tokens, private configuration, raw system logs, personal data or internal operational records in issues or commits. Use an appropriate private communication channel with the maintainer for sensitive security reports.

## Release requirements

A production release requires verified source provenance, a reviewed package recipe, reproducible build evidence, signed artifacts, dependency validation, HTTPS repository transport, upgrade and rollback testing, and an independently reviewed recovery procedure.