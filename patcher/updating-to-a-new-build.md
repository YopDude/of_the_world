# Updating the translation to a new game build

Done for 1.5.2 → 1.6.2 on 2026-12-05.

## How text is found
Every string ends with 00. The 4 bytes before it are one of:
- `01 FF 02 01`: text box with a portrait (lines start with a space). A few no-portrait strings use it too.
- `85 01 40 00` or `00 03 03 02`: text box without a portrait.
- `03 02 02 01`: menu (options separated by `0A 02 01`).

scan_text.py finds strings this way. On 1.5.2 it finds all 2,820 spreadsheet strings, plus the countdown "3... 2... 1...", which isn't in the sheet.

## Steps for a new build
1. `python3 map_rom.py old.gbc new.gbc old-text.xlsx new-text.xlsx <version>`: moves every row to its new offset. Removed strings go to a "Removed in <version>" sheet. New strings are added with new IDs, an empty French cell and a "New in <version>" note.
2. Translate the new rows (filter on Reviewer notes "New in").
3. `python3 rewrap.py` if any rows are too wide, then `python3 apply_translation.py new.gbc new-text.xlsx out.gbc`.

## 1.5.2 → 1.6.2 changes
- 2,819 strings unchanged (many moved within the ROM).
- Removed: "But the bed was so uncomfortable that she lost HP." (ID 2600)
- Added: IDs 2821–2824 ("But the bed was too uncomfortable.", "She won't feel too rested when she wakes up...", "I can't see...", "But maybe I can still fight!").
- Claude drafted French for the 4 new strings and shortened 30 strings that touched the box border. All are marked "Please review" in Reviewer notes.

## Debug room patch on a new build (patcher index.html)
The patcher looks for a `C3 xx xx 00` jump in bank 0 (the "anchor"), then writes 7 bytes after it: start X (2), start Y (2), map bank (1), map address (2). Each build moves the jump target, so the anchor needs adding to `ANCHORS`.
- 1.6.2: `C3 89 70 00`
- 1.6.3: `C3 88 77 00` at 0x5D4 (added 2026-12-06). Debug room header still found once, at 0x19BB16 (bank 0x66, addr 0x7B16).
- To find it in a new build: list `C3 ?? ?? 00` matches in the first 0x4000 bytes. The right one is followed by 4 bytes, then a bank + address that point at a map header shaped like the debug room signature (`14 xx xx xx 00 00 0x 00`).
