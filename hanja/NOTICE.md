# Data sources for the hanja game

- **Character list and readings (음)**: the 1,800 basic hanja for education (`kKoreanEducationHanja`, 2007 list)
  and the education readings (`kHangul` entries marked `E`) from the Unicode Han Database (Unihan),
  © Unicode, Inc., under the Unicode License v3 (https://www.unicode.org/license.txt).
  Read from the `@mandel59/mojidata` package, which bundles Unihan.
- **Two-part splits and the meaning/sound roles of parts** (`data/chars.json` fields `op`, `p`, `ph`, `se`, `t`):
  derived from Make Me a Hanzi `dictionary.txt` (https://github.com/skishore/makemeahanzi),
  which is licensed under the GNU Lesser General Public License v3 or later.
  `data/chars.json` and `data/comps.json` are therefore also available under LGPL-3.0-or-later.
  Korean glyph forms (靑, 淸 …) and a few manual splits were added in `tools/extract.py`.
- **Meanings (훈)** in `data/hun.txt` were written for this project and have not yet been checked
  against a dictionary or by a reviewer.

`tools/extract.py` rebuilds `chars.json` / `comps.json`:
`python3 tools/extract.py <path to mojidata moji.db> <path to makemeahanzi dictionary.txt> data/chars.json`
