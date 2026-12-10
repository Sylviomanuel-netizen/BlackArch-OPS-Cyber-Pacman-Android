# Android AArch64 | C4-I.4-A.1–A.5

**2026-12-10 | PASS (operator-reported) | Cryptographic operational closure complete**

Supplement to [Android technical closure](ANDROID_CLOSURE.md). Historical records remain unchanged.

| Checkpoint | Result |
|---|---|
| A.1 | Release preflight passed |
| A.2 | Isolated Ed25519 laboratory signing and legacy OpenPGP public keyring preparation passed; 16/16 evidence entries verified |
| A.3 | Actual Pacman/libalpm transaction in disposable root passed under Required TrustedOnly; unsigned archive rejected, trusted signed copy installed and removed |
| A.4 | Invalid detached signature (BADSIG) and valid signature with TRUST_UNDEFINED both rejected by libalpm; no payload or dependency database changes |
| A.5 | 13/13 protected originals, 3/3 active database files, 8/8 consolidated manifest entries verified; active MTREE 19 entries, zero altered |
| Payload / ownership | 9/9 hashes and simulated ownership; 19 MTREE entries, zero altered; zero residual candidate payload |
| Historical keyring warning | Not observed in A.3 with pubring.gpg and trustdb.gpg; verifier keybox absent |
| Preservation | Production keyring/configuration fingerprints unchanged; active 1.2-2 preserved; original 1.2-3 archive unchanged and unsigned |

Final candidate SHA-256: `71c7551e366e1f3fe070248dacfedac0121f5eefd9df83f58705ee22390754fa` (92,873 bytes).

Shared-kernel mount/network isolation, dropped capabilities, NoNewPrivs and simulated root ownership were used. Inactive kernel tunnel interfaces were checked for absence of external addresses and routes. This is not a VM or a live production installation. The temporary signing key is laboratory-only; its original private laboratory copy remains retained. No secure-erasure claim. Evidence is operator-reported, not independently reproduced by the repository maintainer's assistant. Independent reproduction and distribution compliance remain pending. The strict Required TrustedOnly policy was used in the lab; production LocalFileSigLevel remains PackageOptional PackageTrustedOnly. Production signing, live installation, public distribution and desktop development remain on HOLD.

## Español

**A.1–A.5 aprobadas según las transcripciones del operador.** Keyring experimental OpenPGP legacy funcional; 16/16 evidencias verificadas. Pacman/libalpm rechazó el paquete sin firma y aceptó una copia firmada con confianza experimental bajo Required TrustedOnly. Instalación y eliminación aisladas aprobadas: 9/9 hashes y propietarios simulados, 19 entradas MTREE sin alteraciones, cero archivos residuales. No se observó la advertencia histórica del keyring en esta ejecución. Configuración y keyring de producción preservados; versión activa 1.2-2 intacta y candidato 1.2-3 original sin firma.

Aislamiento con kernel compartido y Fakeroot TCP, no instalación real ni VM. Clave exclusivamente experimental, sin afirmación de borrado seguro. A.4: firma inválida y firma válida sin confianza suficiente rechazadas sin efectos sobre archivos ni registros de dependencias del laboratorio. A.5: 13/13 originales protegidos, 3/3 archivos de base de datos activa y 8/8 entradas del manifiesto consolidado verificados. La política estricta corresponde al laboratorio; LocalFileSigLevel de producción permanece PackageOptional PackageTrustedOnly. Reproducción independiente y cumplimiento de distribución pendientes. Firma de producción, instalación real, publicación y desarrollo desktop en HOLD.

## Closure evidence / Evidencia de cierre

Operator-reported closure: 2026-12-10 22:44:59 UTC; exit 0. SHA-256 of FINAL-CRYPTOGRAPHIC-SHA256.txt: `32643d5909056349802cd641df5d558ea4019e71146c061d0e82a32238aa4b6e`. The intentional GnuPG trust warning in A.4 is expected behavior, distinct from the historical missing-keyring warning. No production release approval is implied.
