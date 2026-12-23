# lingua: Spanish (ko, en) and Greek (ko) games
- Sources: `es.tsv`, `el.tsv` (words/phrases/sentences by level), `grammar.py`, `pron.py` (Greek pronunciation tab), `hangul.py`, `template.html`.
- `es_ex.tsv` (example + collocation, required for every es word), `es_verbs.tsv`, `extra.py`: lines shown after each answer.
- Spaced repetition (in `template.html`): 1, 2, 3, 7, 14, 30 days; a mistake resets to 1 day.
- Build: `python3 lingua/build.py` (never edit the generated `*/index.html`).
- Checks: `python lingua/check.py` (needs `pip install wordfreq`), then `node tests/smoke.js`.
- Scheduled growth log: `lingua/LOG.md`.
