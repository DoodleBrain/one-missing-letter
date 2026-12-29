# Sources and status

## English Bible text
World English Bible, **Catholic edition**, public domain. Downloaded from
https://ebible.org/Scriptures/eng-web-c_vpl.zip on 2026-12-29 (edition page: https://ebible.org/eng-web-c/).

- It prints "the LORD" where the standard WEB has "Yahweh"; Korean and Polish follow with "주님" and "Pan".
- "World English Bible" is a trademark of eBible.org: only the unchanged text may carry the name. `build.py` stops if a
  word, phrase or sentence is not found in the cited verse; `verify.py` checks `data.js` again.
- Left out around quotations: psalm headings ("A Psalm by David."), lead-ins ("Mary said,") and unpaired outer
  quotation marks. The words themselves are not changed.

## Prayers from the Bible (10)
The Lord's Prayer Matt 6:9-13; Magnificat (part) Luke 1:46-50; Benedictus (part) Luke 1:76-79; Nunc Dimittis Luke 2:29-32;
Priestly blessing Num 6:24-26; Psalm 23; Psalm 51:10-12; Psalm 121:1-2, 7-8; Psalm 100:1-2, 4-5; Psalm 117.

## Prayers from old books (6)
Text from the English Wikisource, fetched 2026-12-29; the excerpts are kept in `prayer_sources.json` and every line is
checked against them (line breaks and decorative capitals aside).

| Prayer | Printed source | Author, status |
|---|---|---|
| Hail Mary; Act of Contrition | The Army and Navy Hymnal, ed. H. A. Smith, 1920 | traditional |
| Hail, Holy Queen | F. X. Lasance, With God, 1911 | traditional |
| Anima Christi | F. X. Lasance, My Prayer-Book, 1908 | traditional (14th c.) |
| Prayer to St Michael | F. X. Lasance, With God, 1911 ("Leo XIII, Sept. 25, 1888") | Pope Leo XIII, d. 1903; translator not named |
| Lead, Kindly Light, 1st verse | Poems That Every Child Should Know, ed. M. E. Burt, 1904 | John Henry Newman, d. 1890 |

All were printed in the USA before 1931, so they are in the public domain there. For the EU this was not checked by a lawyer;
the unnamed translator of the St Michael prayer is the least certain case.

Not included: the Litany of Humility (linked with Cardinal Merry del Val), not found in a source that could be checked.
No text by popes or cardinals of the 20th-21st century copyright period is used.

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
- `python3 verify.py`: every entry (694, both directions) is compared with its verse or book excerpt again; also quote marks and ko/pl fields.
- `node test.js`: plays all four tabs in all three language directions. In the app, "원문 / Źródła" lists every entry with its full verse.
- Not checked: translations by a native speaker; the Wikisource pages against the printed books.
- Wrong-letter choices that would spell another word found in the downloaded WEB books are not offered;
  a letter that spells a word outside those books can still appear (the meaning is shown as a hint).
- Share file: `python3 bundle.py out.html`.
