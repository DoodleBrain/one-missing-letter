# Self-critique (stage 1, written by the author at build time)

1. **Partly verified claims.** First research pass done (see docs/RESEARCH.md): plain-vs-tense stops, unreleased final consonants and the ㅐ/ㅔ merger are supported by the sources found; ㅓ/ㅡ difficulty for English speakers was NOT found in them and the tips for those vowels remain general knowledge. Sources are mostly learner blogs plus a few academic abstracts.
2. **No native review.** Korean meanings, romanization (hand-written) and level assignment (approximate TOPIK-like, not an official list) can contain mistakes. Example: 눈 has two meanings; some abstract words have one-line glosses only.
3. **Only one pair is built.** English → Korean. Russian, Polish and French users get nothing yet; only the structure is prepared.
4. **Code duplication.** The Korean page copies CSS/logic from the Polish page instead of sharing an engine. It works, but every fix has to be made twice until the engine is extracted.
5. **Thinner than the Polish page.** Korean has words only: one blank per round, no phrases, no grammar tab, no study log.
6. **Feedback channel is not live.** Without a form endpoint the button opens a pre-filled GitHub issue; most visitors have no GitHub account, so expect almost no feedback until an endpoint is configured in `voc.js`. The Web3Forms call has not been tested (the build environment cannot reach it).
7. **Automation is unproven.** The daily scheduled task has not run yet; it may fail to reach the repository, and it only pushes branches, so nothing goes live without a manual merge.
8. **Voice.** Korean text-to-speech depends on the visitor's device; some have no Korean voice.
9. **No measurement.** No analytics yet, so there is no evidence anyone uses the pages.

## Update (project 2 content pass)
- Fixed romanization: 성격 seonggyeok (was seongyeok), 은유 eunyu (was euyu). Replaced ambiguous or unnatural entries: 이상 → 개념, 모호 → 역설, 창의 → 창의성. Added second meanings: 사과 (apology), 정의 (definition), 시간 (hour).
- Russian, Polish and French meanings (181 each) and tips were written by the model; no native speaker has checked them.
- The feedback widget (voc.js) is still English-only on all pages.
- Romanization is Revised Romanization for every language; Russian speakers usually expect Cyrillic (Kontsevich) transcription, which is not provided.
- Level placement of some words is debatable (e.g. 불안, 배경 could be lower). Not checked against an official TOPIK list.
