import json
import os
import subprocess
from pathlib import Path

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def run(*args):
    return subprocess.check_output(
        args, text=True
    )

print("UID:", os.getuid())
print("GID:", os.getgid())

require(os.getuid() != 0, "Root prohibited")
require(not os.getgroups(), "Supplementary groups")

for path in (
    "/home", "/root", "/etc", "/var",
    "/data", "/storage", "/sys", "/proc"
):
    require(
        not Path(path).exists(),
        f"Unexpected host path: {path}"
    )

for path in ("/", "/usr", "/input", "/candidate"):
    require(
        os.statvfs(path).f_flag & os.ST_RDONLY,
        f"Writable protected mount: {path}"
    )

require(
    not os.statvfs("/output").f_flag & os.ST_RDONLY,
    "Output not writable"
)

print("FILESYSTEM ISOLATION: PASS")

links = json.loads(
    run("/usr/bin/ip", "-j", "link", "show")
)

allowed_inactive = {
    "tunl0", "gre0", "gretap0", "erspan0",
    "ip_vti0", "ip6_vti0", "sit0",
    "ip6tnl0", "ip6gre0"
}

require(
    any(link["ifname"] == "lo" for link in links),
    "Loopback missing"
)

for link in links:
    name = link["ifname"]
    flags = set(link.get("flags", []))

    if name == "lo":
        require("LOOPBACK" in flags,
                "Invalid loopback")
        require("UP" in flags,
                "Loopback inactive")
        continue

    require(
        name in allowed_inactive,
        f"Unexpected interface: {name}"
    )

    require(
        "UP" not in flags
        and "LOWER_UP" not in flags
        and link.get("operstate") == "DOWN",
        f"Active external interface: {name}"
    )

    print("INACTIVE KERNEL INTERFACE:", name)

import ipaddress

addresses = json.loads(
    run("/usr/bin/ip", "-j", "address", "show")
)

for interface in addresses:
    name = interface["ifname"]

    for address in interface.get("addr_info", []):
        value = ipaddress.ip_address(address["local"])

        require(
            name == "lo" and value.is_loopback,
            f"Unexpected IP assignment: {name}"
        )

print("INTERFACE VALIDATION: PASS")
print("ADDRESS VALIDATION: PASS")

with open("/input/host-netns.txt") as f:
    host_namespace = f.read().strip()

import ctypes

class CapHeader(ctypes.Structure):
    _fields_ = [
        ("version", ctypes.c_uint32),
        ("pid", ctypes.c_int)
    ]

class CapData(ctypes.Structure):
    _fields_ = [
        ("effective", ctypes.c_uint32),
        ("permitted", ctypes.c_uint32),
        ("inheritable", ctypes.c_uint32)
    ]

libc = ctypes.CDLL(None, use_errno=True)

header = CapHeader(0x20080522, 0)
data = (CapData * 2)()

require(
    libc.capget(
        ctypes.byref(header),
        ctypes.byref(data)
    ) == 0,
    "Capability query failed"
)

require(
    all(
        not item.effective
        and not item.permitted
        and not item.inheritable
        for item in data
    ),
    "Unexpected process capabilities"
)

require(
    libc.prctl(39, 0, 0, 0, 0) == 1,
    "NoNewPrivs not enabled"
)

print("PROCESS CAPABILITIES: ZERO")
print("NO NEW PRIVILEGES: PASS")


for family in ("-4", "-6"):
    routes = json.loads(
        run(
            "/usr/bin/ip", family,
            "-j", "route", "show",
            "table", "all"
        )
    )

    for route in routes:
        require(
            route.get("dev") == "lo"
            and route.get("type") in (
                "local", "broadcast", "unicast"
            )
            and route.get("dst") in (
                "127.0.0.0/8",
                "127.0.0.1",
                "127.255.255.255",
                "::1"
            )
            and "gateway" not in route,
            "Unexpected network route"
        )

print("NETWORK ISOLATION: PASS")

subprocess.run(
    [
        "/usr/bin/sha256sum",
        "--strict", "-c",
        "/candidate/build-tools/ABI-SHA256.txt"
    ],
    check=True
)

print("ISOLATED ABI: PASS")

work = Path("/output")

source = work / "probe.c"

source.write_text(
    '#include <stdio.h>\n'
    'int main(void) {\n'
    '    puts("AARCH64 COMPILER PROBE: PASS");\n'
    '    return 0;\n'
    '}\n'
)

binary = work / "probe"

subprocess.run(
    [
        "/usr/bin/gcc",
        "-march=armv8-a",
        "-O2",
        "-fPIE", "-pie",
        "-fstack-protector-strong",
        "-D_FORTIFY_SOURCE=3",
        "-Wl,-z,relro,-z,now",
        str(source),
        "-o", str(binary)
    ],
    check=True
)

header = run(
    "/usr/bin/readelf", "-hW", str(binary)
)

require("AArch64" in header, "Wrong architecture")
require("ELF64" in header, "Wrong ELF class")

print(header)
print(run(str(binary)).strip())

print("MESON:", run(
    "/usr/bin/meson", "--version"
).strip())

print("NINJA:", run(
    "/usr/bin/ninja", "--version"
).strip())

for package in (
    "libarchive", "libcurl", "gpgme", "openssl"
):
    version = run(
        "/usr/bin/pkgconf",
        "--modversion", package
    ).strip()

    print("PKGCONF:", package, version)

print("ISOLATED BUILD PREFLIGHT: PASS")
