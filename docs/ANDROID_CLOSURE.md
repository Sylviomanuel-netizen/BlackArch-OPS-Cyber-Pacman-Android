# C4-G.4 / Android AArch64 technical closure

**2026-12-08 15:46:47 UTC | PASS (operator-reported)**

The defined Android laboratory campaign is complete. This is not production release approval. Active installation remains 1.2-2; the final 1.2-3 candidate remains unsigned and not installed on the host.

| Artifact | SHA-256 |
|---|---|
| Final native archive (92,873 bytes) | `71c7551e366e1f3fe070248dacfedac0121f5eefd9df83f58705ee22390754fa` |
| Integrated source archive | `a5fe4c8c83ad4cd31a0beaaf7f66ad4e7df2938134a31005a3657af6dc1e8404` |
| Final closure manifest | `940be91e68f38dc60756a21485a66b88cd818e7cd80d855ae3e42639d2009705` |

The earlier 123,078-byte C4-D archive is a distinct historical artifact, not the final native archive.

| Checkpoint | Reported result |
|---|---|
| C4-D.4.4-R1 / D.4.5 | Fresh trusted signatures on synthetic fixture copies; both rendering transactions and preservation passed; earlier expired-key hold superseded |
| C4-E / F | Technical source/license inventory and portable build materials prepared; final distribution compliance pending |
| C4-G.2-B | 57/57 build tasks; both final binaries matched prior annotated binaries byte for byte in the same dependency environment |
| C4-G.3-A.2-R4 | Native archive generated; nine payload files; original ABI preserved |
| C4-G.3-B.2 | CyberProgress and StealthMatrix: 2/2 transactions, 4/4 fixture payloads |
| C4-G.3-B.3-A | Both launchers in both modes; invalid mode rejection 2/2 (exit 1); ABI rejection 2/2 (exit 78) |
| C4-G.3-B.3-B.2 | Original Pacman rejected unsigned archive and accepted temporary trusted signed copy; 9/9 payload hashes and ownership; 19 inventory entries, zero altered; removal passed, zero residual candidate payload files |
| C4-G.4 | Six historical manifests and 13 protected originals verified; closure evidence consolidated |

## Boundaries and outstanding work

Shared-kernel mount/network isolation, not a VM; simulated root ownership and copied dependency database records; no full independent OS installation or live 1.2-2 to 1.2-3 upgrade tested. Scriptlets suppressed and hooks isolated. A public-keyring warning occurred despite successful trusted signature validation; no host keyring changes. Temporary private key directory removed, not proof of secure memory erasure. Native BUILDINFO is not makepkg-generated. Independent reproduction and device evidence review, exact official ARM recipe provenance, final GPL distribution review and release audit remain pending. No production signing, public distribution, host installation or desktop development authorized by this closure.

Only sanitized operator-reported summaries are stored here, not raw logs, private paths, keys or binaries.

## Español

**C4-G.4: validación técnica del laboratorio Android completada según las transcripciones del operador.** La versión activa sigue siendo 1.2-2. El candidato final 1.2-3 (92,873 bytes) permanece sin firma y sin instalar en el sistema activo. Los hashes de la tabla identifican los artefactos reportados.

Reconstrucción de ambos binarios idéntica en el entorno examinado; CyberProgress y StealthMatrix aprobados (2/2 transacciones, 4/4 archivos de muestras); rechazo de modo inválido y ABI alterada 2/2 cada uno. Pacman original rechazó el paquete sin firma y aceptó una copia firmada temporalmente en laboratorio. Instalación y eliminación aisladas aprobadas; 9/9 archivos y propietarios, 19 entradas MTREE sin alteraciones, cero archivos residuales del candidato, 13/13 originales protegidos y 6/6 manifiestos verificados.

**Límites:** aislamiento con kernel compartido, propiedad simulada, registros de dependencias copiados, sin prueba de actualización real ni sistema operativo independiente. Scriptlets y hooks fuera del alcance. Advertencia de keyring documentada; eliminación de clave temporal no equivale a borrado seguro de memoria. BUILDINFO nativo no generado por makepkg. Revisión GPL, procedencia de receta ARM, reproducción independiente y auditoría final pendientes. Publicación, firma de producción y desarrollo desktop en HOLD.


## C4-I.4-A.5 cryptographic closure addendum | 2026-12-10

The subsequent operator-reported C4-I.4-A.5 closure is documented in [ANDROID_KEYRING_VALIDATION.md](ANDROID_KEYRING_VALIDATION.md). It records trusted-signature acceptance, unsigned/invalid/untrusted-signature rejection, isolated package lifecycle checks, and preservation of production keyring/configuration and active 1.2-2. The original 1.2-3 candidate remains unsigned.

This later closure does not remove the limitations above: shared-kernel isolation, simulated ownership, no live production upgrade, no independent reproduction, unresolved exact ARM recipe provenance, and incomplete GPL distribution review. C4-I.5 readiness preparation is tracked separately in [ANDROID_RELEASE_READINESS.md](ANDROID_RELEASE_READINESS.md). Production signing, live installation, public distribution and desktop development remain on HOLD.
