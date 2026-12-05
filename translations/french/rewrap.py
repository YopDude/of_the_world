#!/usr/bin/env python3
"""Re-wraps French rows that are too wide for their box.

usage: python3 rewrap.py text.xlsx out.xlsx

Only touches strings with a row over the limit. Never uses more rows than the English or more
bytes than the string has. Keeps ? ! : ; » with the word before and « with the word after.
Anything it can't fix gets a TOO WIDE note so it can be shortened by hand.
"""
import sys
from openpyxl import load_workbook

MAX_CHARS = {'Portrait': 15, 'No portrait': 18}   # visible characters per row (not counting the lead space)
NOTE = 'TOO WIDE: a row is over {n} characters and could not be re-wrapped. Please shorten.'

def tokens(text):
    words = text.split(' ')
    out = []
    for w in words:
        if out and w in ('?', '!', ':', ';', '»'):
            out[-1] += ' ' + w
        elif out and out[-1] == '«':
            out[-1] += ' ' + w
        elif w:
            out.append(w)
    return out

def wrap(text, width):
    rows = []
    for t in tokens(text):
        if rows and len(rows[-1]) + 1 + len(t) <= width:
            rows[-1] += ' ' + t
        else:
            rows.append(t)
    return rows

def main(src, dst):
    wb = load_workbook(src)
    ws = wb['Dialogue']
    head = [c.value for c in ws[1]]
    col = {h: i for i, h in enumerate(head)}
    fixed = flagged = 0
    for row in ws.iter_rows(min_row=2):
        typ = row[col['Type']].value
        fr = row[col['French']].value
        if typ not in MAX_CHARS or not fr:
            continue
        width = MAX_CHARS[typ]
        parts = fr.split(' / ')
        if all(len(p) <= width for p in parts):
            continue
        rows = wrap(' '.join(parts), width)
        note_cell = row[col['Reviewer notes']]
        lead = 1 if typ == 'Portrait' else 0
        size = sum(len(r) + lead for r in rows) + len(rows) - 1       # bytes once written to the ROM
        if (all(len(r) <= width for r in rows) and len(rows) <= row[col['Lines']].value
                and size <= row[col['Original bytes']].value):
            row[col['French']].value = ' / '.join(rows)
            fixed += 1
        else:
            note = NOTE.format(n=width)
            old = note_cell.value or ''
            if note not in old:
                note_cell.value = (old + '\n' + note).strip()
            flagged += 1
            print(f'needs shortening: id {row[0].value}: {fr}')
    wb.save(dst)
    print(f're-wrapped {fixed} strings, {flagged} need shortening -> {dst}')

if __name__ == '__main__':
    main(*sys.argv[1:3])
