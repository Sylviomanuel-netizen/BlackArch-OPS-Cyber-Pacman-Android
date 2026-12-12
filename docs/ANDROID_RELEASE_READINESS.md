# C4-I.5 | Android AArch64 private release-readiness preparation

**Opened:** 2026-12-10  
**State:** IN PROGRESS — PRIVATE DOCUMENTATION AND EVIDENCE REVIEW ONLY  
**Baseline:** Active Android installation 1.2-2; final 1.2-3 candidate preserved unsigned  
**Repository:** Private; branch `main`

This checkpoint organizes the remaining release gates. It does not approve production signing, live installation, publication, or distribution.

## 1. Accepted evidence carried forward

The operator supplied the C4-I.4-A.5 closure transcript reporting exit code 0. Its reported results include:

- A.1–A.2: read-only preflight and isolated laboratory keyring preparation passed.
- A.3: isolated Pacman/libalpm lifecycle accepted a trusted temporary laboratory signature, rejected unsigned input, installed and removed the disposable package, verified 9/9 payload hashes and simulated ownership, and reported 19 package inventory entries with zero altered.
- A.4: invalid signature and insufficient signer trust were rejected without laboratory transaction side effects.
- A.5: 13/13 protected originals, 3/3 active package database files, and 8/8 consolidated evidence manifest entries verified.
- Production keyring and configuration remained unchanged in the supplied transcript; active 1.2-2 remained preserved; original 1.2-3 candidate remained unsigned.

Evidence is operator-reported and has not been independently reproduced here. The isolation used a shared kernel and simulated ownership; it is not a VM or a live production upgrade.

Final candidate:
- File: `blackarch-ops-cyber-pacman-1.2-3-aarch64.pkg.tar.zst`
- Size: 92,873 bytes
- SHA-256: `71c7551e366e1f3fe070248dacfedac0121f5eefd9df83f58705ee22390754fa`
- State: unsigned; do not sign, install, upload, or distribute under this checkpoint.

Closure manifest SHA-256:
`32643d5909056349802cd641df5d558ea4019e71146c061d0e82a32238aa4b6e`

## 2. Repository inventory observations

The private repository currently contains the GPL license text, NOTICE, the four-file downstream patch, documentation, tests documentation, and a packaging README. The repository snapshot does **not** contain a complete upstream source checkout, the complete downstream source tree, a validated PKGBUILD, production package artifacts, or production signing keys.

The existing provenance record documents:
- An unresolved mismatch between the PKGBUILD digest recorded in recovery BUILDINFO and the retrieved public ARM recipe.
- A reported official upstream commit/tree identity match, but no embedded commit signature.
- Matching GPL COPYING file digests across four historical copies, which is not a completed distribution-compliance audit.

These are release blockers, not evidence of malicious activity.

## 3. Preliminary license and source-distribution review

| Item | Observed state | Disposition |
|---|---|---|
| Repository `LICENSE` | GNU GPL version 2, June 1991 text | Present; verify exact license grant for each distributed component |
| README license badge / package metadata | GPL-2.0-or-later | Must reconcile with file-level notices and upstream terms |
| `NOTICE.md` | Attributes Pacman and describes downstream patch terms | Present; verify attribution and notices against complete source |
| Upstream Pacman COPYING | Historical digest match reported in provenance record | Reported only; revalidate against exact source snapshot |
| Four-file Cyber Pacman patch | Preserved; recorded digest in `SHA256SUMS` | Identity check does not establish complete compliance |
| Complete corresponding source | Not present in repository snapshot | BLOCKER before binary distribution |
| ARM PKGBUILD / install-build scripts | Validated recipe not present; recorded digest discrepancy unresolved | BLOCKER |
| Third-party dependency/license inventory | Not demonstrated complete | BLOCKER |
| Copyright and modification notices | Historical provenance says original notices were present in modified frontend files | Recheck every source file and patch context against exact source |

GPLv2 Section 3 requires the applicable corresponding-source route when distributing object code. For this project, the release source package must be assembled from the exact corresponding upstream source, downstream distribution changes, Cyber Pacman changes, and scripts used to control compilation and installation, subject to the actual license terms of every component. A patch-only repository snapshot is not, by itself, a complete corresponding-source package.

This is a technical compliance checklist, not a legal opinion. Obtain qualified legal review if the intended distribution model or rights-holder authority is uncertain.

## 4. Private release-kit manifest — preparation only

Prepare and independently verify the following before any release approval:

1. **Source bundle:** exact upstream source archive/commit, verified ARM distribution patch series, Cyber Pacman patch, complete modified source tree, and all build/install scripts.
2. **Recipe provenance:** exact PKGBUILD and associated packaging files; resolve the recorded hash discrepancy against the official package build inputs.
3. **Build record:** toolchain versions, dependency inventory, build environment description, commands, complete logs, reproducibility comparison, and known nondeterministic metadata.
4. **Candidate record:** exact package filename, architecture, version, size, SHA-256, package metadata, and payload manifest. Preserve the original unsigned archive unchanged.
5. **Test evidence:** sanitized A.1–A.5 results, prior rendering/ABI/recovery evidence, test limitations, and independent reviewer results. Do not place raw device paths, secrets, private keys, or unsanitized logs in the repository.
6. **License bundle:** exact license texts, NOTICE/attribution, file-level copyright and modification notices, third-party license inventory, and corresponding-source mapping.
7. **Trust plan:** production key-generation and custody design, authorized signer identities, fingerprint publication, revocation/replacement procedure, and verification instructions. Do not reuse the temporary laboratory key or its trust database.
8. **Operator documentation:** supported Android environment, dependencies, installation and removal instructions, recovery procedure, compatibility constraints, warnings, and explicit non-affiliation statement.
9. **Independent review:** independent source/recipe provenance review, clean build reproduction, package inspection, cryptographic-policy review, and recovery evidence assessment.

No binary or key material is to be added to this private repository as part of this preparation checkpoint.

## 5. Acceptance gates

| Gate | Acceptance requirement | Current state |
|---|---|---|
| R1 — Source completeness | Complete corresponding source and build/install scripts assembled and hashed | BLOCKED |
| R2 — Recipe provenance | Exact ARM recipe discrepancy resolved with authenticated evidence | BLOCKED |
| R3 — License compliance | Component-level license/notice review and source-offer obligations completed | BLOCKED |
| R4 — Reproducibility | Independent clean build and documented comparison | PENDING |
| R5 — Package integrity | Candidate identity, metadata, payload and archive checks independently repeated | REPORTED; independent review pending |
| R6 — Trust architecture | Production signing design reviewed and separately authorized | NOT STARTED |
| R7 — Installation/recovery | Separate authorization and safe test plan for any live upgrade | HOLD |
| R8 — Release approval | Owner and Central Command release authorization explicitly recorded | HOLD |

## 6. Explicit operational holds

- Production signing: HOLD.
- Live package installation or upgrade: HOLD.
- Uploading package binaries or detached signatures: HOLD.
- Public distribution, repository visibility change, or GitHub Release: HOLD.
- ThinkPad x86_64 development: HOLD.
- Production keyring, pacman configuration, active 1.2-2 installation, source baselines, and recovery archives: PRESERVE.
- No system commands, package transactions, network changes, service changes, keyring modifications, or backup overwrites are authorized by this documentation checkpoint.

## 7. Next action

Continue with private source/recipe provenance and component-level license review using preserved repository and research evidence. Do not claim the release kit is complete until R1–R5 have evidence-backed closure. Any action outside private documentation and review requires a separate, explicit scope and authorization.

## Español

**C4-I.5 queda abierto únicamente para preparación privada de documentación y revisión de evidencias.** La versión activa 1.2-2 permanece preservada. El candidato 1.2-3 sigue sin firma.

La revisión preliminar confirma que el repositorio contiene LICENSE GPL versión 2, NOTICE, el parche downstream y documentación; no contiene el código fuente upstream completo, el árbol fuente downstream completo, un PKGBUILD validado ni claves de producción. La discrepancia histórica del hash del PKGBUILD ARM sigue sin resolverse. La coincidencia histórica de los archivos COPYING no equivale a una auditoría GPL completa.

Antes de cualquier distribución de binarios se requiere el código fuente correspondiente completo, scripts de compilación e instalación, procedencia de receta resuelta, inventario de licencias de terceros, avisos de copyright, reproducción independiente y revisión de cumplimiento. Esta lista es una evaluación técnica preliminar, no asesoría legal.

Firma de producción, instalación real, carga de binarios, publicación pública y desarrollo x86_64 permanecen en HOLD. No se autoriza modificar el sistema, keyrings, configuración, instalación activa ni respaldos.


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
