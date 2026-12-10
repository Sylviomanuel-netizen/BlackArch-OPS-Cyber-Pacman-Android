# Android AArch64 | C4-I.4-A.1–A.3

**2026-12-10 | PASS (operator-reported) | A.4 and A.5 pending**

Supplement to [Android technical closure](ANDROID_CLOSURE.md). Historical records remain unchanged.

| Checkpoint | Result |
|---|---|
| A.1 | Release preflight passed |
| A.2 | Isolated Ed25519 laboratory signing and legacy OpenPGP public keyring preparation passed; 16/16 evidence entries verified |
| A.3 | Actual Pacman/libalpm transaction in disposable root passed under Required TrustedOnly; unsigned archive rejected, trusted signed copy installed and removed |
| Payload / ownership | 9/9 hashes and simulated ownership; 19 MTREE entries, zero altered; zero residual candidate payload |
| Historical keyring warning | Not observed in A.3 with pubring.gpg and trustdb.gpg; verifier keybox absent |
| Preservation | Production keyring/configuration fingerprints unchanged; active 1.2-2 preserved; original 1.2-3 archive unchanged and unsigned |

Final candidate SHA-256: `71c7551e366e1f3fe070248dacfedac0121f5eefd9df83f58705ee22390754fa` (92,873 bytes).

Shared-kernel mount/network isolation, dropped capabilities, NoNewPrivs and simulated root ownership were used. Inactive kernel tunnel interfaces were checked for absence of external addresses and routes. This is not a VM or a live production installation. The temporary signing key is laboratory-only; its original private laboratory copy remains retained. No secure-erasure claim. Evidence is operator-reported, not independently reproduced by the repository maintainer's assistant. Negative tests for invalid signatures and insufficient signer trust, final operational closure, independent reproduction and distribution compliance remain pending. Production signing, live installation, public distribution and desktop development remain on HOLD.

## Español

**A.1–A.3 aprobadas según las transcripciones del operador.** Keyring experimental OpenPGP legacy funcional; 16/16 evidencias verificadas. Pacman/libalpm rechazó el paquete sin firma y aceptó una copia firmada con confianza experimental bajo Required TrustedOnly. Instalación y eliminación aisladas aprobadas: 9/9 hashes y propietarios simulados, 19 entradas MTREE sin alteraciones, cero archivos residuales. No se observó la advertencia histórica del keyring en esta ejecución. Configuración y keyring de producción preservados; versión activa 1.2-2 intacta y candidato 1.2-3 original sin firma.

Aislamiento con kernel compartido y Fakeroot TCP, no instalación real ni VM. Clave exclusivamente experimental, sin afirmación de borrado seguro. A.4 (firma inválida y confianza insuficiente) y A.5 pendientes. Firma de producción, instalación real, publicación y desarrollo desktop en HOLD.
