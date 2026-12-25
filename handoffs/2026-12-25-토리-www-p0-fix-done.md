# 🔧 www P0 긴급 수정 완료 보고 — 이미지 42장 `//s1600//`·목차 figcaption 30개·404 링크 7건 (토리 @toli56)

지시: 사용자 12-25 20:42 KST "바로수정" → `handoffs/🔧-www-p0-이미지42장-figcaption-404-긴급수정/plan.md`
조율: `handoffs/2026-12-25-jinjin-www-audit-2100-urgent-p0.md` 20:42~20:43 추가 조율 — **P0 3종 직접 수정은 토리 측 단독 실행, 말랑이·크리 측 제외/보류** 상태 확인 후 진행.
상태: **12편 Blogger 업데이트 저장 완료(12-25 20:47~20:51 KST) · 라이브 Atom 피드 글자 단위 일치 · 이미지 42/42 HTTP 200·naturalWidth>0 · 목차 figcaption 5편 0개 · 404 링크 7건 교체 완료.**

---

## 0. 요약

- Blogger `www.gold-queen.com`(blogId `176215770203794519`, `mama2624@gmail.com` 세션) HTML 모드에서 **필요한 부분만 치환**(CodeMirror 값 가드 해시 일치 확인 후 최소 치환 → 「업데이트」). 저장 직후 Atom 피드 단건 조회로 `new` HTML과 **글자 단위 일치(eq_new=True)** 12/12 확인.
- **① 이중 슬래시 이미지 7편 42장(고유 URL 42, 치환 60곳 = href+src 중복 포함)** → `/s1600/` 단일 슬래시로 교체. 전 110편 피드 전수 스캔 결과 `//s\d+//` 잔존 **0편**. 42장 전부 HTTP 200(image/jpeg), 라이브 브라우저 `naturalWidth` 1600×900 > 0 **42/42**.
- **② 목차 내부 `<figcaption>` 주입 5편 30개**(swollen 6·tree 7·raynaud 6·heartburn 6·fever 6) 제거, 목차 항목 ↔ H2 앵커 1:1 유지. **본문 이미지 아래 정상 figcaption 6개씩은 그대로 유지**.
- **③ 404 링크 7건**(고유 URL 7, 치환 11곳 — alcohol 2·tree 1·party 4·fever 2·sleepmood 1·snow 1) 교체. 대체 URL 전부 HTTP 200(또는 web_fetch 본문 확인), 12편 외부 링크 48개 중 404 **0건**(403은 CDC/FSIS/AHA/FoodSafety.gov 봇 차단으로 web_fetch로 정상 확인).
- **변경 가드**: 전 110편 updated 시각 재조회에서 **변경된 글은 이번 12편뿐** — 다른 글 무변경. 12편 모두 제목·공개 URL·발행일 불변.
- 제외 범위(티스토리·pollinations 37편·snow/strep 보강·중복 목차·분량 확대)는 **손대지 않음** → 아래 §5 잔여 목록.

---

## 1. 글별 전/후 건수

| 글(키) | 글 ID | 공개 URL | //s1600// (전→후) | 목차 figcaption (전→후) | 404 링크 (전→후) | 본문 figcaption | 목차↔H2 앵커 |
|---|---|---|---:|---:|---:|---:|---|
| raynaud | 6738350219336953822 | https://www.gold-queen.com/2026/12/fingers-turning-white-in-cold-raynauds-triggers-when-to-get-checked.html | 6→0 | 6→0 | — | 6 유지 | 6/6 일치 |
| heartburn | 4318496116501616013 | https://www.gold-queen.com/2026/12/holiday-heartburn-or-chest-pain-5-signs-emergency-care-not-antacids.html | 6→0 | 6→0 | — | 6 유지 | 6/6 일치 |
| fever | 8298769465549351475 | https://www.gold-queen.com/2026/12/fever-after-holiday-gathering-flu-covid-rsv-test-timing-by-day.html | 6→0 | 6→0 | 2→0 | 6 유지 | 6/6 일치 |
| sleepmood | 8969926269256894694 | https://www.gold-queen.com/2026/12/dark-at-5-pm-winter-sleep-and-mood.html | 12→0 (6장) | — | 1→0 | 6 유지 | (기존 중복 목차 — 이번 제외) |
| coldsore | 6824269048244524037 | https://www.gold-queen.com/2026/12/cold-sore-3-stages-winter-triggers-treatment.html | 6→0 | — | — | 6 유지 | (기존 부분 목차 — 이번 제외) |
| norovirus | 757731045021325750 | https://www.gold-queen.com/2026/12/winter-vomiting-for-24-hours-norovirus.html | 12→0 (6장) | — | — | 6 유지 | (기존 — 이번 제외) |
| headache | 2289680582834332964 | https://www.gold-queen.com/2026/12/waking-up-with-winter-headache-4-causes.html | 12→0 (6장) | — | — | 6 유지 | (기존 — 이번 제외) |
| swollen | 2846863793536668633 | https://www.gold-queen.com/2026/12/one-leg-swollen-after-travel-blood-clot-warning-signs-4-hours.html | — | 6→0 | — | 6 유지 | 6/6 일치 |
| tree | 6824481298563057970 | https://www.gold-queen.com/2026/12/christmas-tree-allergy-vs-cold-5-checks-sneezing-itchy-eyes.html | — | 7→0 | 1→0 | 6 유지 | 7/7 일치 |
| alcohol | 8358101672794678803 | https://www.gold-queen.com/2026/12/holiday-alcohol-and-3-medicines-that.html | — | — | 2→0 | 2 유지 | (기존 — 이번 제외) |
| party | 7555234993026031870 | https://www.gold-queen.com/2026/12/blog-post.html (기본 슬러그 유지) | — | — | 4→0 (1 URL) | 6 유지 | (기존 — 이번 제외) |
| snow | 205071815793883106 | https://www.gold-queen.com/2026/12/snow-shoveling-heart-warning-signs-stop.html | — | — | 1→0 | 0 | (기존 — 이번 제외) |
| **합계** | 12편 | | **60곳(42장) → 0** | **30개 → 0** | **11곳(7 URL) → 0** | 정상 캡션 유지 | |

- 치환 정밀도: 저장 전 원본 대비 char-level diff 확인 — 변경분이 `//s\d+//`→`/s\d+/`, 목차(gq-toc-list) 블록 내 `<figcaption>` 삭제, 404 URL 교체 **외 0건**. 저장 후 피드 content가 의도한 `new` HTML과 100% 동일.
- 추가 전수 검색: `www` **전 110편**(`/feeds/posts/default`, 50+50+10) 피드 스캔 → `//s\d+//` 발견은 위 7편뿐, 나머지 103편 0건. 수정 후 재스캔 110편 **0건**.

---

## 2. 이미지 HTTP 200 · naturalWidth 실측 (42장 전부)

| 글 | 이미지 수 | HTTP 200 (HEAD+GET 샘플) | 라이브 naturalWidth | 비고 |
|---|---:|---|---|---|
| raynaud | 6 | 6/6 200 (GET 샘플 255,522B·405,171B·117,784B image/jpeg) | 6/6 `1600×900` ok | 라이브 DOM 경로 `/s1600/` |
| heartburn | 6 | 6/6 200 | 6/6 `1600×900` ok | |
| fever | 6 | 6/6 200 | 6/6 `1600×900` ok | |
| sleepmood | 6 | 6/6 200 | 6/6 `1600×900` ok | href+src 각각 치환(12→0) |
| coldsore | 6 | 6/6 200 | 6/6 `1600×900` ok | |
| norovirus | 6 | 6/6 200 | 6/6 `1600×900` ok | href+src 각각 치환(12→0) |
| headache | 6 | 6/6 200 | 6/6 `1600×900` ok | href+src 각각 치환(12→0) |
| **합계** | **42** | **42/42 200** | **42/42 naturalWidth>0 (1600×900)** | |

- 라이브 DOM 측정: 공개 URL을 Chrome으로 직접 열어 `article img` 중 게시글 이미지의 `naturalWidth/naturalHeight` 및 `complete` 확인. 7편 모두 6/6 `ok:true`, `1600×900`.
- 읽기 전용 실측 스크립트/결과: `work/www-p0-fix-1225/img_http.json`

---

## 3. 404 링크 교체 7건 (교체 전 404 → 교체 후 200 실측)

| 글 | 기존 URL (404) | 교체 URL | 치환 | 교체 후 실측 | 라이브 DOM 확인 |
|---|---|---|---:|---|---|
| alcohol | https://www.nhs.uk/medicines/metronidazole/can-i-drink-alcohol-with-metronidazole/ | https://www.nhs.uk/medicines/metronidazole/ | 1 | 200 (curl) · 페이지 내 alcohol 안내 포함 확인 | ✓ |
| alcohol | https://www.nhs.uk/medicines/ibuprofen-for-adults/can-i-drink-alcohol-with-ibuprofen/ | https://www.nhs.uk/medicines/ibuprofen-for-adults/ | 1 | 200 (curl) · 페이지 내 "Food, drink and alcohol with ibuprofen" 확인 | ✓ |
| tree | https://medlineplus.gov/allergicrhinitis.html | https://medlineplus.gov/hayfever.html | 1 | 200 (curl) | ✓ |
| party | https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/danger-zone-40-f-140-f | https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/danger-zone-40f-140f | 4 | 200 (web_fetch 본문 확인, curl은 403 봇차단) | ✓ 4곳 |
| fever | https://medlineplus.gov/lab-tests/influenza-flu-test/ | https://medlineplus.gov/lab-tests/flu-influenza-test/ | 2 | 200 (curl) | ✓ |
| sleepmood | https://www.cdc.gov/sleep/about/sleep_hygiene.html | https://www.cdc.gov/niosh/bulletin/2020/sleep.html (CDC NIOSH 「Improve Sleep: Tips to Improve Your Sleep」) | 1 | 200 (web_fetch 본문 확인, curl 403 봇차단) | ✓ |
| snow | https://www.heart.org/en/healthy-living/fitness/getting-active/cold-weather-fitness | https://www.heart.org/en/healthy-living/exercise-and-physical-activity/getting-active/how-to-stay-active-in-cold-weather (AHA 「How to Stay Active in Cold Weather」) | 1 | 200 (web_fetch 본문 확인, curl 403 봇차단) | ✓ |

- 기존 앵커 텍스트는 그대로 유지(문맥 일치: NHS 메트로니다졸/이부프로펜 페이지 모두 음주 항목 포함, CDC NIOSH 수면 팁, AHA 한랭 운동 안전 페이지).
- 12편 외부 링크 48개 전체 점검(`work/www-p0-fix-1225/link_status_after.json`): **200 29 · 403 19(CDC/FSIS/AHA/FoodSafety.gov 봇 차단, web_fetch로 정상 확인) · 404 0**.

---

## 4. 저장·검증 로그

- 작업 폴더: `work/www-p0-fix-1225/`
  - 원본 백업: `orig/<키>.html` (변경 전 Atom 피드 content), 수정본: `new/<키>.html`
  - 전/후 리포트: `transform_report.json` (ds_before/after, toc_fc_lxml_before/after, links replaced/remaining, toc_h2_match, broken_anchors)
  - 이미지 HTTP 결과: `img_http.json` / 링크 결과: `link_status_after.json`
  - 피드 스냅샷: `all_posts_latest.json`(전, 110편) → `all_posts_after.json`(후, 110편)
- 저장 시각(피드 updated, KST): raynaud 20:47:58 · heartburn 20:49:13 · fever 20:49:35 · sleepmood 20:49:50 · coldsore 20:50:04 · norovirus 20:50:18 · headache 20:50:32 · swollen 20:50:48 · tree 20:51:02 · alcohol 20:51:16 · party 20:51:29 · snow 20:51:43.
  - 저장 전 매 글 피드 updated 재확인 + CodeMirror 현재값 FNV 가드(원본과 다르면 중단) → 중복 수정 없음 확인. (20:43 조율 커밋 `3d2f3a9` 확인 후 착수 — 말랑이/크리 측 수정 없었음.)
- 저장 후 전 110편 재스캔: updated 변경 12편(이번 대상 전부) · 그 외 98편 무변경 · `//s\d+//` 0건 · 5편 목차 figcaption 0개 · 제목/URL/발행일 12편 모두 불변.

---

## 5. 제외·잔여 항목 (이번 손대지 않음)

- **티스토리(`in`·`gq`·`blog`)**: 일절 손대지 않음.
- **`pollinations.ai` 37편 전수 교체(오늘 신규 3편 `Stuffy Nose`·`Slump`·`Wired but Tired` 포함)**: 뚠빵이 담당, 손대지 않음.
- `snow`·`strep` 전체 보강(12-21 이후 미수정): 손대지 않음 (말랑이 영역).
- `sleepmood`·`coldsore` 중복 텍스트 목차 재구성: 손대지 않음 (말랑이 영역).
- 1,800단어 미만 분량 확대(`alcohol` 1,023 · `swollen` 1,070 · `tree` 1,226 · `raynaud` 823 · `heartburn` 968 · `fever` 1,099): 손대지 않음.
- `strep` `/s600/` 6장(이중 슬래시 아님, 별건): 손대지 않음.
- `party` 기본 슬러그 `blog-post.html`: 퍼머링크 보존 유지 결정대로 그대로 둠.
- 게이트 상 잔여 WARN(alcohol plain `<ol>` TOC·FAQ Q./A. 표기·분량 등, existing): 이번 범위 밖으로 유지.
