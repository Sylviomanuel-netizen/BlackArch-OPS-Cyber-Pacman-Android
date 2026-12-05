# BLACKARCH OPS | Reproducibility

**Scope:** Cyber Pacman V1.2-2, Android AArch64, research checkpoint A10.1-D3. All results below are reported in operator-supplied terminal transcripts; the device and original evidence files have not been independently inspected by a third party.

## 01 / Source and build

| Control | Reported result |
|---|---|
| Candidate and release source manifests | 831 entries each, zero differences |
| Manifest SHA-256 | `4b0d454e528d776bd6b86e6d15be920d235d930548654d864310e60695cdca31` |
| Clean build | 57/57 tasks for both frontends |
| Build configuration | 28 selected Meson options matched; compiler identity matched |
| Toolchain | GCC 16.1.1 (20260430), GNU ld 2.46.0, Meson 1.12.1, Ninja 1.13.2 |
| Raw frontend comparison | 2/2 byte-identical |
| Final staged frontend comparison | 2/2 byte-identical |

The clean build used a fresh copy of the verified source, no reused objects, native AArch64, one Ninja job, release mode, O2, PIE, no LTO, no debug, no automatic Meson downloads. C arguments: `-march=armv8-a -mno-omit-leaf-frame-pointer -fstack-protector-strong -D_FORTIFY_SOURCE=3 -Wformat -Werror=format-security`. Link arguments additionally included `-Wl,-z,relro,-z,now`. GPGME, curl and OpenSSL were enabled; docs and Doxygen disabled. These flags document the build configuration, not a comprehensive security certification.

## 02 / Binary lineage

| Binary | Raw rebuild SHA-256 | Final staged SHA-256 |
|---|---|---|
| pacman | `c9993b637a65633ee70a747b829f5a9cd822d0e35d60a9f5dd83d829d3f6630a` | `0e5c5a6011add2ad0cc6dd2f543c8b90571882898b1443367c22dc22fc19fbd9` |
| pacman-conf | `872c9e42d5e26e842ba0d9725e2d1db3fcee36dded7f1ff6f5ad1db3c9115478` | `5597d964798db3a9159703bbaf1018ca60ae892495b5cca2f70c048eca332b88` |

A10.1-C2 reproduced both raw ELF binaries. A10.1-C3 used Meson 1.12.1's internal RPATH transformation on copies to remove the build-tree RUNPATH; both final binaries matched the signed package and installed binaries byte for byte. The binaries remain dynamically linked; Meson's diagnostic mentioning a static executable is not evidence of static linkage. Stripping alone did not reproduce these hashes; symbol tables were retained.

## 03 / Independent local package reconstruction

| Control | Reported result |
|---|---|
| PKGBUILD SHA-256 | `9aa5a717775e98320f2733b81082c4f22e94a57ddf4fa884946b4c88cbf857de` |
| Package reconstruction | Successful, private fakeroot, no signing or installation |
| Payloads | 9/9 exact content matches |
| Archive structure | 22/22 entries in same order; 20 identical for compared attributes/content |
| Original compressed size | 139,892 bytes |
| Rebuilt compressed size | 140,033 bytes |
| Original archive SHA-256 | `3cfa8bf9cbd9195817881a36891b6e7adacd324a570e4391cf6e0ade2c5f2f8b` |
| Rebuilt archive SHA-256 | `b60d9373d1d36690407e89a3f9738d343370b755cb4c80bf58076b25f216cc9b` |

SOURCE_DATE_EPOCH was set to 1796354162. The only differing entries under the tested comparison were .BUILDINFO and .MTREE. BUILDINFO changed in builddir, startdir and installed inventory (1008 versus 1024 packages). The decoded MTREE differed only in its BUILDINFO record, and both recorded SHA-256 digests matched. PKGINFO was identical. No historical metadata was substituted.

**Conclusion:** local binary and payload reproducibility demonstrated as reported; the full compressed archive is NOT byte-identical under the current environment. Independent third-party reproducibility, historical-environment archive equivalence and signature reproduction are not established.

## 04 / Evidence references

| Evidence | Recorded manifest SHA-256 |
|---|---|
| Final binary reproduction | `fba49fd3bc81a3401f85e10d77152ee59f1db8fb968f143075ff4587c17eb526` |
| Package reconstruction | `95f208f42fe7d6f83c368e133184cc857a580cf132a695cb6dba7ef3f3376815` |

Evidence remains on the research device; no raw logs or binary packages are included. Seven compiler warnings about discarded const qualifiers were reported (six source locations); review remains pending. A10.2-B4 subsequently matched the official HTTPS-fetched commit and tree (see Provenance); no embedded signature found. Official ARM recipe provenance, GPL compliance and public release authorization remain open.

[Checkpoints](CHECKPOINTS.md) · [Provenance](PROVENANCE.md) · [Recovery](RECOVERY.md) · [Español](../README.es.md)

**BLACKARCH OPS | Verify. Preserve.**
