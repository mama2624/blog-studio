# ✅ www.gold-queen.com P0 3종 수정 — 크리 측 독립 읽기 전용 재점검 (2026-12-25 21:00 KST)

- 대상 보고: `repos/blog-studio/handoffs/2026-12-25-토리-www-p0-fix-done.md` (토리 `@toli56` 측, 커밋 `fa27ae9`)
- 방식: **읽기 전용(로그인·수정 없음)**. Blogger Atom 피드 110편 전수(JSON 50+50+10, 200), 이미지·외부 링크 HTTP 실측, Chrome 라이브 페이지 DOM 실측(7편).
- 실측 시각: 2026-12-25 20:59~21:07 KST
- **결론: P0 3종 모두 통과(PASS). 토리 측 보고 수치와 실제 라이브 일치, 잔여 이슈 0건.**

---

## 1. Blogger Atom 피드 전수 재스캔 — `//s\d+//` 0건 ✅

- 피드: `https://www.gold-queen.com/feeds/posts/default?alt=json&max-results=50&start-index=1/51/101`
- 전체 **110편**(`openSearch$totalResults`=110, 중복 ID 0) 본문(content) 전수 정규식 스캔:
  - `//s\d+//` 패턴: **0편 / 0건**
  - 확장 `//s\d+(-c)?[-/]` 패턴: **0편**
  - `src`/`href` 속성 중 스킴(https://) 뒤 이중 슬래시: **0건**
- 7편 42장 이미지의 현재 URL은 모두 `https://blogger.googleusercontent.com/img/b/…/s1600/…` 단일 슬래시.

## 2. 이중 슬래시 복구 대상 7편 42장 — 42/42 HTTP 200 · 라이브 naturalWidth 1600×900 ✅

| 글(키) | 글 ID | img 수 | HTTP 200 | 라이브 naturalWidth (Chrome DOM) |
|---|---|---:|---:|---|
| raynaud | 6738350219336953822 | 6 | 6/6 (image/jpeg) | 6/6 `1600×900`, complete |
| heartburn | 4318496116501616013 | 6 | 6/6 | 6/6 `1600×900`, complete |
| fever | 8298769465549351475 | 6 | 6/6 | 6/6 `1600×900`, complete |
| sleepmood | 8969926269256894694 | 6 | 6/6 | 6/6 `1600×900`, complete |
| coldsore | 6824269048244524037 | 6 | 6/6 | 6/6 `1600×900`, complete |
| norovirus | 757731045021325750 | 6 | 6/6 | 6/6 `1600×900`, complete |
| headache | 2289680582834332964 | 6 | 6/6 | 6/6 `1600×900`, complete |
| **합계** | | **42** | **42/42 200** | **42/42 1600×900 (naturalWidth>0)** |

- 이미지 src URL 42개 전부 GET(필요 시 HEAD) → 200, `Content-Type: image/jpeg`.
- 추가: `coldsore` 6장의 클릭 링크(`<a href>`)는 `/s1200/` 6개(수정 대상 아닌 기존 단일 슬래시). 이 6개도 HTTP 200 image/jpeg 확인 → **href 포함 고유 URL 48개 전부 200**.
- 라이브 표본: `raynaud` (`/2026/12/fingers-turning-white-in-cold-raynauds-triggers-when-to-get-checked.html`) → `article .post-body img` 6장 `naturalWidth 1600 / naturalHeight 900 / complete true`, 렌더 크기 810×455.6 확인, 본문 캡션 정상 표시.
- **증빙 캡처**: `browser/www_p0_recheck_raynaud.png` (2026-12-25 21:00 KST, 렌더된 `02-cold-walk.jpg` + 캡션 확인)

## 3. 목차 주입 `<figcaption>` 제거 5편 — 목차 내 0개 · 본문 캡션 6개 유지 · TOC↔H2 1:1 ✅

| 글(키) | 목차(`.gq-toc-box`/`.gq-toc-list`/`ol`) 내 figcaption | 본문 figcaption | TOC 링크 ↔ H2 id (순서·개수) | 링크 문구 = H2 문구 | 깨진 앵커 |
|---|---:|---:|---|---|---:|
| swollen | **0** | 6 (모두 이미지 바로 뒤) | 6/6 (`#s1`~`#s6` = `s1`~`s6`) | 6/6 일치 | 0 |
| tree | **0** | 6 | 7/7 (`#s1`~`#s7` = `s1`~`s7`) | 7/7 일치 | 0 |
| raynaud | **0** | 6 | 6/6 (`#triggers`, `#rewarm`, `#diary`, `#checked`, `#faq`, `#sources`) | 6/6 일치 | 0 |
| heartburn | **0** | 6 | 6/6 (`#sec1`~`#sec6`) | 6/6 일치 | 0 |
| fever | **0** | 6 | 6/6 (`#timing`, `#sec2`~`#sec6`) | 6/6 일치 | 0 |

- 피드 HTML 파싱(lxml/BeautifulSoup) 기준. 라이브 DOM에서도 raynaud·heartburn·fever `tocFc=0 / bodyFc=6` 확인.
- 본문 캡션 6개 모두 `<a><img></a>` 바로 뒤 `<figcaption>`으로 유지(목차 밖).

## 4. 404 링크 교체 7건(11곳) — 404 0건 ✅

교체 후 URL 실측(12편 외부 링크 고유 48개 전수):

| 글 | 교체 URL | 등장 | 직접 GET | web_fetch 확인 | 내용 대조 |
|---|---|---:|---|---|---|
| alcohol | https://www.nhs.uk/medicines/metronidazole/ | 1 | 200 | — | 페이지 내 음주 안내 문구 존재 ("stop drinking alcohol while using metronidazole") |
| alcohol | https://www.nhs.uk/medicines/ibuprofen-for-adults/ | 1 | 200 | — | "Food, drink and alcohol with ibuprofen" 섹션 존재 |
| tree | https://medlineplus.gov/hayfever.html | 1 | 200 | — | 제목 "Hay Fever \| Pollen \| Allergies \| MedlinePlus" |
| party | https://www.fsis.usda.gov/…/food-safety-basics/danger-zone-40f-140f | 4 | 403(봇차단) | **정상(본문 "Danger Zone (40°F - 140°F)")** | 일치 |
| fever | https://medlineplus.gov/lab-tests/flu-influenza-test/ | 2 | 200 | — | 제목 "Flu (Influenza) Test: MedlinePlus Medical Test" |
| sleepmood | https://www.cdc.gov/niosh/bulletin/2020/sleep.html | 1 | 403(봇차단) | **정상(본문 "Improve Sleep: Tips to Improve Your Sleep")** | 일치 |
| snow | https://www.heart.org/en/healthy-living/exercise-and-physical-activity/getting-active/how-to-stay-active-in-cold-weather | 1 | 403(봇차단) | **정상(본문 "How to Stay Active in Cold Weather")** | 일치 |

- **12편 외부 링크 전수**: 고유 URL **48개**(총 78회 등장) → 직접 GET **200 29개**(NHS 20·MedlinePlus 7·ACAAI 1·NIAA 1) + **403 19개**(CDC 15·FoodSafety.gov 1·FSIS 1·AHA 2, 모두 봇 차단) + **404 0개**.
- 403 19개 전부 `web_fetch`로 페이지 본문 열람 확인(19/19 정상, 404·삭제 없음). 대표 확인: CDC winter-weather/safety, heart-disease/about/heart-attack, covid/testing, rsv, flu/treatment, sleep/about, niosh sleep, norovirus/about·prevention, carbon-monoxide, blood-clots/travel, common-cold, mold-health, food-safety/prevention, food-safety 4-steps, FSIS danger-zone, AHA warning-signs·cold-weather.
- **기존 404 URL 7개**(`can-i-drink-alcohol-with-metronidazole`, `can-i-drink-alcohol-with-ibuprofen`, `allergicrhinitis.html`, `danger-zone-40-f-140-f`, `influenza-flu-test`, `sleep_hygiene.html`, `cold-weather-fitness`) → 피드 **전 110편에서 잔존 0건**.
- 앵커 텍스트는 교체 URL 맥락과 일치(위 표 내용 대조).

## 5. 변경 범위 확인 (피드 updated, KST)

- 12-25 20:47:58~20:51:43 KST에 updated 된 글 = **이번 대상 12편뿐** (토리 보고 저장 시각과 분 단위까지 일치).
- 그 외 12-25 변경: 14:23 EPI 1편(별건) + 예약 발행 신규 3편(08:00·14:00·20:00) = 이번 P0 수정과 무관. 나머지 98편 updated 12-24 이전 그대로.
- 12편 제목·공개 URL·발행일은 21:00 점검 시 정상 응답·피드 일치.

## 6. 참고·잔여

- 이번 재점검 범위(P0 3종)에서 **잔여 이슈 없음**.
- 범위 밖 기존 항목은 토리 보고 §5와 동일하게 남아 있음(이번 점검에서 재론하지 않음): `pollinations.ai` 37편, `snow`/`strep` 보강, `sleepmood`/`coldsore` 중복 텍스트 목차, 1,800단어 미만 6편, `strep` `/s600/`, `party` 기본 슬러그 `blog-post.html`, alcohol plain `<ol>` TOC·FAQ 표기 등.
- 외부 링크 중 리다이렉트 후 200인 기존 링크 4개(MedlinePlus raynaudsdisease→raynaudphenomenon, NHS how-to-get-to-sleep→live-well/sleep-and-tiredness, NHS diarrhoea-and-vomiting→symptoms, NHS headaches→symptoms/headaches) — 정상 200, 조치 불필요.

## 7. 증빙 파일

- `work/keuli-www-p0-recheck-1225/feed_p1.json`, `feed_p51.json`, `feed_p101.json` (Atom 피드 원본 스냅샷 110편)
- `work/keuli-www-p0-recheck-1225/all_posts.json` (파싱 110편), `img_per_post.json`, `img_unique_urls.json`, `img_http.json` (이미지 48 URL 상태)
- `work/keuli-www-p0-recheck-1225/toc_check.json` (5편 목차·앵커), `ext_links.json` (48 외부 링크), `link_status.json` (HTTP 상태)
- `browser/www_p0_recheck_raynaud.png` (라이브 렌더 증빙 캡처)
- 스크립트: `work/keuli-www-p0-recheck-1225/parse_feed.py`, `check_imgs.py`, `check_links.py`
