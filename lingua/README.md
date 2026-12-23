# lingua: Spanish (ko, en) and Greek (ko) games
- Sources: `es.tsv`, `el.tsv` (words/phrases/sentences by level), `grammar.py`, `pron.py` (Greek pronunciation tab), `hangul.py`, `template.html`.
- Build: `python3 lingua/build.py` (never edit the generated `*/index.html`).
- Checks: `python lingua/check.py` (needs `pip install wordfreq`), then `node tests/smoke.js`.
- Scheduled growth log: `lingua/LOG.md`.
