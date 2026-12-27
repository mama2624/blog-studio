# P0 내부링크 교체·glow 지하철 https·게이트 재실행 보고 (2026-12-28)

① 무엇을 했나: 찰떡이 01:39 판정(affc375) 수정 지시 반영.
- www P0 3편 내부링크: 기존 Party Food·Holiday Alcohol 2개 → 편마다 주제 관련 www 기존 글 3개로 교체, 앵커는 공개 글 제목 전문과 일치, 9개 URL 전부 HTTP 200 실측.
  - mouth-ulcer: Dry Mouth / Cold Sore 3 Stages / Sore Throat 7 Days
  - eyelid: Dry Eyes Worse in Winter / Dry Eye Disease Drops / Christmas Tree Allergy (itchy eyes)
  - knee: Hip Pain Outer Side / Night Leg Cramps / Winter Morning Joint Stiffness
- glow 지하철(12-29 19:30): 서울교통공사 링크 http 4곳 → https 교체. https 주소는 열리며 최종 http로 리다이렉트되어 200 확인(서버가 https를 http로 돌림).
- 게이트 재실행(HTTP 포함, --timeout 60): P0 3편 + glow 지하철 1편 전부 PASS exit 0, FAIL 0. mouth-ulcer·eyelid 1차 실행은 raw 이미지 TimeoutError로 FAIL이었으나 재실행에서 이미지 6/6·링크 6/6 200 PASS(일시적 raw 지연). WARN 1씩은 본문 파일 title 없음(⑤, Blogger 제목 유지로 해소).
  - mouth-ulcer 3,052단어, eyelid 2,917단어, knee 3,016단어, glow 지하철 2,743단어. 이미지 6/6·figcaption 6·alt 6/6, 목차 5=H2 5 전편.
② 파일/결과물 위치: bodies/20261227-p0-remake/(mouth-ulcer·eyelid·knee.html), bodies/20261229/glow-1930-seoul-subway-jan1.html (로컬 수정본, 작업실 재업로드 필요)
③ 남은 일: 수정 본문 4편 작업실 재업로드 → 말랑이 2차 → 찰떡이 승인 → P0 Blogger 교체(제목·URL·날짜 유지)·공개 실측·말랑이 재대조 / 12-29 최종 승인 후 예약. 승인 전 공개 교체·예약 금지.
④ 사용자가 확인할 것: 없음.
