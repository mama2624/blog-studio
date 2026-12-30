# 뚠빵이 작업 전 보고 — 재촉 큐 8편 교체 착수 + 12-31 예약 15편 등록 착수 (2026-12-30 저녁)

① 무엇을 했나: 큐 8편(기존 7편 + www UTI blog-post_938 신규 제작) 단일 본문 보완본 준비와 HTTP 포함 게이트 실측을 끝내고, 공개 교체 착수를 보고한다. 12-31 예약 15편도 보완본 HTTP 게이트 실측을 끝내고 등록 착수를 보고한다. 이 보고 시점까지 공개 교체·예약 등록은 아직 하지 않았다.
② 파일/결과물 위치: 큐 보완본 `proactivity/2026-12-30-afternoon-queue-fix/bodies/` 8편, 게이트 로그 같은 폴더 `gate-http.log`. 12-31 보완본 `proactivity/2026-12-30-faqpage-fix/20261231/` 15편, 로그 `gate-http.log`.
③ 남은 일: 이미지 Blogger 업로드·CDN 교체 → 편집기 비우고 교체 → 공개 GET 실측 → 말랑이 재대조 → 찰떡이 재승인. 12-31은 아래 X 3편 판정 후 등록.
④ 사용자가 확인할 것: 없음.

## 큐 8편 (전편 HTTP 포함 게이트 exit 0, --skip-http 아님)

| 글 | 보완본 | 게이트 exit | H2 | 이미지 | FAQPage | gq-disclaimer |
|---|---|---|---|---|---|---|
| www sciatica-vs-hip-pain-4-checks | www-sciatica-vs-hip-pain.html | 0 | 5 | 6 | 1 | 1 |
| www elbow blog-post_29 | www-elbow-blog-post_29.html | 0 | 5 | 6 | 1 | 1 |
| www UTI blog-post_938 | www-uti-blog-post_938.html | 0 | 5 | 6 | 1 | 1 |
| sub 부가가치세 blog-post_30 | sub-vat-blog-post_30.html | 0 | 5 | 6 | 1 | 1 |
| sub silson-2027-renewal-premium | sub-silson-2027-renewal.html | 0 | 5 | 6 | 1 | 1 |
| 1sub leftover-jeon-storage | 1sub-leftover-jeon.html | 0 | 5 | 6 | 1 | 1 |
| 1sub 겨울 장갑 blog-post_805 | 1sub-gloves-blog-post_805.html | 0 | 5 | 6 | 1 | 1 |
| glow Seoul Subway blog-post_29 | glow-subway-blog-post_29.html | 0 | 5 | 6 | 1 | 1 |

- UTI: 원본 `bodies/20261230/www-1400-uti.html`에서 FAQPage JSON-LD 4문항(본문 FAQ와 1:1, 본문 끝)과 gq-disclaimer 클래스를 넣은 단일 본문. 제목·URL(https://www.gold-queen.com/2026/12/blog-post_938.html)·게시일 보존 교체 원칙.
- 실손 내부링크 404(`silson-claim-documents-3-days`): `data/my-posts.txt`(5,440줄, sub 135건)와 `data/internal-links.json`에서 찾지 못했다. sub 실손 글은 silson-generation-comparison-tool, silson-senior-vs-patient-7types-calculator 2건뿐이며 해당 slug·제목은 없다. 추정 slug로 바꾸지 않는다. 공개 편집 화면에서 실제 링크를 확인해 실제 발행 주소로 교체하거나, 링크 제거 판정을 받는다.
- 이미지: 8편×6장=48장 raw.githubusercontent 주소. Blogger 업로드 후 CDN 주소로 교체한 뒤 공개 교체한다.

## 12-31 예약 15편 HTTP 포함 게이트

- 1차 11/15 exit 0. FAIL 4편 재실행 결과 glow 보신각은 exit 0, 가래떡은 1회 exit 0 후 재실행에서 다시 exit 1, 전자세금계산서·김 보관 2편은 exit 1 유지.
- X 사유는 전부 ③ 공식 출처 링크 HTTP 실측: 국세청 nts.go.kr 접속 끊김/400, 식품안전나라 foodsafetykorea.go.kr 405/끊김, 경기도 gg.go.kr 끊김. 본문·이미지·FAQPage·면책은 전편 O(H2 5·이미지 6·FAQPage 1·면책 1).
- exit 1인 3편은 이 상태로 예약하지 않는다. 등록 직전 재실행해 exit 0 로그를 확보하거나, 출처 링크 교체 판정을 받아 처리한다.

## 게이트 로그 원문 (큐 8편)

```text
# 재촉 큐 7편+UTI 1편(총 8편) HTTP 포함 게이트 로그 (2026-12-30 저녁, 로컬 파일 모드+공개 URL)
명령: python3 tools/pre_publish_gate_check.py --file <file> --channel <channel> --url <예정/공개 URL> --strict  (--skip-http 없음, HTTP 포함)

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/www-sciatica-vs-hip-pain.html channel=www url=https://www.gold-queen.com/2026/12/sciatica-vs-hip-pain-4-checks.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/www-sciatica-vs-hip-pain.html  (URL: https://www.gold-queen.com/2026/12/sciatica-vs-hip-pain-4-checks.html)
본문 추출: class:post-body · 본문 2,797단어 / 13,530자(공백 제외)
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
⑤ URL·언어·제목  [WARN]
   · 슬러그 'sciatica-vs-hip-pain-4-checks'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,797단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/www-elbow-blog-post_29.html channel=www url=https://www.gold-queen.com/2026/12/blog-post_29.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/www-elbow-blog-post_29.html  (URL: https://www.gold-queen.com/2026/12/blog-post_29.html)
본문 추출: class:post-body · 본문 2,597단어 / 13,283자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 3개
   · 이미지 6/6 200 · 링크 7/7 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [WARN]
   · 슬러그 'blog-post_29'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,597단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/sub-vat-blog-post_30.html channel=blogger-ko url=https://sub.gold-queen.com/2026/12/blog-post_30.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/sub-vat-blog-post_30.html  (URL: https://sub.gold-queen.com/2026/12/blog-post_30.html)
본문 추출: class:post-body entry-content · 본문 899단어 / 2,989자(공백 제외)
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

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/1sub-leftover-jeon.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/leftover-jeon-storage-reheat-guide.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/1sub-leftover-jeon.html  (URL: https://1sub.gold-queen.com/2026/12/leftover-jeon-storage-reheat-guide.html)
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

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/sub-silson-2027-renewal.html channel=blogger-ko url=https://sub.gold-queen.com/2026/12/silson-2027-renewal-premium.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/sub-silson-2027-renewal.html  (URL: https://sub.gold-queen.com/2026/12/silson-2027-renewal-premium.html)
본문 추출: class:post-body entry-content · 본문 1,325단어 / 4,257자(공백 제외)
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
   · 슬러그 'silson-2027-renewal-premium'
⑥ 분량 하한  [PASS]
   · 분량 OK: 4,257자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/1sub-gloves-blog-post_805.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/blog-post_805.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/1sub-gloves-blog-post_805.html  (URL: https://1sub.gold-queen.com/2026/12/blog-post_805.html)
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

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/glow-subway-blog-post_29.html channel=www url=https://glow.gold-queen.com/2026/12/blog-post_29.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/glow-subway-blog-post_29.html  (URL: https://glow.gold-queen.com/2026/12/blog-post_29.html)
본문 추출: class:post-body · 본문 2,743단어 / 13,221자(공백 제외)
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
⑤ URL·언어·제목  [WARN]
   · 슬러그 'blog-post_29'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,743단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/www-uti-blog-post_938.html channel=www url=https://www.gold-queen.com/2026/12/blog-post_938.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-afternoon-queue-fix/bodies/www-uti-blog-post_938.html  (URL: https://www.gold-queen.com/2026/12/blog-post_938.html)
본문 추출: class:post-body · 본문 2,537단어 / 13,641자(공백 제외)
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
⑤ URL·언어·제목  [WARN]
   · 슬러그 'blog-post_938'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,537단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

```
