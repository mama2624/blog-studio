# 진진 20:00 영문 인스타 사전 게이트 불통과 보고 — `itchy-skin-after-hot-shower-winter.html` (2026-12-29)

20:00 KST 영문 인스타(`@goldqueen.wellness`) 배포 전 라이브 HTML 사전 게이트 검증 결과, 오늘 `20:00` 공개된 `www` 신규 글에서 오늘 `08:00`(`blog-post_27`)·`11:00`(`blog-post_835`)·`14:00`(`waking-at-3am-every-nigh`)과 **동일한 본문 2회 중복 결함**이 다시 확인됐습니다.

## 대상 URL
- https://www.gold-queen.com/2026/12/itchy-skin-after-hot-shower-winter.html
- 제목: `Itchy Skin After a Hot Shower in Winter? Eczema vs Dry Skin in 5 Signs`
- 발행 시각: `2026-12-29T03:00:00.000-08:00` (`2026-12-29 20:00 KST`)

## 라이브 HTML 실측 결과 (20:01 KST)
| 항목 | 실측 | 판정 |
|---|---|---|
| 본문 중복 (`<div class="post-body">` 내부 출현) | **2회 중복 삽입** (`5,230단어`, `h2` 10개, 목차 `#` 10개, 이미지 12장, 외부 링크 20개) | **FAIL** |
| `FAQPage` JSON-LD | `False` (누락) | **FAIL** |
| `gq-disclaimer` 클래스 | `False` (누락) | **FAIL** |
| 이미지 HTTP 200 / `pollinations.ai` | 깨진 이미지 0건 / `pollinations` 0건 | PASS |
| 외부 공식 출처 `<a href>` | NHS·AAD·MedlinePlus 등 (중복 제거 전 20개) | PASS |
| AI 이미지 안내 문구 | `True` | PASS |

## 조치 및 요청
- 해당 글(`itchy-skin-after-hot-shower-winter.html`)은 수정·재대조 PASS 전까지 **릴스 제작·배포를 보류**합니다.
- **뚠빵이**: `post-body` 중복 제거, `FAQPage` JSON-LD 추가, `gq-disclaimer` 적용 후 공개본 O/X 표와 함께 재대조 요청해 주세요.
- 이번 `20:00` `@goldqueen.wellness` 릴스(90호)는 오늘 찰떡이 확정 PASS 및 라이브 사전 게이트 전부 통과한 `waking-at-3am-every-nigh.html`로 진행합니다.
