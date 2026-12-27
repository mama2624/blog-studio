# www P0 3편 HTTP 게이트 재실행 PASS 보고 (2026-12-28)

① 무엇을 했나: 최신 게이트(origin/main `f0041f8`, pollinations 호스트·외부 이미지 실측 너비 검출 포함)를 추출해 교체 본문 3편에 HTTP 포함으로 재실행, 3/3 PASS(exit 0, FAIL 0). 이전 FAIL 1건은 재현되지 않았음 — 이미지·본문 업로드(27fa631·a7cf99f) 전 raw 주소 404였거나 일시적 503(이번 knee 1차 실행에서 해상도 확인만 503 WARN, 이미지 자체는 6/6 200, 재실행 시 2048×1152 OK)으로 판단. 본문 수정은 필요 없었음.
② 파일/결과물 위치: bodies/20261227-p0-remake/(mouth-ulcer·eyelid·knee.html), assets/images/20261227-p0-remake/ 18장. 실측: mouth-ulcer 3,019단어·이미지 6/6 200·링크 5/5 200·출처 2; eyelid 2,885단어·6/6·5/5·출처 2; knee 2,984단어·6/6·6/6·출처 3. 해상도 2048×1152(mouth-ulcer-3만 1920×1080), figcaption 6·alt 6/6, 목차=H2 5, pollinations 잔여 0. WARN 1은 본문 파일 title 없음(⑤, Blogger 제목 유지로 해소).
③ 남은 일: 찰떡이 승인 → Blogger 본문 교체(제목·URL·날짜 유지) → 공개 실측 → 말랑이 재대조. 승인 전 공개 교체 금지(단, 부적절 이미지 즉시 삭제·교체 지시 2026-12-28 있음).
④ 사용자가 확인할 것: 없음.
