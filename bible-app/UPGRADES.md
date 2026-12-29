# Upgrade log and plan

Every round: look for problems first (screens, texts, play), fix the most useful ones, then
`build.py`, `verify.py`, `node test.js`, `node test-records.js`, every puzzle on a 360x640 screen, commit to `new/bible`, update the shared page.
Keep "하나님" and three rounds per word (반복 ×3) as the default (owner's decisions). No main, no pull request, no trackers, payment or donation code.
Saved study records must keep working (keys `w:` `p:` `s:` `y:` and `kr:...` in `lumen-words`): the text is the key,
so after changing English phrases or Korean texts run `build.py`, `renames.py`, `build.py` (fills `renamed.tsv`).

## 2026-12-25
- Polish lines resembling the copyrighted Biblia Tysiąclecia reworded (from memory; needs a real comparison before sale).
- Levels follow how common a word is in the WEB, not only length.
- English to Korean: the whole verse is shown in Korean too. The studied word is marked in its verse.
- Keys 1-4 and Enter work.
- Unpaired quotation marks, Korean line breaks and three Korean verse lines fixed.

## 2026-12-26 (1/3)
- Polish translation of all 93 verses, shown on the result screen and in Źródła.
- 23 Polish meanings corrected (door, understanding, face, land and others).
- Study records survive changed texts (`renamed.tsv`); all 578 records of the 12-25 version were found again in a test.
- data.js halved: each verse is stored once.

## 2026-12-27 (2/3)
- All Korean lines reread: about 60 rewritten. Some were close to the copyrighted Catholic Bible (from memory; needs a real
  comparison before sale), "당신" for God became "주님", one meaning was wrong ("Seek, and you will find").
- English to Korean: "How to read the boxes" on the start screen, and sound tips for missed letters
  (texts from the owner's korean-for-english game).
- `renames.py` keeps study records when texts change; tested with records of two older versions.

## 2026-12-28 (3/3, last scheduled round)
- Missed items: an extra entry in the level menu, only while there are any.
- An open question is kept over a reload or a visit to the main page (field `cur`, on the device only).
- My records, inside "알아 두세요": copy, add on another device (nothing is overwritten by older data), delete (two taps).
- Two open tabs no longer overwrite each other's records. `test-records.js` covers all of this.

## 2026-12-29 (asked by the owner)
- Bible text changed to the WEB Catholic edition from eBible.org ("the LORD", "주님", "Pan" in place of "Yahweh").
- Six prayers from old books with their sources, among them Leo XIII and Cardinal Newman.
- 58 changed texts mapped in `renamed.tsv`; records of three older versions were found again.

## Open
1. Compare the Korean and Polish lines with the published Catholic Bibles; so far only from memory.
2. Native review of Korean and Polish. All meanings are AI-written.
3. Public-domain status of the St Michael translation in the EU.
4. Real phones, speech and screen readers were not tried. No legal or GDPR review was made.
5. Litany of Humility: needs a printed source that can be checked.
