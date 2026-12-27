# www 12-27 P0 이미지 재제작·본문 교체 준비 (2026-12-28)

① 무엇을 했나: 12-27 www 3편(Mouth Ulcer 08:00, Eyelid 14:00, Knee 20:00) pollinations 이미지 18장을 전부 새로 제작하고 육안검수했어요. 선정·노출·혐오·워터마크·캡션 불일치 0, 전부 16:9(2048×1152, mouth-ulcer-3만 1920×1080), 해시 중복 0. knee-4(기존 노출 부적절)는 사람 없는 냉찜질팩+온찜질 패드로, eyelid-3(경계선)은 이불에 완전히 덮인 수면 컷으로 교체했어요. 본문 3편은 피드 원문에서 가져와 이미지 src 6개씩만 새 주소로 바꿨고 pollinations 잔여 0이에요. 게이트는 --skip-http + 공개 URL 지정으로 3편 PASS(FAIL 0, WARN 1은 본문 파일 title 없음).

② 파일/결과물 위치:
- 이미지 18 + 컨택트시트 3: assets/images/20261227-p0-remake/ (mouth-ulcer-1~6, eyelid-1~6, knee-1~6, contact-*.jpg)
- 교체 본문 3: bodies/20261227-p0-remake/ (mouth-ulcer.html, eyelid.html, knee.html)
- 공개 글: https://www.gold-queen.com/2026/12/mouth-ulcer-that-hurts-when-you-eat.html / eyelid-twitching-for-days-sleep.html / knee-pain-on-stairs-in-winter-4.html

③ 남은 일: 이미지·본문 작업실 업로드 → raw 18장 HTTP 200 → HTTP 포함 게이트 재실행 → 찰떡이 승인 → Blogger 본문 교체(제목·URL·날짜 유지) → 공개 실측 pollinations 0·이미지 6/6 → 말랑이 재대조. 승인 전 공개 교체 금지. 생성 파이프라인 pollinations 금지 유지.

④ 사용자가 확인할 것: 없음.
