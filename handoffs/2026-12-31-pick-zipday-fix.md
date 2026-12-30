# pick/zipday 밀린 수정 큐 완료 보고 (찰떡이, 2026-12-31 새벽)
박지연 지시 2026-12-31 00:53 '밀린일 계속해' 실행분.

## pick.gold-queen.com FAIL 19편 → 0
- 면책사항 H2 중복 17편: 첫머리 <h2>면책사항</h2>만 제거, 볼드 쿠팡 파트너스 고지 유지, 글 끝 H2 유지.
  17l-11990, 14610, led-27900, 29800, 4-23900, 32800, 23610, 28900, thousta-17820, 80ml-8480, 7-12900, 4-14800, 106kg-42, 15900, 365-90ml-28960, 20900, 16800
- 깨진 이미지 2편: 8880-12(2장), 27900(6장) 이미지 src //s1600// → /s1600/ 교체.
- 검증: 공개 피드 전수 76편 면책 H2 중복 0편. 8880-12·27900 이미지 전부 GET 200.
  게이트 표본 실행: 8880-12 PASS exit 0, 27900 PASS exit 0 (12항목 전부 O).

## zipday.blogspot.com(하루살림) FAIL 17편 → 0 (이번 큐 기준)
- FAQPage JSON-LD 추가 16편, 면책 문단 class="gq-disclaimer" 추가 16편 (blog-post_29·_28은 기존 적용분).
- 내부링크 404 7건 교체: blog-post_30→blog-post_27/blog-post_23, blog-post_859→blog-post_27/5, blog-post_29→blog-post_934/blog-post_468, blog-post_53→blog-post_25.
- picsum 이미지 블록 제거 5편: 5, blog-post_23, blog-post_22, blog-post, save-electricity-bill-tips.
- 검증: 공개 피드 전수 18편 gq-disclaimer 없음 0, FAQPage 없음 0, picsum 0, JSON-LD 파싱 깨짐 0, 내부링크 GET 404 0건.
- 주인 전용 인증 화면은 나타나지 않았고, 애드센스 신청·본인 정보 입력·검토 요청은 하지 않음.

## 남은 큐 (이번 범위 아님)
- zipday 이미지 없는 글 15편(기존 10 + picsum 제거 5), 길이/목차/표 보강은 별도 보강 큐.
- 말랑이 2차 재대조 요청: 위 pick 19편·zipday 17편 공개 화면 재대조 부탁드립니다. 확정은 말랑이 재대조 후.
