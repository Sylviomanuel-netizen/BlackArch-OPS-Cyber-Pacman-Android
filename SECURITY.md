# Security policy

## Scope

Cyber Pacman V1.2-2 is an independent downstream frontend with a reported signed native installation on one BlackArch Android AArch64 chroot (A08.6). This private repository contains documentation and a source patch, not an installer, public binary release or supported replacement for official Pacman.

The final 1.2-3 candidate passed the reported C4-G.4 Android laboratory campaign, including mandatory trusted signatures, unsigned rejection, isolated installation and removal. It remains unsigned and uninstalled on the host. See [closure](docs/ANDROID_CLOSURE.md). Laboratory trust is not production trust.

## Safe use

- Preserve system Pacman, pacman-conf, libalpm and pacman.conf. Keep custom directives in the separate Cyber Pacman configurations.
- Use official Pacman for system maintenance; a Pacman/libalpm update can invalidate the compatibility baseline. The installed 1.2-2 guard stops with exit 78 on a mismatch instead of silently falling back.
- Do not weaken signature policy or import laboratory keys into the operational keyring.
- The native installation used a dedicated public-key trust store and mandatory trusted local signatures; no independent before/after audit of the official keyring was performed.
- Fakeroot is not a sandbox or a source of real root privileges. Keep experimental transactions within disposable roots.
- Do not run full-system upgrades just to preview an animation. Review and authorize real transactions independently.
- Do not blindly restore a package database; reconcile filesystem and database state. The pre-install archive was verified against live files, but full restoration is untested.
- The optional local stealth-pacman launcher is outside signed package ownership.

See [Android deployment and rollback](docs/ANDROID_RELEASE.md) and [source provenance](docs/PROVENANCE.md).

## Reporting

Do not publish secrets, private signing keys, tokens, private configuration, raw system logs, personal data or internal operational records in issues or commits. Use an appropriate private communication channel with the maintainer for sensitive security reports.

## Wider release requirements

Wider distribution requires reviewed source and packaging inputs, reproducible build evidence, signed artifacts, dependency and compatibility validation, repository transport/trust review where applicable, upgrade and rollback coverage, independently reviewed recovery procedures and separate publication authorization. The reported local deployment does not satisfy all these gates.
