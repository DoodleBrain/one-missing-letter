# Sources and status

## English Bible text
World English Bible (WEB), public domain. Downloaded from
https://github.com/TehShrike/world-english-bible (`json/`, raw.githubusercontent.com) on 2026-12-24.

- This is the standard WEB (with "Yahweh"), **not the Catholic edition**: ebible.org is blocked in the
  build environment. It has no deuterocanonical books. To do: switch to WEB Catholic Edition and re-run the build.
- The copy is a third-party JSON conversion; it was not compared with the eBible.org original.
- `build.py` stops if a word, phrase or sentence is not found in the cited verse; `python3 build.py --check`
  verifies that `data.js` matches. Prayer lines are the cited verses; only a lead-in ("Mary said,") and
  the outer dialogue quotation marks are cut.

## Prayers (10), all Scripture, verified against the text above
| Prayer | Verses |
|---|---|
| The Lord's Prayer | Matt 6:9-13 |
| Magnificat (part) | Luke 1:46-50 |
| Benedictus (part) | Luke 1:76-79 |
| Nunc Dimittis | Luke 2:29-32 |
| Priestly blessing | Num 6:24-26 |
| Psalm 23 | Ps 23:1-6 |
| Psalm 51 (part) | Ps 51:10-12 |
| Psalm 121 (part) | Ps 121:1-2, 7-8 |
| Psalm 100 (part) | Ps 100:1-2, 4-5 |
| Psalm 117 | Ps 117:1-2 |

## Left out
Traditional prayers outside the Bible, Leo XIII, St John Henry Newman, Cardinal Merry del Val: no source
could be fetched to verify the wording (Wikisource and Gutenberg are blocked here), so none is included.
No text by 20th-21st century popes or cardinals is used.

## Korean and Polish
All meanings and titles are plain translations written by AI for this app, not from any published Bible
or prayer book. **Not reviewed by a native speaker.** They may differ from familiar church wording.
On 2026-12-25 Polish lines that resembled the copyrighted Biblia Tysiąclecia were reworded, and on 2026-12-27
Korean lines that resembled the copyrighted Catholic Bible (한국천주교주교회의 『성경』). Both checks were made
from memory, not against the books; do a proper comparison (Polish and Korean) before selling the app.

## Verse translations
`verses_ko.tsv`, `verses_pl.tsv`: AI-written plain translations of the 93 verses shown with words, phrases and sentences.
Not from a published Bible; not reviewed by a native speaker.

## Learning Korean (EN→KO)
- Target text is the app's own AI-written Korean (the `ko` column), **not a published Korean Bible**; the English
  shown with it is the WEB quotation. Not reviewed by a native speaker. 157 words (same Korean merged).
- Play follows One Missing Letter's Korean games: one jamo missing from a syllable.
- Romanization (`rom.py`) is automatic Revised Romanization with the main sound changes; it matched all
  181 entries of the repository's `korean/words.tsv`, which does not cover every case.

## Checks
- `python3 verify.py`: every entry (638, both directions) is compared with the cited verse again; also quote marks and ko/pl fields.
- `node test.js`: plays all four tabs in all three language directions. In the app, "원문 전체 / Źródła" lists every entry with its full verse.
- Not checked: the JSON copy against the eBible.org original; translations by a native speaker.
- Wrong-letter choices that would spell another word found in the downloaded WEB books are not offered;
  a letter that spells a word outside those books can still appear (the meaning is shown as a hint).
- Share file: `python3 bundle.py out.html`.
