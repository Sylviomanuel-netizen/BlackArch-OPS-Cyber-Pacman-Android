#!/usr/bin/bash
set -Eeuo pipefail
umask 077

/usr/bin/python3 -I -B -u /input/probe.py

/usr/bin/python3 -I -B -u /input/native-package.py
