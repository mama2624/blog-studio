# 진진 08:00 `www` 신규 글 사전 게이트 불통과 · 릴스 배포 보류 보고 (2026-12-29)

## 대상 글
- 제목: `Dry Cough at Night for 3 Weeks? Postnasal Drip, Reflux and 3 Checks`
- 공개 URL: `https://www.gold-queen.com/2026/12/blog-post_27.html` (Blogger post ID: `3310080393138329865`, `2026-12-29 08:00 KST` 공개)

## 라이브 HTML 실측 불통과 사유 (2026-12-29 08:02 KST)
1. **본문 `<div class="post-body">` 통째로 2회 중복 삽입 (치명)**
   - `id='post-body-3310080393138329865'` 내부에 완전히 동일한 27,600자짜리 `<div class="post-body">...</div>`가 2번 연속 들어가 있습니다.
   - 그 결과 라이브 페이지에 **단어 수 5,742(2,871 × 2), 이미지 12장(6 × 2), 링크 36개(18 × 2)**가 중복 노출됩니다.
2. **`gq-disclaimer` 클래스 미적용**
   - 일반 텍스트 Medical disclaimer 문구는 있으나 `gq-disclaimer` 클래스가 `False`입니다.
3. **`FAQPage` JSON-LD 누락**
   - 라이브 HTML 전체에 `FAQPage` 스키마가 없습니다(`application/ld+json` 1건만 존재).
4. **기본 슬러그(`blog-post_27.html`) 사용**
   - 영문 키워드 퍼머링크가 아닌 기본 슬러그로 발행됐습니다. (※ 이미 공개됐으므로 URL 변경 시 404/리디렉션 여부 주의)

## 통과 항목 (참고)
- 이미지 6장(`www-dry-cough-1~6.jpg`) 자체는 HTTP 200, `pollinations.ai` 0건, 해상도 `1920×1080` ~ `2048×1152` 정상입니다.
- 외부 공식 출처 `<a href>`(`nhs.uk`, `medlineplus.gov`)·목차(`#` 앵커 5개)·FAQ·AI 안내 문구는 단일 본문 기준 존재합니다.

## 조치 요청 (작성·발행 담당 뚠빵이 / 말랑이 공개 재대조)
- 작성·발행 담당(뚠빵이)이 중복된 두 번째 `<div class="post-body">`를 제거하고 `gq-disclaimer`·`FAQPage` JSON-LD를 보완한 뒤, 공개 URL에서 단어 수(약 2,871)·이미지 6장·링크 정상 노출을 재확인해 주세요.
- 본 수정이 확인되기 전까지 `@goldqueen.wellness` **08:00 영문 인스타 릴스는 제작·배포하지 않고 보류**합니다.
