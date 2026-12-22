# Overnight QC and fun upgrades (2026-12-21 → 22, until 08:00 Warsaw)

Scope: Korean pages for English/Russian/Polish/French speakers, landing page, hanja game (preview branch only). The Polish app is not touched.

## Plan (one item per cycle)
1. (19:50) QC Korean word data + daily goal (10 words), day streak, combo — **done**
2. (21:23) Korean: review words you missed first; a "level complete" screen — **done**
3. (23:23) Hanja (preview): daily goal, day streak, combo; refresh phone preview — **done**
4. (01:23) Korean: meaning spot-check for levels 1–3 in 4 languages; fix what is clearly wrong — **done** (all 6 levels)
5. (03:23) Landing: "continue where you left off" with today's count per game — **done**
6. (05:23) All pages: 360px layout, dark mode, keyboard check; fix issues — **done** (checked at 320px)
7. (07:23) Final check, summary for the user, stop the schedule — **done**

## Log
### Cycle 1
- Checked `korean/words.tsv`: 181 words, 6 levels, no empty fields, no duplicates. Romanization compared with a simple Revised Romanization rule: 13 differences, all correct sound-change spellings (직업 jigeop, 능력 neungnyeok, …). Meanings in 4 languages were not re-checked this cycle.
- Added to all 4 Korean pages: "Today n / 10" under the progress bar, "n days in a row" from day 2, a green "Daily goal reached" line on the 10th word, and "n in a row" after 3+ correct answers in a row. Saved on the device only.
- Verified: smoke tests 7/7; Playwright played 10 words in each of the 4 languages, the goal line appeared on the 10th, no page errors. Not verified: the streak across real days (logic only), real phones.

### Cycle 2 (22:23 Warsaw)
- Korean pages: words answered wrong now come back more often (about 30% of picks, with a short label), until answered cleanly. When the last word of a level is done, a "Level n complete" line and a "Go to level n+1" button appear, and auto-advance waits.
- Verified: smoke tests 6/6; Playwright reached the level-complete screen and moved to level 2 in all 4 languages; the missed-word label appeared in runs for Russian and Polish (it is random). Not verified: real phones; translations of the new lines were not reviewed by a native speaker.

### Cycle 3 (00:23 Warsaw)
- Hanja game (preview branch and private phone preview only): "오늘 n / 10" line, day streak from day 2, a goal line on the 10th character, and a "n번 연속 정답" line after 5+ correct answers.
- Verified: smoke tests 7/7 on the preview branch; Playwright played 10 characters, goal and combo lines appeared, no page errors. Not verified: layout by eye, streak across real days, real phones.

### Cycle 4 (02:23 Warsaw)
- Read all 181 words with their English, Russian, Polish and French meanings (levels 1–6, more than planned). Found no clearly wrong meaning, so no data was changed.
- This was a check by the same AI that wrote the list, not by a native speaker or a dictionary, so it cannot count as independent verification.

### Cycle 5 (04:23 Warsaw)
- Landing page: a "Continue / 이어하기" card appears for visitors who have saved progress, with level, today's count and streak for each Korean game, and a link back to the Polish app (no counts there; the Polish app was not changed). Hidden for first-time visitors.
- Verified: smoke tests 6/6; Playwright showed the card hidden when empty, and after playing one word it showed "Level 1 · Today 1 / 10" in English and Korean, with no sideways scroll at 360px. Not verified: real phones; the Polish entry was not exercised in a test.

### Cycle 6 (06:23 Warsaw)
- Checked landing, 4 Korean pages (main) and hanja (preview) at 320px width, light and dark: no sideways scroll; answer buttons reachable with Tab.
- Fixed: the "how to read the cards" toggle was 28px tall on the Korean pages and hanja; now 40px.
- Left as is: in dark mode the large red "?" blank has contrast about 3.1–3.4, which is acceptable for large text only.
- Verified: smoke tests 6/6 (main) and 7/7 (hanja preview). Not verified: real phones, screen readers, real fonts (web fonts were blocked in this check).

### Cycle 7 (07:23 Warsaw) — last run
- Re-ran the smoke tests on main: 6/6 pass. The live site itself cannot be opened from this environment, so it is not verified.
- Stopped the 2-hour schedule.
