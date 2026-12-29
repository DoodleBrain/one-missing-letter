# 앱 구조

| 폴더·파일 | 내용 | 고치는 곳 |
|---|---|---|
| `index.html` | 메인 (언어 선택) | 직접 |
| `map/`, `sitemap.xml` | 전체 메뉴, 검색엔진용 목록 | `tools/sitemap.py` (직접 고치지 않음) |
| `polish/` | 폴란드어 | `index.html`, `data/`, `tools/` |
| `mock-test/` | 폴란드어 모의고사 (`polish/` 데이터를 읽음) | 직접 |
| `korean/` → `korean-for-*/` | 한국어 배우기 4종 | `korean/`에서 고치고 `build.py` |
| `italian/` → `italian-for-*/` | 이탈리아어 3종 | `italian/`에서 고치고 `build.py` |
| `lingua/` → `spanish-for-*/`, `greek-for-korean/`, `german-for-korean/` | 스페인어·그리스어·독일어 | `lingua/`에서 고치고 `build.py` |
| `hanja/` | 한자 1800자 | `template.html`, `build.py` |
| `privacy/` | 개인정보처리방침 | 직접 |
| `srs.js`, `voc.js`, `sw.js` | 공통: 복습·홈 버튼, 의견 버튼, 오프라인 | 직접 |
| `tests/smoke.js` | 자동 검사 | |

새 페이지를 만들면 `tools/sitemap.py`의 목록에 넣고 실행한다. 빠지면 검사가 실패한다.
