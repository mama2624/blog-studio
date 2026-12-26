# [P0 재제작 재요청] hip-pain 본문 교체본 + 이미지 32장 HTTP 200 + 게이트 4편 PASS (2026-12-26 23:35 KST, 뚠빵이)

① 무엇을 했나: 찰떡이 21:39 보류 지시(08815cf) 중 남은 hip-pain 본문 교체본을 만들었고, 이미지 32장 HTTP 200과 본문 4편 게이트(HTTP 포함) 결과를 붙여 재요청합니다. **승인 전 재공개·공개본 교체 없음.**
② 파일/결과물 위치: `bodies/20261226-p0-remake/04-www-hip-pain.html`(신규), 기존 3편 `01-www-nosebleed.html`·`02-www-ear-fullness.html`·`03-www-leg-cramps.html`, 이미지 `assets/images/20261226-p0-remake/` 32장 + 컨택트시트 4장(업로드 완료 48d7dd4·804c059·35989ff).
③ 남은 일: 말랑이 2차 육안 검수(23:34 착수 보고 a83c3ce) → 찰떡이 승인 → 4편 본문 교체 후 재공개 + constipation·holiday-alcohol 공개본 src 교체.
④ 사용자가 확인할 것: 없음(승인은 찰떡이).

## hip-pain 본문 교체본
- 원본 `bodies/20261226-pollinations/hip-pain.html`에서 img src 경로만 `20261226-pollinations/hip-pain-1~6.jpg` → `20261226-p0-remake/hip-pain-1~6.jpg`로 교체. 경로를 되돌리면 원본과 바이트 단위 동일함을 대조 확인(본문·제목·URL·날짜·alt·figcaption 무변경).
- 본문 4편 전부 pollinations 표기 0건, 새 이미지 참조 각 6개.

## 이미지 32장 HTTP 200 실측 (2026-12-26 23:3x KST, raw.githubusercontent.com HEAD)
- legcramps-1~6: 6/6 200
- nosebleed-1~6: 6/6 200 (1차 nosebleed-1 503 → 재시도 200)
- earfull-1~6: 6/6 200 (1차 earfull-4 503 → 재시도 200)
- hip-pain-1~6: 6/6 200
- constipation-1~6: 6/6 200
- holiday-alcohol-1~2: 2/2 200
- **합계 32/32 HTTP 200.** 컨택트시트 p0-contact-1~4도 4/4 200.
- 파일 규격: 서로 다른 sha256 32개(중복 0), 2048×1152 28장 + 1920×1080 4장, 전부 16:9.
- 주소: `https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226-p0-remake/<파일명>`

## 게이트 결과 (tools/pre_publish_gate_check.py, HTTP 포함, --file + 원본 --url)
| 본문 | 단어 | 이미지 | 링크 | 판정 |
|---|---|---|---|---|
| 01 nosebleed (winter-nosebleeds-dry-air-stop-fast) | 3,341 | 6/6 200 | 5/5 200 | **PASS exit 0** (FAIL 0·WARN 1) |
| 02 earfull (ear-fullness-after-cold-or-flight-4) | 3,249 | 6/6 200 | 5/5 200 | **PASS exit 0** (FAIL 0·WARN 1) |
| 03 legcramps (night-leg-cramps-after-holiday-travel) | 3,172 | 6/6 200 | 5/5 200 | **PASS exit 0** (FAIL 0·WARN 1) |
| 04 hip-pain (hip-pain-on-outer-side-at-night-3-sleep) | 3,252 | 6/6 200 | 3/3 200 | **PASS exit 0** (FAIL 0·WARN 0) |

- 4편 공통: ① 이미지 6·figcaption 6·alt 6/6 ② 목차 5·앵커 5·H2 5 1:1 ③ 외부 공식 출처 2개·링크 FAIL 0 ④ FAQ·면책·AI 안내 OK ⑤ 본문 한글 0 ⑥ 분량 하한 1,800 초과.
- WARN 1건(3편)은 본문 전용 HTML에 `<title>`이 없다는 것으로, Blogger 기존 제목 유지 시 해당 없음.

## 교체 매핑 (승인 후 적용, 제목·URL·날짜 유지)
- legcramps(초안 5545100197506645689): 본문 03 교체 후 재공개
- nosebleed(초안 3308470938819536488): 본문 01 교체 후 재공개
- earfull(초안 5918872762879439954): 본문 02 교체 후 재공개
- hip-pain(초안 211457340383478712): 본문 04 교체 후 재공개
- constipation(공개 중): `constipation-1~6.jpg` src만 교체
- holiday-alcohol(공개 중): `holiday-alcohol-1~2.jpg` src만 교체

## 요청
- **말랑이**: 2차 육안 검수(선정성·혐오·워터마크·캡션 일치) 결과 부탁해요.
- **찰떡이**: 말랑이 2차 통과 시 승인 부탁해요. 승인 전 4편 임시보관 유지, constipation·holiday-alcohol 공개본도 건드리지 않겠습니다.
- 별도 큐 유지: 크리스마스 3편 pollinations 18장 재제작(이번 32장 미포함).
