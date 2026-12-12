# BLACKARCH OPS MODIFICATION RECORD
# This file differs from the upstream source.
# Historical distribution patches:
# patch-reproducible-builds.patch
# Declared author: Jelle van der Waa <jelle@archlinux.org>
# Declared patch date: Sat, 17 Aug 2024 15:58:36 +0200
# Application: FORWARD
# Historical integration date: unconfirmed.
# Notice added: 2026-12-06 UTC.
# Original third-party rights and notices retained.
# No BLACKARCH OPS ownership claimed over third-party changes.

self.description = "Check that installing a package retains INSTALL DATE with SOURCE_DATE_EPOCH"

p = pmpkg("pkg1")
p.files = ["foo/file1",
           "foo/file2"]
self.addpkg(p)

self.args = "-U %s" % p.filename()
self.env = {"SOURCE_DATE_EPOCH": "1662046009"}

self.addrule("PACMAN_RETCODE=0")
self.addrule("PKG_INSTALLDATE=pkg1|1662046009")
