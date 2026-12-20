# Card layout guideline (Korean pages)

One Hangul syllable = one box. Cells inside, by vowel shape:

| Vowel type | Examples | Layout |
|---|---|---|
| Vertical (ㅏ ㅐ ㅑ ㅓ ㅔ ㅕ ㅣ …) | 실, 자 | initial and vowel side by side; final consonant (받침) in a bottom row if present |
| Horizontal (ㅗ ㅛ ㅜ ㅠ ㅡ) | 꽃, 도 | initial, vowel, final stacked in 3 rows (2 rows without a final) |
| Compound (ㅘ ㅝ ㅢ …) | 관, 의 | like horizontal: the compound vowel is ONE cell |

Missing letter = red dashed cell with `?`. Colours in the on-page guide: blue = initial consonant, green = vowel, orange = final consonant.
Reference sheet: `docs/preview-box-layout.png`. The on-page guide is built from `GUIDE` in `korean/build.py` (4 languages) and `guideInit()` in `korean/template.html`.
