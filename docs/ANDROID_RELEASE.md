# Current status addendum | 2026-12-10

The earlier deployment narrative below is a historical account of the signed 1.2-2 deployment and earlier 1.2-3 checkpoints. Current cryptographic closure is recorded in [C4-I.4 validation](ANDROID_KEYRING_VALIDATION.md).

C4-I.4-A.1–A.5 passed according to the operator-supplied terminal evidence. The isolated lab accepted a trusted temporary signature, rejected unsigned input, rejected an invalid signature and a valid signature with insufficient signer trust, and completed disposable install/removal checks. Production keyring/configuration remained unchanged; active 1.2-2 remains preserved; the original 1.2-3 candidate remains unsigned and not installed.

C4-I.5 is open for private release-readiness documentation only. Source completeness, ARM recipe provenance, GPL/component review and independent reproduction remain outstanding. See [release-readiness checklist](ANDROID_RELEASE_READINESS.md).

Production signing, live installation, package upload, public distribution and ThinkPad x86_64 development remain HOLD. This addendum does not supersede historical transcripts or authorize deployment.

---

# Android AArch64 deployment | Cyber Pacman V1.2-2

**Status:** operational on the operator's BlackArch Android chroot, as reported in terminal transcripts dated 2026-12-04 UTC. Native deployment checkpoint: A08.6. This page covers the signed `1.2-2` deployment. This is an independent, limited-device deployment, not an official Arch/BlackArch release or a general-purpose installer.

The unsigned `1.2-3` candidate is tracked in the [C4-D checkpoint](CHECKPOINTS.md#c4-d--private-android-aarch64-candidate). Its isolated launcher and ABI-guard checks passed as reported. C4-D.4.4 is on HOLD because the isolated transaction could not locate its laboratory signing key. The active installation remains `1.2-2`; no `1.2-3` installation on the live system is claimed.

## Installed commands

| Command | Purpose |
|---|---|
| `pacman` | Original system package manager |
| `cyber-pacman` | CyberProgress frontend |
| `cyber-pacman-conf` | Patched configuration inspector |
| `CYBER_PACMAN_STYLE=stealth cyber-pacman` | StealthMatrix frontend |
| `stealth-pacman` | Optional local convenience launcher, reported working by the operator; not included in the signed package |

Read-only checks after installation:

~~~bash
pacman -Q blackarch-ops-cyber-pacman
cyber-pacman --version
cyber-pacman-conf CyberProgress
CYBER_PACMAN_STYLE=stealth cyber-pacman-conf StealthMatrix
CYBER_PACMAN_STYLE=stealth cyber-pacman -Q pacman
~~~

For an independently authorized full-system upgrade, the equivalent commands are `sudo cyber-pacman -Syu` (CyberProgress) and `sudo CYBER_PACMAN_STYLE=stealth /usr/bin/cyber-pacman -Syu` (StealthMatrix). If the optional launcher exists, `sudo /usr/local/bin/stealth-pacman -Syu` is equivalent to the latter. These are real package upgrades, not animation previews. Do not execute them merely to test appearance. Upgrade of Pacman/libalpm may invalidate the compatibility baseline. Use official Pacman explicitly for system maintenance and reassess compatibility afterward.

## Configuration and installed layout

Both modes include the existing /etc/pacman.conf, then enable Color and their custom directive in separate files. Do not add custom directives to the official configuration.

| Installed path | Role |
|---|---|
| /usr/bin/cyber-pacman | Compatibility-checking launcher |
| /usr/bin/cyber-pacman-conf | Configuration launcher |
| /usr/lib/blackarch-ops/cyber-pacman/pacman | Patched AArch64 frontend |
| /usr/lib/blackarch-ops/cyber-pacman/pacman-conf | Patched inspector |
| /usr/share/blackarch-ops/cyber-pacman/ABI-SHA256.txt | Recorded compatibility hashes |
| /usr/share/blackarch-ops/cyber-pacman/PROVENANCE.txt | Provenance record |
| /usr/share/blackarch-ops/cyber-pacman/cyber.conf | CyberProgress configuration |
| /usr/share/blackarch-ops/cyber-pacman/stealth.conf | StealthMatrix configuration |
| /usr/share/licenses/blackarch-ops-cyber-pacman/COPYING | License notice |

The optional /usr/local/bin/stealth-pacman launcher is outside package ownership. It selects the stealth environment value and executes /usr/bin/cyber-pacman. Its creation was reported successful by the operator, but no separate integrity transcript was supplied.

## Package and trust

- Package: blackarch-ops-cyber-pacman-1.2-2-aarch64.pkg.tar.gz; installed size approximately 0.38 MiB.
- Pacman frontend 7.1.0, libalpm 16.0.1; installed official pacman package 7.1.0.r9.g54d9411-4.
- Runtime dependencies: pacman, glibc, libarchive, bash, coreutils.
- Independent Ed25519 release signature; detached signature and checksum manifest verified on device.
- Public release-key fingerprint: `535B10972E173E580C01E14033774CA5474ACCAC`.
- Revision 1.2-2 preserves the previously compiled binaries and removes automatic fallback to official Pacman; compatibility mismatch stops with exit 78. Unsupported style exits 1.
- The compatibility check is not a security sandbox or a guarantee against concurrent upgrades.
- Native installation used official Pacman, a root-owned staging directory, a separate single-key trust store, strict local signature policy, and a repository-free temporary configuration. Dependency checks and original hooks were active. No -dd, --overwrite or signature bypass in the native transaction.

## Deployment checkpoints

| Phase | Reported outcome |
|---|---|
| A08.1–A08.2 | Dependencies reviewed; 295/295 build tasks; AArch64 PIE, full RELRO, NX; official libalpm linkage |
| A08.3 / A08.3-R1 | Private staging, package 1.2-1 and detached signature |
| A08.4-A | Signature, tamper rejection, payload inventory, ownership, permissions and repo/query equivalence |
| A08.4-B1 | Signed revision 1.2-2; fail-closed regression passed; original compiled binaries unchanged |
| A08.4-B2 | Unsigned input rejected; private install, upgrade, removal, reinstall and final removal passed |
| A08.5-A / A-R1–R3 | Nine paths checked; 43 hooks reviewed; 3 potential matches reviewed; recovery archive compared to live files (~38 MiB) |
| A08.5-B / B-R1 | Safe stops before transaction: repository key absent from private keyring, then equivalent DBPath spelling difference |
| A08.5-B-R2 | Native installation completed; 2 post-transaction hooks ran; 9/9 payload files matched; 19 package entries, 0 altered; inventory gained only Cyber Pacman |
| A08.6 | Installed launchers, both style directives, all five repo names, query equivalence, invalid style rejection and official hashes passed |

The two hooks that ran were systemd ConditionNeedsUpdate marking and BlackArch menu generation. Final checks reported no unexpected menu entries.

## Recovery

For authorized removal, first review the package transaction and removal hook, ensure no concurrent package manager activity, then use official Pacman:

~~~bash
sudo /usr/bin/pacman -R blackarch-ops-cyber-pacman
~~~

Confirm only the intended package. Verify the nine owned files are absent and original Pacman/libalpm/configuration are unchanged. The optional local launcher is not removed by Pacman; review it separately before any authorized removal. A versioned recovery archive of the local package DB and official files was compared with live files before installation; A09.4-E1 subsequently rehearsed selective restoration in a private copy: 3,077 regular files and 1,008 historical DB records, with a successful database consistency check. Full operating-system restoration has not been rehearsed. Never overwrite a live package DB with a backup without filesystem reconciliation and separate authorization.

## Limits and next steps

- Evidence is operator-supplied terminal output, not an independent forensic review. A08.6 checked configuration and queries; A09.2 subsequently exercised visual output using the installed frontends with isolated signed fixtures.
- Laboratory rendering and signed loopback HTTP tests passed earlier; A09.3 added terminal-width, locale, color, precedence, noninteractive and resize coverage. A09.4 exercised signed revision upgrade/downgrade and pre-commit cancellation/interruption in isolated roots, not live-system lifecycle or mid-write recovery. HTTPS transport remains open.
- Exact official ARM recipe provenance remains unresolved. A10.1 demonstrated local byte-identical reconstruction of both final binaries and all nine payloads; the full archive was not byte-identical. A10.2-B3 verified the local patch chain; A10.2-B4 matched the official HTTPS-fetched upstream commit and tree. No embedded commit signature found.
- The repository contains source patch and documentation, not the signed package, full source checkout, reviewed packaging recipe or release key files. The fingerprint is informational, not a trust distribution mechanism.
- No independent before/after official keyring comparison was performed. The deployment used an isolated keyring by design. Pre-existing sandbox-disable options were preserved, not introduced.
- ThinkPad x86_64 remains pending separate planning and authorization. No upstream submission or public binary release is claimed.

See [recovery](RECOVERY.md), [reproducibility](REPRODUCIBILITY.md), [checkpoints](CHECKPOINTS.md), [provenance](PROVENANCE.md), [security](../SECURITY.md) and [packaging](../packaging/README.md).


---

## C4-I.5-F — Source distribution preparation

The historical findings above remain preserved.

The Android V1.2-3 source distribution candidate is now assembled
under [android/1.2-3](../android/1.2-3/).

See the [bilingual distribution status](ANDROID_SOURCE_DISTRIBUTION.md)
for scope, licensing, validation evidence and outstanding limitations.

Exact historical ARM recipe provenance remains unresolved.
Independent recipient reconstruction has not been established.
Production signing, live deployment, binary uploads and public
distribution remain on HOLD until separately authorized.
