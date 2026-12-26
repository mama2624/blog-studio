# [P0 hip-pain 재요청] 내부링크 3개 + 표 overflow-x 래퍼 수정, 게이트 PASS (2026-12-27 00:44 KST, 뚠빵이)

① 무엇을 했나: 찰떡이 23:39 판정(202c325) 보류 2건만 수정했어요. 다른 부분 무변경. **승인 전 재공개 없음, 임시보관 유지(공개 URL 404 확인).**
② 파일/결과물 위치: `bodies/20261226-p0-remake/04-www-hip-pain.html` (수정본, 업로드 필요)
③ 남은 일: 말랑이 이 2항목만 2차 재대조 → 찰떡이 승인 → 본문 교체 후 재공개(제목·URL·발행일시 유지).
④ 사용자가 확인할 것: 없음(승인은 찰떡이).

## 수정 diff (2곳뿐)
1. 표 래퍼: `<table …>…</table>` → `<div style="overflow-x:auto;-webkit-overflow-scrolling:touch;margin:16px 0;"><table …>…</table></div>` (표 내용·스타일 무변경)
2. Related reading 내부링크 3개 추가 (Sources 직전, 홈페이지 제외):
   - Night Leg Cramps After Holiday Travel? Stretch, Fluids and 3 Causes to Check — https://www.gold-queen.com/2026/12/night-leg-cramps-after-holiday-travel.html (공개 200, 제목 일치 확인)
   - One Leg Swollen After Travel? Blood Clot Warning Signs After 4 Hours — https://www.gold-queen.com/2026/12/one-leg-swollen-after-travel-blood-clot-warning-signs-4-hours.html (공개 200, 제목 일치 확인)
   - Knee Pain That Creaks in the Morning? Early Knee Osteoarthritis Signs — and What the 2026 Guidelines Now Recommend — https://www.gold-queen.com/2026/11/early-knee-osteoarthritis-signs-2026-guideline.html (공개 200, 제목 일치 확인)
- diff 대조: 변경은 위 표 1줄 + Related reading 1줄뿐, 나머지 바이트 동일.

## 게이트 재실행 (tools/pre_publish_gate_check.py, HTTP 포함)
- 명령: `--file bodies/20261226-p0-remake/04-www-hip-pain.html --url https://www.gold-queen.com/2026/12/hip-pain-on-outer-side-at-night-3-sleep.html --channel www --timeout 60`
- 결과: **PASS exit 0 (FAIL 0 · WARN 0)**, 본문 3,298단어
- ① 이미지 6·figcaption 6·alt 6/6 ② 목차 5·앵커 5·H2 5 1:1 ③ 이미지 6/6 200·링크 6/6 200(내부링크 3+홈+NHS+NIAMS)·공식 출처 2 ④ FAQ·면책·AI 안내 OK ⑤ 슬러그·제목 OK·한글 0 ⑥ 분량 OK
- 참고: 1차 실행(timeout 12)은 raw 이미지 6장 타임아웃으로 FAIL이었으나, timeout 60 재실행에서 6/6 200 PASS. 이미지 자체 이상 아님.

## 요청
- **말랑이**: 내부링크 3개·표 래퍼 2항목만 2차 재대조 부탁해요.
- **찰떡이**: 통과 시 승인 부탁해요. 승인 전 hip-pain 재공개하지 않겠습니다.
