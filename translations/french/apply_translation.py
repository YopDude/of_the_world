#!/usr/bin/env python3
"""Writes the French column into a copy of the ROM.

usage: python3 apply_translation.py rom.gbc text.xlsx out.gbc [--keep-menu-separators]

- each string has to fit in the space the English used, otherwise it's skipped
- " / " = line break (or next option in a menu). text is cp1252, portrait lines get a leading space
- shorter strings get padded with spaces so nothing after them moves. padding goes at the end of
  rows (last row first), never past the box edge: 16 cells with a portrait (space + 15 chars),
  18 without. the 16th portrait cell is where the right border is drawn, so writing there breaks it
- menus: options are normally separated by 0A 02 01. the 02 01 isn't needed (tested), so only 0A
  is written. --keep-menu-separators keeps the original ones
"""
import sys
from openpyxl import load_workbook

ROW_CELLS = {'Portrait': 16, 'No portrait': 18}   # cells per row, including the leading space

def text_bytes(s, typ, compact=True):
    parts = s.split(' / ')
    if typ == 'Menu':
        sep = b'\n' if compact else b'\n\x02\x01'
        return sep.join(p.encode('cp1252') for p in parts)
    if typ == 'Portrait':
        parts = [' ' + p for p in parts]
    return '\n'.join(parts).encode('cp1252')

def padded_text(fr, typ, budget, english_rows):
    """Return exactly `budget` bytes of text with padding kept inside the box width."""
    lead = ' ' if typ == 'Portrait' else ''
    rows = [lead + p for p in fr.split(' / ')]
    width = ROW_CELLS[typ]
    extra = budget - (sum(len(r) for r in rows) + len(rows) - 1)
    if extra < 0:
        return None
    # 1) spaces at the ends of existing rows, last row first, never past the box width
    for i in range(len(rows) - 1, -1, -1):
        room = max(0, width - len(rows[i]))
        add = min(extra, room)
        rows[i] += ' ' * add
        extra -= add
    # 2) blank rows, up to the number of rows the English used
    while extra > 0 and len(rows) < english_rows:
        fill = min(extra - 1, width)            # one byte goes to the line break
        if fill < 0:
            break
        rows.append(' ' * fill)
        extra -= 1 + fill
    # 3) anything left over has nowhere safe to go: put it on the last row (may touch the border)
    if extra > 0:
        rows[-1] += ' ' * extra
        extra = -extra                          # signal to the caller
    return '\n'.join(rows).encode('cp1252'), extra

def main(rom_path, xlsx_path, out_path, keep_separators=False):
    rom = bytearray(open(rom_path, 'rb').read())
    ws = load_workbook(xlsx_path)['Dialogue']
    head = [c.value for c in ws[1]]
    col = {name: head.index(name) for name in
           ('ID', 'English', 'French', 'Type', 'Lines', 'Original bytes', 'ROM offset (hex)')}
    applied = skipped = overflow = wide = 0
    for row in ws.iter_rows(min_row=2, values_only=True):
        fr = row[col['French']]
        if not fr:
            continue
        rid, eng, typ = row[col['ID']], row[col['English']], row[col['Type']]
        budget = row[col['Original bytes']]
        where = row[col['ROM offset (hex)']]
        off = int(where, 16)
        # safety: the ROM must still hold the original English, laid out the original way
        expect = text_bytes(eng, typ, compact=False)
        if bytes(rom[off:off + len(expect)]) != expect or rom[off + len(expect)] != 0:
            print(f'SKIP id {rid} at {where}: the ROM does not hold the expected English text here')
            skipped += 1
            continue
        if typ == 'Menu':
            new = text_bytes(fr, typ, compact=not keep_separators)
            if len(new) > budget:
                print(f'TOO LONG id {rid} at {where}: needs {len(new)} bytes, has {budget}  ({fr})')
                skipped += 1
                continue
            new = new + b' ' * (budget - len(new))
        else:
            lead = 1 if typ == 'Portrait' else 0
            if any(len(p) + lead > ROW_CELLS[typ] for p in fr.split(' / ')):
                print(f'TOO WIDE id {rid} at {where}: a row is over {ROW_CELLS[typ] - lead} characters'
                      f' and will break the box border  ({fr})')
                wide += 1
            res = padded_text(fr, typ, budget, row[col['Lines']])
            if res is None:
                print(f'TOO LONG id {rid} at {where}: does not fit in {budget} bytes  ({fr})')
                skipped += 1
                continue
            new, left = res
            if left < 0:
                overflow += 1
                print(f'PADDING id {rid} at {where}: no room left inside the box for the padding  ({fr})')
        assert len(new) == budget
        rom[off:off + budget] = new
        applied += 1
    open(out_path, 'wb').write(bytes(rom))
    print(f'applied {applied} strings, skipped {skipped}, rows too wide: {wide}, '
          f'padding that had to exceed the row width: {overflow} -> {out_path}')

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    main(*args[:3], keep_separators='--keep-menu-separators' in sys.argv)
