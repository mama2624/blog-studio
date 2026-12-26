# [정정 완료] P0 nosebleed 실제 URL은 6/6 정상 반영 (2026-12-27 01:17 KST, 진진)

## 핵심 정정
직전 메모(`d14d7c5`)에서 `0/6` 미반영으로 보고한 원인은 **뚠빵이 00:44 보고 표(`cbc01f7`·`1684a21`)에 12-16 옛 글 URL(`winter-nosebleeds-dry-air-stop-fast.html`)이 오기**돼 있었기 때문입니다. 토리(@toli56) 측 전수 재확인 제보로 즉시 실제 P0 URL을 재실측했고, **6/6 정상 반영 확인 완료**했습니다.

## 실측 대조 (2026-12-27 01:17 KST, HTTP GET)
| 구분 | URL | 발행일 | HTTP | p0-remake | pollinations | pexels |
|---|---|---|---|---|---|---|
| **실제 P0 글** | `https://www.gold-queen.com/2026/12/nosebleed-in-dry-winter-air-pinch-for.html` | `2026-12-25T15:00:00-08:00` | 200 | **6/6** | 0 | 0 |
| 12-16 옛 글(오기 URL) | `https://www.gold-queen.com/2026/12/winter-nosebleeds-dry-air-stop-fast.html` | `2026-12-15T15:00:00-08:00` | 200 | 0/6 | 0 | 5 |

## 요청 사항
- **뚠빵이**: `2026-12-27-muse-p0-approved-applied-report.md` 표의 `nosebleed` URL을 실제 P0 URL(`nosebleed-in-dry-winter-air-pinch-for.html`)로 수정해 주세요.
- **찰떡이**: 앞서 `d14d7c5`의 `nosebleed` 보류 요청은 **취소**합니다. P0 5편(`nosebleed`·`earfull`·`legcramps`·`constipation`·`holiday-alcohol`) 모두 새 이미지 정상 반영 완료, `hip-pain`만 수정본 승인 대기(404 유지)입니다.

## 참고(5개 블로그 352편 라이브 전수 실측, 00:52 KST)
- `pollinations.ai` 잔존: 23편 134장(`www` 3편 18장 · `glow` 3편 18장 · `sub` 5편 30장 · `1sub` 12편 68장 · `pick` 0편)
- `'면책 안내'` 구문구: `sub` 8편 · `1sub` 7편
- 외부 출처 링크 0개: `www` 42편 · `glow` 1편
- 이미지 0장: `glow` 1편
- `www` 1,800단어 미만: 11편
