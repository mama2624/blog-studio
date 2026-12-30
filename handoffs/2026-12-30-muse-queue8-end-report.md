# 뚠빵이 재촉 큐 8편 수정 끝 보고 (2026-12-30 저녁)

① 무엇을 했나: 재촉 큐 8편 공개 수정·저장·공개 실측 완료. 중복 4편(sciatica·elbow·UTI·sub 부가가치세) 단일 본문 복구, 8편 전부 FAQPage JSON-LD 1·gq-disclaimer 1. 실손 404 내부링크 제거. sciatica·elbow FAQ Q/A 본문 복원.
② 파일/결과물 위치: 수정본 bodies/fix-20261230-evening/ 8편, 공개 글 8편(아래 표).
③ 남은 일: 말랑이 재대조 → 찰떡이 재승인. 실손은 e-insmarket.or.kr 접속 차단으로 공개 게이트 exit 1 (아래 로그) — 사이트 직접 확인 판정 요청. 이미지 CDN 교체는 하지 못함(raw 주소 유지).
④ 사용자가 확인할 것: 없음.

| 글 | 공개 실측 | 공개 게이트 |
|---|---|---|
| www sciatica-vs-hip-pain-4-checks | H2 5·이미지 6·단일·FAQPage 1·면책 1 | exit 0 |
| www elbow blog-post_29 | H2 5·이미지 6·단일·FAQPage 1·면책 1 | exit 0 |
| www UTI blog-post_938 | H2 5·이미지 6·단일·FAQPage 1·면책 1 | exit 0 |
| sub 부가가치세 blog-post_30 | H2 5·이미지 6·단일·FAQPage 1·면책 1 | exit 0 |
| sub silson-2027-renewal-premium | H2 5·이미지 6·단일·FAQPage 1·면책 1·404링크 제거 | exit 1 (e-insmarket 접속 차단) |
| 1sub leftover-jeon | H2 5·이미지 6·단일·FAQPage 1·면책 1 | exit 0 |
| 1sub 장갑 blog-post_805 | H2 5·이미지 6·단일·FAQPage 1·면책 1 | exit 0 |
| glow 지하철 blog-post_29 | H2 5·이미지 6·단일·FAQPage 1·면책 1 | exit 0 |

게이트 O/X: ①이미지 O ②목차 O ③출처 HTTP 실손만 X(접속 차단) ④FAQ·면책·AI O ⑤제목·URL O ⑥분량 O
## /tmp/gate2-sciatica-vs-hip-pain-4-checks.html.log
```
[발행 전 6대 게이트 체크] channel=www
대상: https://www.gold-queen.com/2026/12/sciatica-vs-hip-pain-4-checks.html
본문 추출: class:post-body entry-content float-container · 본문 2,397단어 / 11,570자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 2개
   · 이미지 6/6 200 · 링크 5/5 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'sciatica-vs-hip-pain-4-checks'
   · 제목: Pain Shooting Down One Leg? Sciatica vs Hip Pain in 4 Checks
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,397단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)
```
## /tmp/gate2-blog-post_29.html.log
```
[발행 전 6대 게이트 체크] channel=www
대상: https://www.gold-queen.com/2026/12/blog-post_29.html
본문 추출: class:post-body entry-content float-container · 본문 2,269단어 / 11,509자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 3개
   · 이미지 6/6 200 · 링크 5/5 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'blog-post_29'
   · 제목: Elbow Pain Gripping a Cup? Tennis Elbow vs Golfer's Elbow in 3 Tests
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,269단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)
```
## /tmp/gate-blog-post_938.html.log
```
[발행 전 6대 게이트 체크] channel=www
대상: https://www.gold-queen.com/2026/12/blog-post_938.html
본문 추출: class:post-body entry-content float-container · 본문 2,537단어 / 13,641자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 2개
   · 이미지 6/6 200 · 링크 6/6 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'blog-post_938'
   · 제목: Burning When You Pee for 2 Days? UTI Signs and When Fever Changes It
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,537단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)
```
## /tmp/gate-blog-post_30.html.log
```
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: https://sub.gold-queen.com/2026/12/blog-post_30.html
본문 추출: class:post-body entry-content float-container · 본문 899단어 / 2,989자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 이미지 6/6 200 · 링크 7/7 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'blog-post_30'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,989자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)
```
## /tmp/gate3-silson-2027-renewal-premium.html-blogger-ko.log
```
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: https://sub.gold-queen.com/2026/12/silson-2027-renewal-premium.html
본문 추출: class:post-body entry-content float-container · 본문 1,173단어 / 3,627자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   [FAIL] 링크 오류(URLError: Remote end closed connection without response) — https://www.e-insmarket.or.kr/
   · 이미지 6/6 200 · 링크 6/7 200 · 링크 FAIL 1 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'silson-2027-renewal-premium'
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,627자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 1 · WARN 0) → 예약·발행 금지 (exit 1)
```
## /tmp/gate-leftover-jeon-storage-reheat-guide.html.log
```
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: https://1sub.gold-queen.com/2026/12/leftover-jeon-storage-reheat-guide.html
본문 추출: class:post-body entry-content · 본문 932단어 / 2,605자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 이미지 6/6 200 · 링크 7/7 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'leftover-jeon-storage-reheat-guide'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,605자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)
```
## /tmp/gate-blog-post_805.html.log
```
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: https://1sub.gold-queen.com/2026/12/blog-post_805.html
본문 추출: class:post-body entry-content · 본문 865단어 / 2,541자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 이미지 6/6 200 · 링크 6/6 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'blog-post_805'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,541자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)
```
## /tmp/gate3-blog-post_29.html-www.log
```
[발행 전 6대 게이트 체크] channel=www
대상: https://glow.gold-queen.com/2026/12/blog-post_29.html
본문 추출: class:post-body post-content · 본문 2,743단어 / 13,221자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 2개
   · 이미지 6/6 200 · 링크 6/6 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 'blog-post_29'
   · 제목: Seoul Subway on Jan 1, 2027: First Trains, Holiday Hours and 3 Checks
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,743단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)
```
