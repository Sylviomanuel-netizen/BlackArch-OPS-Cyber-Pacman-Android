# BLACKARCH OPS | Cyber Pacman V1.2-3

## Target

- Architecture: AArch64
- Platform: Arch-compatible Android Linux environment
- Package: blackarch-ops-cyber-pacman
- License: GPL-2.0-or-later for own contributions

## Build components

- source/: annotated Pacman source tree
- build-tools/build.py: Meson and Ninja build engine
- build-tools/prepare-raw.py: raw binary adapter
- build-tools/finalize.py: ELF finalization
- build-tools/stage-package.py: package payload staging
- build-tools/BUILD-OPTIONS.json: recorded build options
- build-tools/BUILD-DEPENDENCIES.txt: recorded dependencies
- build-tools/ABI-SHA256.txt: required local ABI baseline

## Build workflow

1. Verify source inventory and checksums.
2. Verify architecture, dependencies and ABI baseline.
3. Compile pacman and pacman-conf.
4. Verify raw binaries against the build report.
5. Finalize binaries and verify ELF properties.
6. Stage the nine-file package payload.
7. Generate and inspect the package using makepkg.
8. Perform isolated functional validation.

## Current status

The build engine, raw adapter, finalizer and staging
engine have undergone component-level validation.

The independent end-to-end source build remains pending.

The current PKGBUILD and build engine are intentionally
locked against compilation until isolated execution
controls are integrated.

No installation, signing or publication is authorized
by this document.

This source candidate does not replace system Pacman.
