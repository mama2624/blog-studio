# [중단 보고] 진진 — www + glow 116편 전수 수정 (크레딧 소진으로 중단)

- **작성자**: 진진 (박지연 님 비서)
- **중단 시각**: 2026-12-22 03:05 KST경
- **사유**: 브라우저 툴 호출이 `energy_exhausted` — "Not sent: usage credits are used up." 로 차단됨. (셸 등 로컬 작업은 정상)
- **반영 완료**: 1편
  - `glow.gold-queen.com/2026/12/seoul-christmas-lights-after-dark-4.html` (pid 1038855599118617899) — Blogger 저장 완료("변경사항이 저장되었습니다."), 공개 페이지에서 `gq-toc-list` TOC·`1. At a Glance` 번호 소제목·FAQ `Q.`·`gq-disclaimer`·`AI image disclosure` 확인.
- **미반영**: glow 17편(공개), www 공개 91편, 예약글 6편, www 최우선 7편(뚠빵이 충돌 방지로 보류), www 사이드바 한글 소개글 영문 수정.
- **진행 중이던 편**: `glow` ondol 편(pid 4993859768357820639) — 편집기만 열었고 본문 변경은 전송되지 않음(원문 유지).

## 변환·검수 산출물 (재개용, 전부 `/workspace/tmp/fix1222`에 보존)
- 최종 변환본 116편: `new2/{pid}.html` — 자체검수 `verify.py new2` 신규 결함 0건(수정 전: h2_num 112, faq_qa 105, no_toc 96, no_ai_notice 72, table_wrap 70, empty_alt 37, hashtags 20, no_internal_link 19, no_faq 4, no_disclaimer 1 → 수정 후 전부 0).
- HTTP 점검: `httpcheck.json` — 404 전부 교체, 잔여 비200은 봇 차단 403(CDC·Mayo 등)·429·pubmed 203(정상 취급)·타임아웃 3(hanwharesort·kobus·shinsegae)뿐.
- 반영 대상 목록: `tasks.json` (109편 = glow 18 + www 91; www 최우선 7편 제외), `progress.json`(done 목록·재개 지점), `b64/{pid}.txt`(gzip+base64), `get.py <idx>`(URL·payload 출력).

## 재개 방법 (검증된 반영 절차)
1. `python3 tmp/fix1222/get.py 1`로 URL·b64 확인.
2. `browser_navigate`로 편집기 열기: glow는 `https://www.blogger.com/u/1/blog/post/edit/3944508826862153941/{pid}` (계정 mama062624@gmail.com — `?authuser=mama062624@gmail.com` 필요), www는 `https://www.blogger.com/u/0/blog/post/edit/176215770203794519/{pid}` (mama2624@gmail.com).
3. `browser_evaluate`로 base64→gzip 해제 후 `document.querySelector('.CodeMirror').CodeMirror.setValue(txt)` (일반 문자열 인자 차단 없음, fetch는 차단됨).
4. `browser_click`으로 "업데이트" 버튼 클릭 → "변경사항이 저장되었습니다." 확인.
5. 공개 URL을 `curl -sL`로 받아 `gq-toc-list`·`gq-disclaimer` 포함 확인.

## 남은 작업 순서
1. glow 17편(공개) → 2. www 공개 91편 → 3. 예약글 6편(www, 예약 시각 절대 불변) 및 glow 예약글 확인 → 4. www 신규 3편·기존 4건 공개 HTML 재검사(뚠빵이 작업과 중복 시 빠진 부분만 보완) → 5. www 사이드바 한글 소개글 영문 수정 → 6. 모바일 390px 공개 화면 11개 항목 재확인·전/후 건수 끝 보고.
