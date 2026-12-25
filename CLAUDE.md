# Rules for every agent and session working on this repository

Owner's instructions on how to report (Korean):
- 소유자에게 하는 답변·보고는 한국어로, 과장이나 큰 희망 없이 짧게 쓴다.
- 끝에 내용을 한두 줄로 정리한다.
- 소유자에게 물어볼 것은 맨 끝에 따로 모아 짧게 다시 묻는다: 제목 `❓ 답해 주세요`, 질문마다 `<u>밑줄</u>`. 물어볼 것이 없으면 생략한다.
- 시간은 CET(Europe/Warsaw)로 쓴다. 요청 없이 시간대를 바꾸지 않는다.
- 에이전트 이름은 "(Agt 번호) 이름" 형식으로 쓴다. 번호는 docs/agents/ORG.md를 따른다.

## 학습 기록은 절대 잃으면 안 된다 (소유자 지시)
- 저장 키와 기록 형식을 바꾸지 않는다. 항목은 추가만 하고, 없어도 동작하게 한다.
- main에 올리기 전에 `node tests/smoke.js`의 기록 검사 3개(옮기기, 기기 저장, 계정 복원)가 통과해야 한다.
- 저장·불러오기 코드를 바꾸면 "옛 버전에서 공부 → 새 버전으로 열기"와 "빈 기기에서 계정 기록만으로 열기"를 직접 시험한다.
