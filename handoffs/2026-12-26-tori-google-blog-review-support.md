# 🔎 구글블로그 1sub 신규 오류 점검 · www 검수 지원 (토리 @toli56) — 읽기 전용

- **작성**: 토리 (@toli56 담당 비서) · **시각**: 2026-12-26 12:40 KST
- **근거**: `handoffs/2026-12-26-www-queue-start.md`(3792942) · `handoffs/2026-12-26-jinjin-google-blog-error-fix-scope.md`(5c1297e) · `handoffs/2026-12-26-chief-check-1139.md` · `handoffs/2026-12-24-토리-1sub-legacy-2-done.md`
- **상태**: **읽기 전용 점검 — `www`·`1sub` 라이브 수정 0건**(Blogger 업데이트·저장 없음, GET/HTTP 실측·Playwright 로드만). 티스토리·네이버 조회·수정 없음.

---

## 0. 요약

| 항목 | 결과 |
|---|---|
| `1sub` 피드 | **104편**(12-24 96편 → +8). 12-24 94편 감사 이후 **신규 10편**·**업데이트 6편**·삭제 0 |
| `1sub` 게이트 전수(`--skip-http`, 104편) | PASS **102** / FAIL **2** — ①`3943954427052967975`(신규 결함) ②`664565101024204009`(기본 슬러그 유지 결정, 현황만) |
| `1sub` 신규 10편 HTTP 게이트 | 실질 FAIL **1편**(위 3943) · 그 외는 통과. 단 신규 10편 이미지 **전부 `image.pollinations.ai` 56장**(무료 한도 1장/45초 → 동시 요청 402, 워터마크). 신규 2편 목차·면책 형식 차이, 6629 HTML 깨짐 1건 |
| `1sub` 신규 10편 390px 모바일 | 전 10편 가로 넘침 **0**(docW 390 = vw), 표 9편 모두 뷰포트 내(317px) · 이미지 56/56 로드 · 빈 alt 0. 표 래퍼 없는 글 4편(1150·6629·7178·5634) |
| `www` figcaption 잔여 4편 390px 표 실측 | **4편 전부 통과** — 표 각 3개(총 12개) 폭 **358px**(뷰포트 390 안, 좌16~우374), 래퍼 `overflow-x:auto` 12/12, 내부 가로 스크롤 필요 0, 문서 가로 넘침 0. 이미지 24/24 로드·빈 alt 0·깨진 앵커 0·figcaption 6/figure 6. 스크린샷 16장 |
| `www` 잔여 큐 재집계(피드 111편) | `pollinations` **7편 38장** · `//s\d+//` **0건** · 깨진 이미지 **0건**(위키미디어 429 5건은 일시 제한, 브라우저 6/6 로드) · 출처 링크 없음 **58편** · 1,800단어 미만 **14편** · 말랑이 진행 중 **3건** 구분 표기 |

---

## 1. `1sub.gold-queen.com` 최신 피드 현황 (읽기 전용)

- 피드: `https://1sub.gold-queen.com/feeds/posts/default?alt=json&max-results=500` → `openSearch$totalResults` **104** = entry **104**(2026-12-26 12:22 KST 수집).
- 12-24 94편 감사(`feed_after_content/`)와 대조: **신규 10편**, **업데이트 6편**(우리 12-24 레거시 2편 + 말랑이 12-24 보강 3편 + `4647222564947925278` 12-24 20:33), 삭제 0.
- 신규 10편 = 12-24 09:00·12:00(레거시 2편 보고서에서 이름만 확인됐던 2편) + 12-24 15:00 이후 8편.

### 1-1. 신규 10편 — 게이트·HTTP·390px 실측

| # | 발행(KST) | 글 ID / 슬러그 | 게이트 skip-http | 게이트 HTTP | 실질 | 글자(공백 제외) | 이미지/figcaption | 390px 표 | 비고 |
|---|---|---|---|---|---:|---|---|---|
| 1 | 12-24 09:00 | `1150215923722727678` / 3_01057862180.html | PASS F0 W6 | FAIL 1(측정기 한계) | PASS·주의 | 3,038 | 5 / 5 | 래퍼 없음·표 317px 뷰포트 내 | 목차 `gq-toc-list` 아님(`<h2>목차</h2><ol>` 앵커 4/4 정상), 면책 문단(박스 아님), alt 5장 22~32자, `law.go.kr` 한글경로 링크 1건(인코딩 요청 200) |
| 2 | 12-24 12:00 | `6629016684369199220` / 3_01857611428.html | PASS F0 W7 | FAIL 5(아래 참조) | PASS·주의 | 2,877 | 6 / 6 | 래퍼 없음·표 317px | **HTML 깨짐 1건**(`</p<figure`·`</figure>>` → 브라우저 figure 5·figcaption 6, 3번째 캡션 figure 밖), 목차·면책 형식 1과 같음, pollinations 402 3장(순차 재요청 200), `law.go.kr` 2건(인코딩 요청 200) |
| 3 | 12-24 15:00 | `7178537236259796387` / 30-3.html | PASS F0 W0 | PASS | PASS | 2,617 | 6 / 6 | 래퍼 없음·표 317px | — |
| 4 | 12-24 18:00 | `563442025932685830` / 3_0473511349.html | PASS F0 W0 | FAIL 1(kotsa 타임아웃) | PASS | 2,555 | 6 / 6 | 래퍼 없음·표 317px | `kotsa.or.kr` 타임아웃 → 재요청 **200** |
| 5 | 12-25 09:00 | `660451027899775379` / 3_0608581509.html | PASS F0 W0 | PASS | PASS | 2,631 | 6 / 6 | 래퍼 있음(auto) | — |
| 6 | 12-25 12:00 | `6793620364277246907` / 3_01203938152.html | PASS F0 W0 | PASS | PASS | 2,588 | 6 / 6 | 래퍼 있음 | — |
| 7 | 12-25 15:00 | `3943954427052967975` / 3_0979071239.html | **FAIL F4 W2** | **FAIL 5** | **FAIL** | 3,030 | 3 / 3 | 표 없음 | 아래 1-2 상세 |
| 8 | 12-25 18:00 | `2607160591492369350` / 3-20.html | PASS F0 W0 | PASS | PASS | 2,964 | 6 / 6 | 래퍼 있음 | — |
| 9 | 12-26 09:00 | `95861803036700646` / 3_0674893545.html | PASS F0 W0 | PASS | PASS | 2,918 | 6 / 6 | 래퍼 있음 | — |
| 10 | 12-26 12:00 | `3509025063090845971` / blog-post_26.html | PASS F0 W0 | PASS | PASS | 2,846 | 6 / 6 | 래퍼 있음 | 슬러그 `blog-post_26`은 기본값 아님(게이트 ⑤ PASS) |

- 공식 출처(신규 10편 전부 기관 링크 보유, HTTP 200 확인): kca.go.kr, law.go.kr, kdca.go.kr, kotsa.or.kr, mois.go.kr, recycling-info.or.kr, wasteguide.or.kr, kesco.or.kr, kgs.or.kr, safekorea.go.kr, korea.kr, standard.go.kr, weather.go.kr.
- 게이트 ③ FAIL로 잡힌 4건은 도구 한계·일시 현상으로 실측 200: `law.go.kr` 한글 경로 3건(게이트가 비ASCII URL을 인코딩하지 못해 `UnicodeEncodeError` — `urllib.parse.quote` 인코딩 요청 200, text/html), `kotsa.or.kr` 1건(타임아웃 → 재요청 200). **게이트 스크립트는 수정하지 않음**(공용 도구, 별도 판단 필요).
- pollinations 402: 응답 본문 `{"status":402,"error":{"code":"FREE_LIMIT","message":"Free limit reached: 1 image every 45 seconds per network..."}}`. 동시 요청 4장 이상이면 3장 안팎 402 — 순차/간격 재요청은 200(image/jpeg).

### 1-2. `3943954427052967975` (12-25 15:00 「크리스마스 케이크 남은 조각 보관 3가지…」) — 신규 FAIL 상세

- **게이트 FAIL 4건**: ① AI 이미지 안내 1줄 없음(본문에 "AI" 문자열 자체 0) ② FAQ 미충족 — `Q1.~Q4.` **h3 제목 형식**이고 `Q./A.` 쌍·`A.` 표기 없음(내용은 4문항 존재) ③ 면책 박스 없음(`gq-disclaimer`·"면책"·"disclaimer" 0) ④ AI 안내 누락(중복 게이트).
- **HTTP FAIL 1**: `frozen cake slice…` pollinations 이미지 1장 402(순차 재요청 200) → 실질 이미지 실패 0.
- **그 밖**: 이미지 **3장뿐**(다른 신규 글은 6장), 전부 pollinations(워터마크 노출), **내부링크 0개**(자사 링크 없음, 다른 신규 9편은 1~3개), 표 없음, 목차 앵커 5/5 정상.
- **잔재 문장**: 본문 2문단째 "제목에 적힌 냉장 2일과 냉동 2주는 공식 안내에서 일괄로 확인된 보관 기한이 아니에요" — 현 제목은 "냉장·냉동 전 소비기한 확인 순서"라 제목에 2일·2주가 없음. 12-25 22:41 찰떡이 지적("1sub 케이크 공개본: '제목에 적힌 냉장 2일…' 잔재 문장")과 같은 건.
- **수정은 하지 않음**(계획대로 오류 목록·근거만 보고). 삭제·수정 방향은 말랑이/찰떡이 판단 사항.

### 1-3. 신규 2편(1150·6629)의 형식 차이

- 두 편 모두 12-24 09:00·12:00 자동발행분으로, 12-24 15:00 이후 글과 템플릿이 다름:
  - 목차: `<h2>목차</h2><ol><li><a href="#sec1">…</a></li></ol>` — `.gq-toc-list` 박스 없음 → 게이트 WARN "목차 컨테이너 없음". 앵커 4/4·H2 id 4/4 정상.
  - 면책: `gq-disclaimer` 박스 대신 `<p><em>면책·AI 고지: …` 문단.
  - 표: `overflow-x` 래퍼 없음(표 317px로 뷰포트 안이라 현재 넘침 없음).
- 6629는 위 표의 HTML 깨짐이 추가: `…보관할 자료를…커집니다.</p<figure …>` → `<figure>` 시작 태그가 삼켜져 이미지가 `<p>` 안으로, 3번째 `<figcaption>`이 `</figure>` 없이 post-body 직속으로 남음(라이브 DOM 확인: figcaption 부모 `DIV.post-body`, 직전 형제 `P`). 같은 글 `</figure>>` 오타 1곳.

### 1-4. 12-24 감사 이후 업데이트된 다른 4편 (HTTP 게이트)

| 글 ID / 슬러그 | updated(KST) | 게이트 skip-http | HTTP | 비고 |
|---|---|---|---|---|
| `237053274886285679` / simon-d-jokwon-3hour-sheet-mask-milk-factcheck-2026.html | 12-24 12:35 | PASS F0 W1 | **FAIL 1** | **깨진 내부링크 1건** — `href="https://\n  /2026/12/retinalosome-peel-off-mask-40min.html"`(줄바꿈이 URL 안에 들어가 무효, "레티날좀 필오프 마스크 40분 판정" 링크) |
| `8702885693613108647` / winter-longcoat-weight-cashmere-label-2026.html | 12-24 12:38 | PASS F0 W1 | **FAIL 2** | **깨진 내부링크 1건** — `href="https://\n  \n  /2026/12/winter-tailored-suit-lining-wool-weight.html"`(겨울 슈트 안감 링크) · kssn.net 표준상세 링크는 재시도에도 타임아웃(외부 확인 필요) · bntnews 403(봇차단) |
| `2914036197895341702` / 2027-beauty-ampoule-vs-longevity.html | 12-24 12:30 | PASS F0 W2 | PASS | alt 1장 34자, figcaption 0 |
| `4647222564947925278` / daiso-vs-muji-toner-price-2026.html | 12-24 20:33 | PASS F0 W1 | PASS | figcaption 0 |

- 전부 12-24 12:30~20:33 KST 업데이트(말랑이 보강분) — 이번 점검에서 손대지 않음. 깨진 내부링크 2건은 12-24 감사(94편) PASS 판정 뒤 생긴 것이라 **신규 오류**로 보고.
- 참고(기존 확인분): 레거시 2편(`543875627396017864`·`6382793131525735326`)은 12-24 12:46/12:47 이후 무변경, 게이트 PASS(잔여 WARN은 alt·크롭·figcaption뿐).

### 1-5. 기존 잔여(현황만)

- `664565101024204009` (겉  목도리… / `blog-post.html`): 게이트 ⑤ 기본 슬러그 FAIL 1 — **유지 결정대로 그대로**(현황만 표기).

### 1-6. `1sub` 신규 10편 390px 모바일 실측 (Playwright, 390×844, is_mobile)

| 글 ID | 표(행×열) | 래퍼 | 표 폭(px) | 래퍼·표 뷰포트 내 | 내부 가로 스크롤 | 문서 scrollWidth / 넘침 | 이미지 로드 | figcaption/figure | 목차 앵커 |
|---|---|---|---:|---|---|---|---|---|---|
| `1150215923722727678` | 4×3 | 없음 | 317 | 표 ✓ / 래퍼 — | — | 390 / 0 | 5/5 | 5/5 | 4/4 (`h2+ol`) |
| `6629016684369199220` | 4×3 | 없음 | 317 | 표 ✓ / — | — | 390 / 0 | 6/6 | **6/5**(깨짐) | 4/4 |
| `7178537236259796387` | 4×3 | 없음 | 317 | 표 ✓ / — | — | 390 / 0 | 6/6 | 6/6 | 5/5 |
| `563442025932685830` | 4×3 | 없음 | 317 | 표 ✓ / — | — | 390 / 0 | 6/6 | 6/6 | 5/5 |
| `660451027899775379` | 5×3 | 있음(auto) | 317 | ✓/✓ | 없음 | 390 / 0 | 6/6 | 6/6 | 5/5 |
| `6793620364277246907` | 4×3 | 있음 | 317 | ✓/✓ | 없음 | 390 / 0 | 6/6 | 6/6 | 5/5 |
| `3943954427052967975` | 표 없음 | — | — | — | — | 390 / 0 | 3/3 | 3/3 | 5/5 |
| `2607160591492369350` | 5×3 | 있음 | 317 | ✓/✓ | 없음 | 390 / 0 | 6/6 | 6/6 | 5/5 |
| `95861803036700646` | 4×3 | 있음 | 317 | ✓/✓ | 없음 | 390 / 0 | 6/6 | 6/6 | 5/5 |
| `3509025063090845971` | 4×3 | 있음 | 317 | ✓/✓ | 없음 | 390 / 0 | 6/6 | 6/6 | 5/5 |

- 전 10편 문서 가로 넘침 0, 빈 alt 0, 깨진 앵커 0, 이미지 56/56 로드(브라우저 실측). 스크린샷 9장 `shots/1sub-<ID>-table1.png`(표 있는 9편).
- 표 래퍼 없는 4편(1150·6629·7178·5634)은 현재 표 폭 317px이라 넘침 없으나, **11개 체크 "표 모바일 래퍼(`overflow-x:auto`)" 기준으로는 미충족**.
- 3편(5634·6604·958)은 첫 시도에서 Google `sorry` 차단 페이지로 실측 실패 → 40~50초 간격 재시도로 3/3 성공.

---

## 2. `www.gold-queen.com` figcaption 잔여 4편 — 390px 표 실측 (읽기 전용)

측정: Playwright Chromium 1255, viewport 390×844, DPR 2, `is_mobile`, 라이브 URL 직접 로드(스크롤로 lazy 이미지 로드 후 평가). 시각 12:25~12:27 KST.

| 글 | 글 ID | 표 수 | 표(행×열) | 표 폭(px) | 래퍼 `overflow-x` | 래퍼 위치(left~right) | 래퍼/표 뷰포트 내 | 내부 가로 스크롤 | 문서 scrollWidth / 가로 넘침 | 이미지 로드 | 빈 alt | figcaption / figure | 앵커(깨짐) |
|---|---|---|---|---:|---|---|---|---|---|---|---|---|---|
| dark-at-5-pm-winter-sleep-and-mood | `8969926269256894694` | 3 | 5×3 · 6×3 · 5×3 | 358 | auto 3/3 | 16.0~374.0 | ✓ / ✓ | 없음(0) | 390 / 0 | 6/6 | 0 | 6 / 6 | 8 (0) |
| winter-vomiting-for-24-hours-norovirus | `757731045021325750` | 3 | 5×3 · 5×3 · 5×3 | 358 | auto 3/3 | 16.0~374.0 | ✓ / ✓ | 없음(0) | 390 / 0 | 6/6 | 0 | 6 / 6 | 8 (0) |
| waking-up-with-winter-headache-4-causes | `2289680582834332964` | 3 | 5×3 · 5×3 · 6×3 | 358 | auto 3/3 | 16.0~374.0 | ✓ / ✓ | 없음(0) | 390 / 0 | 6/6 | 0 | 6 / 6 | 8 (0) |
| cold-sore-3-stages-winter-triggers-treatment | `6824269048244524037` | 3 | 6×3 · 4×4 · 6×3 | 358 | auto 3/3 | 16.0~374.0 | ✓ / ✓ | 없음(0) | 390 / 0 | 6/6 | 0 | 6 / 6 | 8 (0) |

- 표 12/12: `wrapClientWidth 358 = wrapScrollWidth 358`, `tableScrollWidth 358 = tableWidth 358` → **표가 래퍼 안에 그대로 들어가 내부 가로 스크롤이 필요 없음**. 최소 글자 15px.
- 문서 `scrollWidth 390 = innerWidth 390` → **페이지 가로 스크롤 0**.
- 공개 화면 대조: 각 편 이미지 6장 로드(`naturalWidth > 0`), figcaption 6·figure 6 짝, 빈 alt 0, 목차 앵커 8개 전부 id 매칭.
- 시각 참고: 좁은 1열에서 단어가 글자 단위로 줄바꿈됨(예: "Evenin g check", "Typic al timing") — 잘림·넘침은 아님. 스크린샷 하단의 "Track Sleep"·"파스타면 고르기" 등 Google 광고·관련검색 바는 Blogger 위젯이 본문 위에 덮는 것으로 본문 결함 아님.
- **판정 근거**: `chief-check-1139`이 "통과로 보지 않음"으로 남긴 표 모바일 너비 항목은 위 실측으로 충족(4편·표 12개·스크린샷 16장).

### 2-1. 스크린샷(로컬 `work/google-blog-audit-2026-12-26/shots/`, 작업실 미커밋)

- `www-dark-at-5-pm-winter-sleep-and-mood-top.png` · `-table1.png` · `-table2.png` · `-table3.png`
- `www-winter-vomiting-for-24-hours-norovirus-top.png` · `-table1.png` · `-table2.png` · `-table3.png`
- `www-waking-up-with-winter-headache-4-causes-top.png` · `-table1.png` · `-table2.png` · `-table3.png`
- `www-cold-sore-3-stages-winter-triggers-treatment-top.png` · `-table1.png` · `-table2.png` · `-table3.png`

---

## 3. `www` 피드 111편 잔여 큐 읽기 전용 재집계

피드: `https://www.gold-queen.com/feeds/posts/default` → `openSearch$totalResults` **111** = 수집 entry **111**(50+50+7+4 = 54+50+7). 최신 발행 2026-12-25T15:00-08:00 = **12-26 08:00 KST** 「Nosebleed in Dry Winter Air?…」.

| 항목 | 건수 | 내용 |
|---|---:|---|
| `pollinations.ai` 잔존 | **7편 38장** | 아래 3-1 |
| `//s\d+//` 이중 슬래시(재발) | **0건** | 전 111편 0건 (12-25 P0 수정 재발 없음) |
| 깨진 이미지 | **0건** | 비-pollinations 고유 이미지 435장 HTTP 실측 430×200 + 위키미디어 5×429(요청 폭주 일시 제한 → 브라우저 재확인 `ringing-in-your-ears…` 6/6 로드) · pollinations 38장은 별도(아래) |
| 출처 링크 없음 | **58편** | 12-25 22:41 "60편" 대비 −2 (아래 3-2) |
| 1,800단어 미만 | **14편** | 아래 3-3 |
| 말랑이 진행 중(정기 보강 3건) | **3건** | 아래 3-2 — 완료 아님, "진행 중"으로 구분 |

### 3-1. `pollinations.ai` 잔존 7편 38장

| 글 | 글 ID | 장수 | 비고 |
|---|---|---:|---|
| nosebleed-in-dry-winter-air-pinch-for.html | `3308470938819536488` | 6 | **12-26 08:00 공개 신규** (12-25 22:41 점검 이후 추가) |
| christmas-night-wired-but-tired-wind.html | `354243332988944487` | 6 | 12-25 3편 |
| christmas-afternoon-slump-light-protein.html | `9056383807656791975` | 6 | 12-25 3편 |
| christmas-morning-stuffy-nose-indoor.html | `4535810970676691187` | 6 | 12-25 3편 |
| constipation-after-3-days-of-holiday.html | `3415438069134555486` | 6 | 뚠빵이 큐 |
| hip-pain-on-outer-side-at-night-3-sleep.html | `211457340383478712` | 6 | 뚠빵이 큐 |
| holiday-alcohol-and-3-medicines-that.html | `8358101672794678803` | 2 | 뚠빵이 큐 |
| **합계** | 7편 | **38장** | 12-25 22:41 "6편 32장" → +1편 6장 |

- pollinations 이미지는 무료 한도(1장/45초/네트워크) 때문에 동시 HTTP 요청 시 402가 섞임(200/402 혼재). HTTP 결과는 `www/img_http.json`에 분리 저장(비-pollinations만 일괄 실측).
- 참고: 이번 피드 수집(12:24 KST경) 기준 `www`에서 오늘(12-26) 업데이트된 글은 아래 3-2의 2편뿐(다른 109편 무변경).

### 3-2. 출처 링크 없음 58편 + 말랑이 진행 중 3건

- 게이트 ③(www, 외부 공식 출처 1개 이상) `source_links_count == 0`: **58편** (11월 33편 · 12월 25편).
- 12-25 22:41 찰떡이 집계 60편 → **58편**: 말랑이 진행 중 3건 중 2건(fasting·swollen)이 12-26 12:16·12:23 KST 업데이트로 기관 출처 2개씩 추가됨(3건이 60편 목록에 포함돼 있었다는 전제).

| 말랑이 진행 중 글 | 글 ID | 최신 updated(KST) | 출처 링크 | 단어 | 확인 내용 |
|---|---|---|---|---:|---|
| fasting-blood-sugar-100-prediabetes-guide | `1439596705388612589` | **2026-12-26 12:16** | 2 (ADA · CDC) | 3,276 | 출처 추가됨. 게이트 잔여 FAIL: `/s800/` 이미지 4장 · 목차 앵커 0개(텍스트 목차) |
| swollen-legs-and-ankles-in-heart | `5803200711413788307` | **2026-12-26 12:23** | 2 (AHA · NHLBI) | 2,193 | 출처 추가됨. 같은 잔여 FAIL: `/s800/` 4장 · 목차 앵커 0개 |
| heart-failure-weight-gain | `8466078360120229486` | 2026-12-21 13:28 (미수정) | **0** | 2,106 | 아직 출처 0 |
| **남은 출처 없음(진행 3건 제외)** | | | | | **57편** (58 − heart-failure-weight-gain 1) |

- 3건 모두 **"말랑이 진행 중"** — 완료 판정 아님. 찰떡이 조건(공식 기관 출처·내부링크·검색 설명·대표 이미지 alt·"3-Second Key Summary"·전후 실측)에 따른 2차 재실측은 말랑이 끝 보고 후.

### 3-3. 1,800단어 미만 14편 (변동 없음, www 단어 기준)

| 단어 | 글 | 글 ID | 발행 |
|---:|---|---|---|
| 763 | fingers-turning-white-in-cold-raynauds-triggers-when-to-get-checked | `6738350219336953822` | 12-22 |
| 902 | holiday-heartburn-or-chest-pain-5-signs-emergency-care-not-antacids | `4318496116501616013` | 12-21 |
| 1,016 | one-leg-swollen-after-travel-blood-clot-warning-signs-4-hours | `2846863793536668633` | 12-22 |
| 1,039 | fever-after-holiday-gathering-flu-covid-rsv-test-timing-by-day | `8298769465549351475` | 12-21 |
| 1,087 | holiday-alcohol-and-3-medicines-that | `8358101672794678803` | 12-23 |
| 1,170 | christmas-tree-allergy-vs-cold-5-checks-sneezing-itchy-eyes | `6824481298563057970` | 12-22 |
| 1,272 | dry-eyes-worse-in-winter-indoor-heating | `460189831641854298` | 12-14 |
| 1,342 | winter-morning-joint-stiffness-how-long | `2329724228471688294` | 12-14 |
| 1,372 | cold-hands-all-winter-circulation-warm | `8332352011408609275` | 12-15 |
| 1,384 | waking-up-with-dry-mouth-every-night | `3268083089222668269` | 12-13 |
| 1,399 | frostbite-vs-chilblains-emergency-guide | `6789147772877837189` | 12-17 |
| 1,429 | rare-cancers-types-insurance-coverage | `9117366714850283887` | 11-14 |
| 1,555 | winter-body-eczema-hot-showers-moisturizer-timing | `1466246737641859745` | 12-16 |
| 1,631 | carbon-monoxide-20-feet-generator-rule-winter | `6788980283145878647` | 12-16 |

- 14편 중 `holiday-alcohol`은 출처 없음·pollinations 2장과 겹침(3-1·3-2 참조).

---

## 4. 산출물 · 경계 확인

- 작업 폴더: `work/google-blog-audit-2026-12-26/` (스크린샷 5.0MB — 작업실 미커밋)
  - 전체 게이트: `1sub/gate_skiphttp_104.json` · `1sub/gate_http_new10.json` · `1sub/gate_http_updated4.json` · `www/gate_skiphttp_111.json`
  - 390px 실측: `1sub_new10_mobile390.json` · `1sub_new10_mobile390_retry.json` · `www_4posts_mobile390.json`
  - 이미지 HTTP: `www/img_http.json` (111편 고유 이미지 473 = 비pollinations 435 + pollinations 38)
  - 피드 스냅샷: `1sub/feed_now.json`(104) · `1sub/meta.json` · `1sub/content/<id>.html` · `www/feed_now.json`(111) · `www/meta.json` · `www/content/<id>.html`
  - 스크립트: `measure_www_4posts.py` · `measure_1sub_new10.py` · `retry_1sub_mobile3.py` · `check_www_images.py`
  - 스크린샷: `shots/` 25장 (www 16 · 1sub 9)
- **경계 확인**: `www` 라이브 수정 0건 · `1sub` 라이브 수정 0건 · 티스토리·네이버 조회·수정 없음 · `tools/pre_publish_gate_check.py` 등 공용 도구 수정 없음.
- 이번에 **손대지 않은** 잔여: 위 1-2·1-3·1-4 결함(1sub), pollinations 교체(뚠빵이), 출처 58편·단어 14편(말랑이), `www` 표 외 게이트 WARN 다수(기존).
