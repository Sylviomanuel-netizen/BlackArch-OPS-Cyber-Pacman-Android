# Android AArch64 laboratory

## Authorized scope

The active research target is the BlackArch Android AArch64 environment. The Android functional milestone A08.6 is now complete as reported. ThinkPad / x86_64 remains pending separate planning and authorization. See [native deployment](ANDROID_RELEASE.md).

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

## C4-D.4 / Isolation and private 1.2-3 validation (historical)

The initial failure and proposed recovery below are historical. C4-D.4.4-R1 subsequently passed under scoped authorization, followed by C4-D.4.5 and C4-G.4. See [final closure](ANDROID_CLOSURE.md).

The package and original ABI checks passed. Rootless namespace attempts failed because the available Android kernel lacks user namespace support. The operator subsequently established a privileged network/mount sandbox and dropped privileges for the test process. The reported checks confirmed read-only system inputs, writable memory-backed temporary storage, and only loopback interfaces/routes active inside the private network namespace. Loopback remains available for the private fakeroot TCP runtime.

C4-D.4.2 authenticated the candidate staging. C4-D.4.3 passed launcher/configuration checks and both deliberate ABI mismatch cases with exit 78. In C4-D.4.4, external `gpgv` authentication passed for both fixtures, but the isolated Pacman process could not locate the laboratory signing key. CyberProgress stopped during package loading, before fixture installation; StealthMatrix was not reached. The subsequent diagnostic found the key present in default and explicit keyrings, both with and without fakeroot, but expired. It reported KEYEXPIRED and EXPKEYSIG; zero candidate transactions ran. The recorded expiry is 2026-12-04 at 23:12:24 UTC. GnuPG documents that gpgv does not check key expiration or revocation, so the outer precheck had not established current key validity.

A prepared revision would create a temporary 30-day signing key inside the isolated lab and sign only byte-identical copies of the two synthetic fixtures. It adds explicit key lifetime, signer, signature-status and trust checks before transactions, preserves only public evidence, and removes the temporary private key before candidate execution. At the historical checkpoint this revision was unexecuted; scoped authorization and successful execution followed. The candidate package, original fixtures, system clock and signature policy remain unchanged.

After the failed attempt, the reported original binary, library and configuration checks matched, and the active package remained `1.2-2`. This preservation result alone did not close functional C4-D.4.4 or final C4-D.4.5; the subsequent R1 run did.

Use a dedicated lab with its own writable root and database, separate from the active Android installation and BlackArch Termux. See [the current checkpoint](CHECKPOINTS.md#c4-d--private-android-aarch64-candidate).

## Safety boundaries

- Do not run experimental laboratory package transactions against the active Android chroot or system root. The separately authorized native deployment is documented in ANDROID_RELEASE.md.
- Do not treat fakeroot as a sandbox or as a replacement for filesystem isolation.
- Do not reuse laboratory signing keys as production trust anchors.
- Do not infer HTTPS transport security from the local HTTP fixture.
- Review source provenance, dependencies, update behavior, recovery and release gates before considering deployment to an active system.

## Evidence status

The reported outcomes are operator-supplied terminal transcripts. The raw device evidence has not been independently reviewed in this repository publication. See [CHECKPOINTS.md](CHECKPOINTS.md) and [PROVENANCE.md](PROVENANCE.md).