#!/usr/bin/env python3
"""Finds the text strings in the ROM.

Strings end with 00 and start right after one of these:
  01 FF 02 01  box with portrait (a few without)
  85 01 40 00  box without portrait
  00 03 03 02  box without portrait (rare)
  03 02 02 01  menu (options split by 0A 02 01)
"""
PREFIXES = [bytes.fromhex(h) for h in ('01ff0201', '85014000', '00030302', '03020201')]
MENU = bytes.fromhex('03020201')

def printable(b):
    return b == 0x0A or 0x20 <= b <= 0x7E or 0x80 <= b <= 0xFF

def scan(rom):
    found = {}
    for pre in PREFIXES:
        i = rom.find(pre)
        while i != -1:
            start = i + 4
            end = rom.find(b'\0', start, start + 400)
            if end > start + 1:
                body = rom[start:end]
                check = body.replace(b'\n\x02\x01', b'\n') if pre == MENU else body
                if all(printable(b) for b in check) and check.strip():
                    found[start] = (pre, body)
            i = rom.find(pre, i + 1)
    return found
