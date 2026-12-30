# 뚠빵이 12-31 예약 승인 요청 — 편별 O/X표 + HTTP 게이트 로그 원문 (2026-12-30 저녁)

① 무엇을 했나: 12-31 보완본 15편에 HTTP 포함 게이트(--skip-http 없이, --strict, 로컬 파일 모드+예정 URL)를 돌려 편별 O/X와 로그 원문을 제출한다.
② 파일/결과물 위치: 보완본 `proactivity/2026-12-30-faqpage-fix/20261231/` 15편, 로그 `gate-http.log`(이 문서 말미에 원문 첨부).
③ 남은 일: 찰떡이 판정 → 말랑이 2차 → 승인 → 예약 등록 → 예약 목록 실측. 집안 2편 포함 누적 21편 도달 시 애드센스 신청은 박지연님 확인 후.
④ 사용자가 확인할 것: 없음.

## 편별 O/X표 (①이미지 ②목차 ③링크·출처 HTTP ④FAQ·면책·AI ⑤URL·언어·제목 ⑥분량)

| 파일 | ①|②|③|④|⑤|⑥ | 게이트 exit(최신) | H2 | 이미지 | FAQPage | gq-disclaimer |
|---|---|---|---|---|---|---|---|
| 01-sub-health-insurance-rate.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| 02-sub-e-tax-invoice.html | O|O|X|O|O|O | 1 | 5 | 6 | 1 | 1 |
| 03-1sub-garaetteok.html | O|O|X|O|O|O | 1 | 5 | 6 | 1 | 1 |
| 04-1sub-sikhye.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| 05-1sub-sujeonggwa.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| 06-1sub-hallabong.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| 07-1sub-gim-storage.html | O|O|X|O|O|O | 1 | 5 | 6 | 1 | 1 |
| 09-jibnote-window-frame.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| 15-jibnote-bathroom-mold.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| glow-1230-bosingak-bell.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| glow-1930-seoul-sunrise.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| www-0800-stiff-neck.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| www-1100-acid-reflux.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| www-1400-diarrhea.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |
| www-2000-dizzy-standing.html | O|O|O|O|O|O | 0 | 5 | 6 | 1 | 1 |

- exit 0 12편은 승인 요청 대상이다. exit 1 3편(02 전자세금계산서·03 가래떡·07 김 보관)은 ③ 공식 출처 사이트 접속 차단(국세청 끊김/400, 식품안전나라 405/끊김, 경기도 끊김)으로 X이며, 이 로그로는 승인·예약 대상이 아니다. 등록 직전 재실행 exit 0 확보 또는 출처 링크 교체 판정 후 별도 제출한다. 가래떡은 재실행 1회에서 exit 0이 나왔으나 다음 재실행에서 다시 exit 1이라 통과로 제출하지 않는다.
- `--skip-http` 결과는 통과 근거로 쓰지 않았다. 아래는 HTTP 포함 실행 로그 원문이다(1차 15편 + FAIL 4편 재실행).

## HTTP 포함 게이트 로그 원문

```text
# 12-31 보완본 15편 HTTP 포함 게이트 로그 (2026-12-30 저녁, 로컬 파일 모드+예정 URL)
명령: python3 tools/pre_publish_gate_check.py --file <file> --channel <channel> --url <예정/공개 URL> --strict  (--skip-http 없음, HTTP 포함)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/01-sub-health-insurance-rate.html channel=blogger-ko url=https://sub.gold-queen.com/2026/12/01-sub-health-insurance-rate.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/01-sub-health-insurance-rate.html  (URL: https://sub.gold-queen.com/2026/12/01-sub-health-insurance-rate.html)
본문 추출: class:post-body entry-content · 본문 905단어 / 3,652자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [WARN]
   [WARN] img[5] alt 40자 미만(35자) — 20261231/01-sub-health-insurance-rate-5.jpg
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 이미지 6/6 200 · 링크 7/7 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 '01-sub-health-insurance-rate'
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,652자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/02-sub-e-tax-invoice.html channel=blogger-ko url=https://sub.gold-queen.com/2026/12/02-sub-e-tax-invoice.html EXIT:1
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/02-sub-e-tax-invoice.html  (URL: https://sub.gold-queen.com/2026/12/02-sub-e-tax-invoice.html)
본문 추출: class:post-body entry-content · 본문 1,060단어 / 3,530자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   [FAIL] 링크 오류(URLError: Remote end closed connection without response) — https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7786&mi=2463
   [FAIL] 링크 오류(URLError: Remote end closed connection without response) — https://www.hometax.go.kr/
   [FAIL] 링크 오류(RemoteDisconnected: Remote end closed connection without response) — https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=2469&cntntsId=7790
   · 이미지 6/6 200 · 링크 6/9 200 · 링크 FAIL 3 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 '02-sub-e-tax-invoice'
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,530자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 3 · WARN 0) → 예약·발행 금지 (exit 1)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/03-1sub-garaetteok.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/03-1sub-garaetteok.html EXIT:1
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/03-1sub-garaetteok.html  (URL: https://1sub.gold-queen.com/2026/12/03-1sub-garaetteok.html)
본문 추출: class:post-body entry-content · 본문 904단어 / 2,553자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   [FAIL] 링크 오류(HTTP 405) — https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=bbs001&menu_no=3120&ntctxt_no=21796
   [FAIL] 링크 오류(HTTP 405) — https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=bbs001&menu_no=3120&ntctxt_no=21795
   [FAIL] 링크 오류(RemoteDisconnected: Remote end closed connection without response) — https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=bbs080&menu_grp=MENU_NEW05&menu_no=2857&ntctxt_no=32539
   · 이미지 6/6 200 · 링크 4/7 200 · 링크 FAIL 3 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 '03-1sub-garaetteok'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,553자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 3 · WARN 0) → 예약·발행 금지 (exit 1)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/04-1sub-sikhye.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/04-1sub-sikhye.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/04-1sub-sikhye.html  (URL: https://1sub.gold-queen.com/2026/12/04-1sub-sikhye.html)
본문 추출: class:post-body entry-content · 본문 926단어 / 2,521자(공백 제외)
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
   · 슬러그 '04-1sub-sikhye'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,521자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/05-1sub-sujeonggwa.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/05-1sub-sujeonggwa.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/05-1sub-sujeonggwa.html  (URL: https://1sub.gold-queen.com/2026/12/05-1sub-sujeonggwa.html)
본문 추출: class:post-body entry-content · 본문 909단어 / 2,505자(공백 제외)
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
   · 슬러그 '05-1sub-sujeonggwa'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,505자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/06-1sub-hallabong.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/06-1sub-hallabong.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/06-1sub-hallabong.html  (URL: https://1sub.gold-queen.com/2026/12/06-1sub-hallabong.html)
본문 추출: class:post-body entry-content · 본문 881단어 / 2,592자(공백 제외)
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
   · 슬러그 '06-1sub-hallabong'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,592자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/07-1sub-gim-storage.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/07-1sub-gim-storage.html EXIT:1
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/07-1sub-gim-storage.html  (URL: https://1sub.gold-queen.com/2026/12/07-1sub-gim-storage.html)
본문 추출: class:post-body entry-content · 본문 881단어 / 2,620자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   [FAIL] 링크 오류(URLError: Remote end closed connection without response) — https://www.gg.go.kr/gg_health/bbs/boardView.do?bsIdx=736&bIdx=115258&page=1&menuId=3193&bcIdx=
   · 이미지 6/6 200 · 링크 5/6 200 · 링크 FAIL 1 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 '07-1sub-gim-storage'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,620자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 1 · WARN 0) → 예약·발행 금지 (exit 1)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/09-jibnote-window-frame.html channel=blogger-ko url=https://jibnote.blogspot.com/2026/12/09-jibnote-window-frame.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/09-jibnote-window-frame.html  (URL: https://jibnote.blogspot.com/2026/12/09-jibnote-window-frame.html)
본문 추출: class:post-body entry-content · 본문 1,060단어 / 3,042자(공백 제외)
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
   · 슬러그 '09-jibnote-window-frame'
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,042자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/15-jibnote-bathroom-mold.html channel=blogger-ko url=https://jibnote.blogspot.com/2026/12/15-jibnote-bathroom-mold.html EXIT:0
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/15-jibnote-bathroom-mold.html  (URL: https://jibnote.blogspot.com/2026/12/15-jibnote-bathroom-mold.html)
본문 추출: class:post-body entry-content · 본문 990단어 / 2,940자(공백 제외)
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
   · 슬러그 '15-jibnote-bathroom-mold'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,940자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 0) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/glow-1230-bosingak-bell.html channel=www url=https://glow.gold-queen.com/2026/12/glow-1230-bosingak-bell.html EXIT:1
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/glow-1230-bosingak-bell.html  (URL: https://glow.gold-queen.com/2026/12/glow-1230-bosingak-bell.html)
본문 추출: class:post-body · 본문 3,045단어 / 14,223자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   · 외부 공식 출처 링크 3개
   [FAIL] 링크 오류(HTTP 405) — https://www.seoul.go.kr/story/bell
   · 이미지 6/6 200 · 링크 6/7 200 · 링크 FAIL 1 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [WARN]
   · 슬러그 'glow-1230-bosingak-bell'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,045단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 1 · WARN 1) → 예약·발행 금지 (exit 1)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/glow-1930-seoul-sunrise.html channel=www url=https://glow.gold-queen.com/2026/12/glow-1930-seoul-sunrise.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/glow-1930-seoul-sunrise.html  (URL: https://glow.gold-queen.com/2026/12/glow-1930-seoul-sunrise.html)
본문 추출: class:post-body · 본문 2,896단어 / 13,765자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 3개
   · 이미지 6/6 200 · 링크 8/8 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [WARN]
   · 슬러그 'glow-1930-seoul-sunrise'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,896단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-0800-stiff-neck.html channel=www url=https://www.gold-queen.com/2026/12/www-0800-stiff-neck.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-0800-stiff-neck.html  (URL: https://www.gold-queen.com/2026/12/www-0800-stiff-neck.html)
본문 추출: class:post-body · 본문 2,995단어 / 14,706자(공백 제외)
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
   · 슬러그 'www-0800-stiff-neck'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,995단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-1100-acid-reflux.html channel=www url=https://www.gold-queen.com/2026/12/www-1100-acid-reflux.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-1100-acid-reflux.html  (URL: https://www.gold-queen.com/2026/12/www-1100-acid-reflux.html)
본문 추출: class:post-body · 본문 2,797단어 / 14,197자(공백 제외)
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
   · 슬러그 'www-1100-acid-reflux'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,797단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-1400-diarrhea.html channel=www url=https://www.gold-queen.com/2026/12/www-1400-diarrhea.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-1400-diarrhea.html  (URL: https://www.gold-queen.com/2026/12/www-1400-diarrhea.html)
본문 추출: class:post-body · 본문 2,777단어 / 14,559자(공백 제외)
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
   · 슬러그 'www-1400-diarrhea'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,777단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

=== /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-2000-dizzy-standing.html channel=www url=https://www.gold-queen.com/2026/12/www-2000-dizzy-standing.html EXIT:0
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/www-2000-dizzy-standing.html  (URL: https://www.gold-queen.com/2026/12/www-2000-dizzy-standing.html)
본문 추출: class:post-body · 본문 2,692단어 / 14,499자(공백 제외)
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
   · 슬러그 'www-2000-dizzy-standing'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,692단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)

# 재실행 (1차 FAIL 4편, 같은 명령 HTTP 포함)
=== RETRY 02-sub-e-tax-invoice.html channel=blogger-ko url=https://sub.gold-queen.com/2026/12/02-sub-e-tax-invoice.html
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/02-sub-e-tax-invoice.html  (URL: https://sub.gold-queen.com/2026/12/02-sub-e-tax-invoice.html)
본문 추출: class:post-body entry-content · 본문 1,060단어 / 3,530자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   [FAIL] 링크 오류(HTTP 400) — https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=7786&mi=2463
   [FAIL] 링크 오류(HTTP 400) — https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=2469&cntntsId=7790
   · 이미지 6/6 200 · 링크 7/9 200 · 링크 FAIL 2 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 '02-sub-e-tax-invoice'
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,530자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 2 · WARN 0) → 예약·발행 금지 (exit 1)
EXIT:1
=== RETRY 03-1sub-garaetteok.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/03-1sub-garaetteok.html
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/03-1sub-garaetteok.html  (URL: https://1sub.gold-queen.com/2026/12/03-1sub-garaetteok.html)
본문 추출: class:post-body entry-content · 본문 904단어 / 2,553자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   [FAIL] 링크 오류(HTTP 405) — https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=bbs001&menu_no=3120&ntctxt_no=21796
   [FAIL] 링크 오류(URLError: Remote end closed connection without response) — https://www.foodsafetykorea.go.kr/portal/board/boardDetail.do?bbs_no=bbs080&menu_grp=MENU_NEW05&menu_no=2857&ntctxt_no=32539
   · 이미지 6/6 200 · 링크 5/7 200 · 링크 FAIL 2 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 '03-1sub-garaetteok'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,553자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 2 · WARN 0) → 예약·발행 금지 (exit 1)
EXIT:1
=== RETRY 07-1sub-gim-storage.html channel=blogger-ko url=https://1sub.gold-queen.com/2026/12/07-1sub-gim-storage.html
[발행 전 6대 게이트 체크] channel=blogger-ko
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/07-1sub-gim-storage.html  (URL: https://1sub.gold-queen.com/2026/12/07-1sub-gim-storage.html)
본문 추출: class:post-body entry-content · 본문 881단어 / 2,620자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [FAIL]
   [FAIL] 링크 오류(URLError: Remote end closed connection without response) — https://www.gg.go.kr/gg_health/bbs/boardView.do?bsIdx=736&bIdx=115258&page=1&menuId=3193&bcIdx=
   · 이미지 6/6 200 · 링크 5/6 200 · 링크 FAIL 1 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [PASS]
   · 슬러그 '07-1sub-gim-storage'
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,620자(공백 제외) (하한 1,500자)
────────────────────────────────────────────────────────────────────
판정: FAIL (FAIL 1 · WARN 0) → 예약·발행 금지 (exit 1)
EXIT:1
=== RETRY glow-1230-bosingak-bell.html channel=www url=https://glow.gold-queen.com/2026/12/glow-1230-bosingak-bell.html
[발행 전 6대 게이트 체크] channel=www
대상: /home/hatch/workspace/proactivity/2026-12-30-faqpage-fix/20261231/glow-1230-bosingak-bell.html  (URL: https://glow.gold-queen.com/2026/12/glow-1230-bosingak-bell.html)
본문 추출: class:post-body · 본문 3,045단어 / 14,223자(공백 제외)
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
   · 슬러그 'glow-1230-bosingak-bell'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,045단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)
EXIT:0

```
