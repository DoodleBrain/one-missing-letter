# Play 스토어 제출 안내 (소유자용)

확인일 2026-12-25. ✔ = 웹 검색으로 확인(출처 아래), ? = 확인 못 함(제출 전 Play Console에서 확인).

## 먼저 알아야 할 것
**1주일 안에 정식 출시는 안 될 가능성이 큽니다.** 2023-11-13 이후 만든 개인 계정은 테스터 12명이 14일 연속 참여한 비공개 테스트 후에야 프로덕션을 신청할 수 있고 ✔, 그 뒤 심사가 더 있습니다 ?(기간). 1주일 안에 가능한 목표는 "비공개 테스트 시작"입니다.

## 순서
1. **개발자 계정**: play.google.com/console, 개인 계정, 등록비 US$25(1회) ?, 신원 확인 필요. Android 기기 확인을 요구할 수 있음 ?
2. **의견 버튼 결정**: 지금은 공개 GitHub 이슈로 가고 GitHub 계정이 필요합니다. 일반 테스터에게는 불편합니다. voc.js의 Web3Forms 키(KEY)를 넣을지 정하세요(넣으면 방침·설문 수정).
3. **웹 반영**: auto/store 내용을 검토해 main에 반영. 반영 전에는 개인정보처리방침 URL이 열리지 않습니다.
4. **패키징** (TWA): PWABuilder(pwabuilder.com)에 https://doodlebrain.github.io/one-missing-letter/ 입력 → Android 패키지. 또는 Bubblewrap CLI.
   - 패키지 이름 예: `io.github.doodlebrain.omletter` (출시 후 변경 불가)
   - 앱 이름 `Your Vocab: One Missing Letter`, 홈 화면 이름 `Missing Letter`
   - 대상 API 36 이상인지 확인 ✔
5. **서명 키**: 생성된 keystore 파일과 비밀번호를 직접 보관(2곳 백업). 저장소·채팅에 올리지 마세요. Play 앱 서명을 켜면 이 키는 업로드 키가 됩니다 ✔
6. **assetlinks.json**: 사이트 루트에 있어야 하므로 `doodlebrain.github.io` 저장소를 새로 만들어야 합니다.
   - 파일: `.well-known/assetlinks.json` (PWABuilder가 만들어 줌)
   - 저장소 루트에 빈 `.nojekyll` (없으면 점(.) 폴더가 배포 안 됨)
   - 지문: Play Console의 "앱 서명 키 인증서" SHA-256(필수)과 업로드 키 지문 ✔
   - 틀리면 앱 상단에 브라우저 주소창이 보입니다 ✔
7. **Play Console 입력**: listing-ko.md / listing-en.md, forms.md, 그래픽
   - 아이콘: 저장소의 `icon-maskable-512.png`
   - `graphics/feature-1024x500.png` ✔(규격), `screenshots/`(1080×1920) ✔(규격, 언어당 최대 8장)
8. **비공개 테스트**: 테스터 12명 이상(여유 있게 15명+)의 Google 계정을 모아 참여 링크 전달. 14일 동안 빠지지 않게 부탁 ✔
9. **프로덕션 신청**: 테스트에서 받은 의견과 고친 점을 적어 제출.

## 출처
- 테스트 요건: https://support.google.com/googleplay/android-developer/answer/14151465
- 등록정보: https://support.google.com/googleplay/android-developer/answer/9866151
- 대상 API: https://support.google.com/googleplay/android-developer/answer/11926878
- TWA·assetlinks: https://developer.chrome.com/docs/android/trusted-web-activity/android-for-web-devs

## 남은 위험
- 웹을 감싼 앱은 "최소 기능" 정책으로 거절될 수 있습니다 ?
- 단어·뜻은 원어민 검수 전입니다.
- 폴란드어 화면은 360px에서 탭 글자(Sentences/Grammar)가 겹칩니다(이번 변경 전부터).
