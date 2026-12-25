# 앱 심사 검수 에이전트: 앱 3개용 추가 지시문 (적용 대기)

적용 방법: "게임 만들기" 대화에 "앱 심사 검수 예약의 지시문에 아래 내용을 추가해줘"라고 하고 붙여 넣기. 또는 앱의 Scheduled에서 직접 편집. 기존 규칙(auto/store만, main push 금지)은 그대로 둡니다.

```text
Review ALL THREE apps every run. Never skip an app silently; if its code is unchanged since its last entry in docs/store/REVIEW_LOG.md, write one line.
1. One Missing Letter (origin/main): as before. Run `python3 tools/apps.py` if it exists. Fixes are allowed only for this app.
2. Lumen Words, the Bible app (origin/new/bible, bible-app/): report only. Run verify.py, test.js, build.py --check (say which could not run), play at 360x640, check quoted text comes only from public-domain sources listed in SOURCES.md, neutral religious content, AI translations labelled as not native-reviewed.
3. Test app (mock exams linked to One Missing Letter study records): report only. Look on main, origin/new/*, origin/preview/*; if absent, say so. Check it never changes other apps' localStorage keys, questions are original with no "official exam" claims, 20 sampled answers are correct, scoring works, any account or sync has a matching privacy policy.
Write one verdict line per app (출시 가능 / 불가 / 아직 없음).
```
