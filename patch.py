#!/usr/bin/env python3
"""Apply the FPS fix to the official Status-Monitor-Overlay.ovl 1.4.1+r5.
Usage: python patch.py <original.ovl> <output.ovl>"""
import hashlib, struct, sys

SRC_MD5 = "4f41a0aad96967f3f7b445fc5ede1596"
OUT_MD5 = "94116aa5ca9a262ad6ce1ebef688bfb0"
movz = lambda reg, imm: 0x52800000 | (imm << 5) | reg

data = bytearray(open(sys.argv[1], "rb").read())
if hashlib.md5(data).hexdigest() != SRC_MD5:
    sys.exit("This is not the official 1.4.1+r5 file.")

# 1) Thread priority (w5 of threadCreate) raised to 0x2A.
for old, offsets in {0x3F: (0x3E968, 0x403E4, 0x48028, 0x7D0F8),
                     0x38: (0x3EA28, 0x403B8, 0x47FFC, 0x63634, 0x79D48, 0x7D0CC)}.items():
    for off in offsets:
        assert struct.unpack_from("<I", data, off)[0] == movz(5, old)
        struct.pack_into("<I", data, off, movz(5, 0x2A))

# 2) "Game is out of focus" is always false (cset w25, ls -> mov w25, #0).
struct.pack_into("<I", data, 0x3C8D8, movz(25, 0))

assert hashlib.md5(data).hexdigest() == OUT_MD5
open(sys.argv[2], "wb").write(data)
print("OK:", OUT_MD5)
