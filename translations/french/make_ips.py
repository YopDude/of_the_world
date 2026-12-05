#!/usr/bin/env python3
"""Makes an IPS patch from the original ROM and the translated one.

usage: python3 make_ips.py original.gbc translated.gbc out.ips
"""
import sys

def make_ips(a, b):
    out = bytearray(b'PATCH')
    i = 0
    while i < len(b):
        if i < len(a) and a[i] == b[i]:
            i += 1
            continue
        start = i
        if start == 0x454F46:          # would read as "EOF", start one byte earlier
            start -= 1
        end = i
        while end < len(b) and end - start < 0xFFFF and (end >= len(a) or a[end] != b[end]
                                                         or b[end + 1:end + 4] != a[end + 1:end + 4]):
            end += 1
        out += start.to_bytes(3, 'big') + (end - start).to_bytes(2, 'big') + b[start:end]
        i = end
    return bytes(out + b'EOF')

def apply_ips(rom, patch):
    rom = bytearray(rom)
    p = 5
    while patch[p:p + 3] != b'EOF':
        off = int.from_bytes(patch[p:p + 3], 'big'); size = int.from_bytes(patch[p + 3:p + 5], 'big')
        rom[off:off + size] = patch[p + 5:p + 5 + size]
        p += 5 + size
    return bytes(rom)

if __name__ == '__main__':
    a = open(sys.argv[1], 'rb').read()
    b = open(sys.argv[2], 'rb').read()
    patch = make_ips(a, b)
    assert apply_ips(a, patch) == b
    open(sys.argv[3], 'wb').write(patch)
    print(f'{sys.argv[3]}: {len(patch)} bytes')
