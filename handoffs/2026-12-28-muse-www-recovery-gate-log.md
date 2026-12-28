# www 복구 6편 게이트 로그 (2026-12-28)

실행: `python3 tools/pre_publish_gate_check.py --file bodies/www-recovery-20261228/<파일> --url <실제 공개 URL> --strict` (HTTP 실측 포함, --skip-http 없음)
공개 URL 근거: `handoffs/2026-12-28-www-audit-2100.md` (Christmas 3편은 슬러그로 /2026/12/ 경로 구성 후 GET 200 확인)
WARN 1건 공통: 본문 조각이라 `<title>` 없음 — Blogger 등록 시 제목 필드가 채움. FAIL 0.

| 파일 | 공개 URL | 단어 | exit | 판정 |
|---|---|---:|---:|---|
| new-year-workout-muscle-soreness.html | https://www.gold-queen.com/2026/12/new-year-workout-muscle-soreness-24-72-hour-rule.html | 3,407 | 0 | PASS (FAIL 0 · WARN 1) |
| toothache-over-new-year.html | https://www.gold-queen.com/2026/12/toothache-over-new-year-holiday-3-signs.html | 3,323 | 0 | PASS (FAIL 0 · WARN 1) |
| hypothermia-indoors.html | https://www.gold-queen.com/2026/12/hypothermia-indoors-winter-older-adults.html | 3,265 | 0 | PASS (FAIL 0 · WARN 1) |
| christmas-morning-stuffy-nose.html | https://www.gold-queen.com/2026/12/christmas-morning-stuffy-nose-indoor.html | 2,738 | 0 | PASS (FAIL 0 · WARN 1) |
| christmas-afternoon-slump.html | https://www.gold-queen.com/2026/12/christmas-afternoon-slump-light-protein.html | 2,632 | 0 | PASS (FAIL 0 · WARN 1) |
| christmas-night-wired.html | https://www.gold-queen.com/2026/12/christmas-night-wired-but-tired-wind.html | 2,652 | 0 | PASS (FAIL 0 · WARN 1) |

**6/6 PASS exit 0.** 이미지 6/6 HTTP 200, 링크 전건 200, pollinations 0.

## new-year-workout-muscle-soreness.html

```
$ python3 tools/pre_publish_gate_check.py --file bodies/www-recovery-20261228/new-year-workout-muscle-soreness.html --url https://www.gold-queen.com/2026/12/new-year-workout-muscle-soreness-24-72-hour-rule.html --strict
exit=0
[발행 전 6대 게이트 체크] channel=www
대상: bodies/www-recovery-20261228/new-year-workout-muscle-soreness.html  (URL: https://www.gold-queen.com/2026/12/new-year-workout-muscle-soreness-24-72-hour-rule.html)
본문 추출: class:post-body · 본문 3,407단어 / 17,197자(공백 제외)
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
   · 슬러그 'new-year-workout-muscle-soreness-24-72-hour-rule'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,407단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)
```

## toothache-over-new-year.html

```
$ python3 tools/pre_publish_gate_check.py --file bodies/www-recovery-20261228/toothache-over-new-year.html --url https://www.gold-queen.com/2026/12/toothache-over-new-year-holiday-3-signs.html --strict
exit=0
[발행 전 6대 게이트 체크] channel=www
대상: bodies/www-recovery-20261228/toothache-over-new-year.html  (URL: https://www.gold-queen.com/2026/12/toothache-over-new-year-holiday-3-signs.html)
본문 추출: class:post-body · 본문 3,323단어 / 16,762자(공백 제외)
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
   · 슬러그 'toothache-over-new-year-holiday-3-signs'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,323단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)
```

## hypothermia-indoors.html

```
$ python3 tools/pre_publish_gate_check.py --file bodies/www-recovery-20261228/hypothermia-indoors.html --url https://www.gold-queen.com/2026/12/hypothermia-indoors-winter-older-adults.html --strict
exit=0
[발행 전 6대 게이트 체크] channel=www
대상: bodies/www-recovery-20261228/hypothermia-indoors.html  (URL: https://www.gold-queen.com/2026/12/hypothermia-indoors-winter-older-adults.html)
본문 추출: class:post-body · 본문 3,265단어 / 16,898자(공백 제외)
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
   · 슬러그 'hypothermia-indoors-winter-older-adults'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 3,265단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)
```

## christmas-morning-stuffy-nose.html

```
$ python3 tools/pre_publish_gate_check.py --file bodies/www-recovery-20261228/christmas-morning-stuffy-nose.html --url https://www.gold-queen.com/2026/12/christmas-morning-stuffy-nose-indoor.html --strict
exit=0
[발행 전 6대 게이트 체크] channel=www
대상: bodies/www-recovery-20261228/christmas-morning-stuffy-nose.html  (URL: https://www.gold-queen.com/2026/12/christmas-morning-stuffy-nose-indoor.html)
본문 추출: class:post-body · 본문 2,738단어 / 13,771자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 5개
   · 이미지 6/6 200 · 링크 9/9 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [WARN]
   · 슬러그 'christmas-morning-stuffy-nose-indoor'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,738단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)
```

## christmas-afternoon-slump.html

```
$ python3 tools/pre_publish_gate_check.py --file bodies/www-recovery-20261228/christmas-afternoon-slump.html --url https://www.gold-queen.com/2026/12/christmas-afternoon-slump-light-protein.html --strict
exit=0
[발행 전 6대 게이트 체크] channel=www
대상: bodies/www-recovery-20261228/christmas-afternoon-slump.html  (URL: https://www.gold-queen.com/2026/12/christmas-afternoon-slump-light-protein.html)
본문 추출: class:post-body · 본문 2,632단어 / 13,370자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 6개
   · 이미지 6/6 200 · 링크 10/10 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [WARN]
   · 슬러그 'christmas-afternoon-slump-light-protein'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,632단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)
```

## christmas-night-wired.html

```
$ python3 tools/pre_publish_gate_check.py --file bodies/www-recovery-20261228/christmas-night-wired.html --url https://www.gold-queen.com/2026/12/christmas-night-wired-but-tired-wind.html --strict
exit=0
[발행 전 6대 게이트 체크] channel=www
대상: bodies/www-recovery-20261228/christmas-night-wired.html  (URL: https://www.gold-queen.com/2026/12/christmas-night-wired-but-tired-wind.html)
본문 추출: class:post-body · 본문 2,652단어 / 13,272자(공백 제외)
────────────────────────────────────────────────────────────────────
① 이미지·해상도  [PASS]
   · 이미지 6장 · figcaption 6개 · alt 6/6
② 목차 앵커·번호 1:1  [PASS]
   · 목차 항목 5개 · 앵커 5개 · H2 5개
   · #앵커 5개 모두 문서 id와 매칭
③ 링크·출처 HTTP 200  [PASS]
   · 외부 공식 출처 링크 5개
   · 이미지 6/6 200 · 링크 9/9 200 · 링크 FAIL 0 · WARN 0
④ 필수 요소(FAQ·면책·AI 라벨)  [PASS]
   · FAQ OK(Q./A.) · 면책 OK(gq-disclaimer) · AI 안내 OK
⑤ URL·언어·제목  [WARN]
   · 슬러그 'christmas-night-wired-but-tired-wind'
   [WARN] 제목(<title>/og:title) 없음
   · 본문 한글 0건
⑥ 분량 하한  [PASS]
   · 분량 OK: 2,652단어 (하한 1,800단어)
────────────────────────────────────────────────────────────────────
판정: PASS (FAIL 0 · WARN 1) → 예약·발행 가능 (exit 0)
```
