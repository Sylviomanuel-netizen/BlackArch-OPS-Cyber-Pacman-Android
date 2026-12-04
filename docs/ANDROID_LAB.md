# Android AArch64 laboratory

## Authorized scope

The active research target is the BlackArch Android AArch64 environment. Work on the ThinkPad / x86_64 target is deferred until the Android edition reaches its functional milestone.

This document records reported test design and results. It is not an installation guide and does not authorize changes to an active package manager.

## Isolation model

| **COMPONENT** | **LABORATORY ROLE** |
|:---|:---|
| Private build tree | Holds the candidate Pacman frontend and its build outputs |
| Private fakeroot TCP build | Simulates ownership semantics for non-root tests |
| Private root directory | Receives test package payloads without modifying the live filesystem |
| Private DBPath and CacheDir | Keeps package state and cached archives inside the test workspace |
| Private GPGDir | Holds isolated test trust material |
| Loopback HTTP fixture | Serves signed test packages only to the local test process |
| Evidence directory | Retains test output and checksums for later review |

The reported runtime test executed as a normal user. Fakeroot displayed simulated UID 0 while /proc reported the real kernel UID as 1001. The private fakeroot daemon bound to 127.0.0.1; no non-loopback binding was observed in the supplied strace output.

## Reported transaction coverage

- Default transaction and custom progress modes were exercised against two synthetic lab packages.
- The transaction tests used private RootDir, DBPath, CacheDir, HookDir and GPGDir settings.
- Signature tests used isolated keyrings to distinguish trusted, unsigned, altered and untrusted package inputs.
- Recovery tests operated inside private roots and did not replace the system Pacman.
- Download/removal tests used a temporary local HTTP server bound to loopback. The server was reported stopped after testing.

## Safety boundaries

- Do not run experimental package transactions against the active Android chroot or system root.
- Do not treat fakeroot as a sandbox or as a replacement for filesystem isolation.
- Do not reuse laboratory signing keys as production trust anchors.
- Do not infer HTTPS transport security from the local HTTP fixture.
- Do not install a candidate package until source provenance, dependencies, update behavior, recovery and release gates have been reviewed.

## Evidence status

The reported outcomes are operator-supplied terminal transcripts. The raw device evidence has not been independently reviewed in this repository publication. See [CHECKPOINTS.md](CHECKPOINTS.md) and [PROVENANCE.md](PROVENANCE.md).