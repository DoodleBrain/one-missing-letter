# lingua: Spanish (ko, en) and Greek (ko) games
- Sources: `es.tsv`, `el.tsv` (words/phrases/sentences by level), `grammar.py`, `pron.py` (Greek pronunciation tab), `hangul.py`, `template.html`.
- `es_ex.tsv` (example + collocation, required for every es word), `es_verbs.tsv`, `extra.py`: lines shown after each answer.
- Optional, shown after a phrase or sentence when present: `<lang>_pex.tsv` (`phrase|example|ko|en`), `<lang>_why.tsv` (`phrase or sentence|ko note|en note`); formats in `docs/PARITY.md`. Wrong lines are reported by the build and left out.
- Study log (search, solve again) and record export/import (`OML1:` text) are in `template.html`; log entries only ever gain fields.
- Grammar tab: practice, explanation and review test from the optional `<lang>_gq.tsv`; without it only the static explanation from `grammar.py` is shown.
- Conversation tab from the optional `<lang>_talk.tsv`; not shown without it. Auto level and blanks-per-word settings work like the Polish app.
- Build: `python3 lingua/build.py` (never edit the generated `*/index.html`).
- Checks: `python lingua/check.py` (needs `pip install wordfreq`), then `node tests/smoke.js`.
- Scheduled growth log: `lingua/LOG.md`.
