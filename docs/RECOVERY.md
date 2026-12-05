# BLACKARCH OPS | Recovery and resilience

**Scope:** A09.4, Cyber Pacman V1.2-2 on Android AArch64. Results are operator-reported, not independently reviewed device evidence. All recovery exercises below targeted private laboratory roots or copies, not the live package database.

## 01 / Test matrix

| Phase | Reported result | Boundary |
|---|---|---|
| A09.4-A | Six backup manifest entries verified; 39,198,720-byte TAR, 4,087 archive entries and 1,008 historical package records | No extraction in this phase |
| A09.4-B1 | Both modes declined confirmation; exit 1; no fixture installed; lock released; retry succeeded | Cancellation before commit |
| A09.4-B2 | Both modes interrupted with Ctrl+C at confirmation; exit 130; no payloads; private lock released; retry succeeded | Not interruption during writes or power loss |
| A09.4-C1 | Synthetic stale lock blocked both modes; lock preserved, moved only inside lab; retry succeeded | No live lock deletion |
| A09.4-C2 | Both modes detected missing fixture payload and local DB record; restoration on lab copies succeeded; DB check exit 0 | Manual isolated restoration, not automatic repair |
| A09.4-D1–D3 | Both signed revisions verified; private install 1.2-1, upgrade 1.2-2, downgrade 1.2-1, final upgrade 1.2-2; 36/36 regular-file comparisons | Official Pacman, isolated root, -Udd and --noscriptlet; dependency resolution/scriptlets not tested in this exercise |
| A09.4-E1 | Selective backup restoration: 3,077 regular files, 1,008/1,008 historical records, DB check exit 0 | Contents and records only; not full OS restoration or ownership/metadata recovery |

## 02 / Keyring observation

The lifecycle laboratory had pubring.kbx and trustdb.gpg, not legacy pubring.gpg. Local libalpm source explicitly checks the latter and emits the initialization warning. Both revision signatures were verified in the reported laboratory; no real keyring initialization was required. The system public keyring and trustdb were present. Full trust audit of the real keyring was not performed.

## 03 / Original system preservation

Reported checks confirmed official pacman, pacman-conf and libalpm hashes unchanged and 19 installed Cyber Pacman entries with zero altered files. The historical config was recovered in the private copy; the current configuration was not overwritten. Its ILoveCandy setting differed from the historical configuration; origin remains unconfirmed.

Never overwrite the live package database with a historical backup without reconciling installed filesystem contents and obtaining separate authorization. Do not remove a real database lock until its ownership and any active transaction are investigated.

## 04 / Evidence

Selective restoration manifest SHA-256: `0bd42c298912f3848d9cb92de385b8c42ebca63563810dd56b5b0457ea44b106`.

Revision lifecycle and recovery transcripts are retained on the device as reported; raw logs, archives and key material are not distributed here. No claim of recovery from power loss, arbitrary corruption, full system loss or live rollback is made.

[Android deployment](ANDROID_RELEASE.md) · [Checkpoints](CHECKPOINTS.md) · [Reproducibility](REPRODUCIBILITY.md) · [Español](../README.es.md)
