#!/usr/bin/env python3
"""Moves the text spreadsheet over to a new build of the game.

usage: python3 map_rom.py old.gbc new.gbc text.xlsx out.xlsx 1.6.2

Finds every row's English in the new ROM (same order first, then moved strings by their
neighbours, then by text alone). Removed lines go to a "Removed in ..." sheet, new lines are
added with new IDs and an empty French cell. Also updates the Debug menu offsets.
"""
import sys, os, difflib, copy, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from openpyxl import load_workbook
from scan_text import scan

COUNTDOWN = {b'3...', b'2...', b'1...'}

def english_of(body, prefix):
    if prefix == bytes.fromhex('03020201'):                       # menu
        return ' / '.join(p.decode('cp1252') for p in body.split(b'\n\x02\x01'))
    rows = body.decode('cp1252').split('\n')
    portrait = all(r.startswith(' ') for r in rows) and prefix == bytes.fromhex('01ff0201')
    if portrait:
        rows = [r[1:] for r in rows]
    return ' / '.join(rows), ('Portrait' if portrait else 'No portrait'), len(rows)

def main(old_path, new_path, xlsx, out, label):
    old = open(old_path, 'rb').read()
    new = open(new_path, 'rb').read()
    wb = load_workbook(xlsx)
    ws = wb['Dialogue']
    head = [c.value for c in ws[1]]
    col = {h: i for i, h in enumerate(head)}
    ncol = len(head)
    rows = [[c.value for c in r] for r in ws.iter_rows(min_row=2, max_col=ncol)]
    fo, fn = scan(old), scan(new)

    dbg_ws = wb['Debug menu']
    dbg_bodies = {}
    for r in dbg_ws.iter_rows(min_row=2):
        if r[2].value:
            o = int(r[2].value, 16)
            b = fo[o][1] if o in fo else None
            if b is None:                     # read up to the terminator
                b = old[o:old.find(b'\0', o)]
            dbg_bodies[b] = r

    A = [fo[int(r[col['ROM offset (hex)']], 16)][1] for r in rows]
    newl = sorted(o for o in fn if fn[o][1] not in COUNTDOWN and fn[o][1] not in dbg_bodies)
    B = [fn[o][1] for o in newl]

    match = {}                                         # old row index -> new list index
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1):
                match[i1 + k] = j1 + k
    def ctx(seq, i, before, after):
        return (seq[i - 1] if before and i > 0 else None, seq[i],
                seq[i + 1] if after and i + 1 < len(seq) else None)
    for before, after in ((True, True), (True, False), (False, True), (False, False)):
        used = set(match.values())
        free = {}
        for j in range(len(B)):
            if j not in used:
                free.setdefault(ctx(B, j, before, after), []).append(j)
        for i in range(len(A)):
            if i in match:
                continue
            k = ctx(A, i, before, after)
            if free.get(k):
                match[i] = free[k].pop(0)

    removed = [rows[i] for i in range(len(A)) if i not in match]
    used = set(match.values())
    next_id = max(r[col['ID']] for r in rows) + 1
    out_rows = []
    for i, r in enumerate(rows):
        if i in match:
            o = newl[match[i]]
            r[col['ROM offset (hex)']] = f'0x{o:06X}'
            r[col['Bank']] = o // 0x4000
            out_rows.append((o, r))
    added = []
    for j, o in enumerate(newl):
        if j in used:
            continue
        pre, body = fn[o]
        eng, typ, lines = english_of(body, pre)
        r = [None] * ncol
        r[col['ID']], r[col['English']], r[col['Type']] = next_id, eng, typ
        r[col['Lines']], r[col['Original bytes']] = lines, len(body)
        r[col['ROM offset (hex)']], r[col['Bank']] = f'0x{o:06X}', o // 0x4000
        r[col['Reviewer notes']] = f'New in {label}.'
        next_id += 1
        out_rows.append((o, r))
        added.append(r)
    out_rows.sort(key=lambda x: x[0])

    # rewrite the Dialogue sheet: same column styles, formulas renumbered for each row
    style_row = [copy.copy(c._style) for c in ws[2]]
    fit = {}                                            # fit-check formula per type, as a template
    for r_i in range(2, ws.max_row + 1):
        t = ws.cell(r_i, col['Type'] + 1).value
        f = ws.cell(r_i, col['Fit check'] + 1).value
        fit.setdefault(t, f.replace(f'C{r_i}', 'C{r}').replace(f'H{r_i}', 'H{r}'))
    ws.delete_rows(2, ws.max_row)
    for n, (_, r) in enumerate(out_rows, start=2):
        for k, v in enumerate(r):
            cell = ws.cell(n, k + 1, v)
            cell._style = copy.copy(style_row[k])
        ws.cell(n, col['Fit check'] + 1, fit[r[col['Type']]].format(r=n))
    last = len(out_rows) + 1
    ws.auto_filter.ref = f'A1:J{last}'
    cf = ws.conditional_formatting
    rules = [(rule) for rng in list(cf._cf_rules) for rule in cf._cf_rules[rng]]
    cf._cf_rules.clear()
    for rule in rules:
        cf.add(f'D2:D{last}', rule)

    # removed rows
    if removed:
        rs = wb.create_sheet(f'Removed in {label}')
        rs.append(head)
        for c, src in zip(rs[1], ws[1]):
            c._style = copy.copy(src._style)
        for r in removed:
            r = list(r)
            r[col['Fit check']] = None          # the formula pointed at its old row
            rs.append(r)
        for k, v in ws.column_dimensions.items():
            rs.column_dimensions[k].width = v.width

    # debug menu offsets
    for b, r in dbg_bodies.items():
        hits = [o for o in fn if fn[o][1] == b] or [i for i in range(len(new)) if new.startswith(b + b'\0', i)][:1]
        if hits:
            r[2].value, r[3].value = f'0x{hits[0]:06X}', hits[0] // 0x4000

    # read me
    sha = hashlib.sha1(new).hexdigest()
    rm = wb['Read me']
    for row in rm.iter_rows():
        for cell in row:
            v = cell.value
            if not isinstance(v, str):
                continue
            if v.startswith('Of the World '):
                cell.value = f'Of the World {label}: text and French draft'
            elif v.startswith('Source ROM:'):
                cell.value = (f'Source ROM: of-the-world-{label.replace(".", "_")}.gbc, SHA-1 {sha}. '
                              'Offsets only apply to this exact build.')
            elif v.startswith('=') and 'Dialogue!' in v:
                cell.value = v.replace('2821', str(last))
    wb.save(out)
    print(f'matched {len(match)} rows, removed {len(removed)}, added {len(added)} -> {out}')
    for r in removed:
        print('  removed:', r[col['ID']], r[col['English']])
    for r in added:
        print('  added:  ', r[col['ID']], r[col['ROM offset (hex)']], r[col['Type']], r[col['English']])

if __name__ == '__main__':
    main(*sys.argv[1:6])
