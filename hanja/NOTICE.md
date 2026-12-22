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

## 한국 교재 기준 (중·고 구분, 훈음)
- 중학교용 900자 / 고등학교용 900자 구분과 훈음: 위키낱말사전 「부록:한문 교육용 기초 한자 1800」, CC BY-SA 4.0. `data/textbook.tsv`로 정리했어요.
  - 위키 목록의 蹟(자취 적) 대신, Unicode Unihan kKoreanEducationHanja에 있는 嫌(싫어할 혐)을 고등학교용으로 넣었어요. 두 자료가 이 한 글자에서 달라요.
- 부수: Unihan kRSUnicode(강희자전 214부수). 부수 이름, 다른 음, 상형·지사·회의 예시는 손으로 적었어요(`data/textbook_extra.py`).
- 형성 표시는 규칙으로 정해요: 부수가 뜻 부분이고, 다른 부품의 음이 글자 음과 같거나 운(모음+받침)이 같을 때만요.
