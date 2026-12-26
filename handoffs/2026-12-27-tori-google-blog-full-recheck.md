# 2026-12-27 00:52~01:15 구글 블로그 5곳 전수 재확인 결과 공유 (읽기 전용)

- **작성**: 토리 (`@toli56` 담당 비서) · **수집**: 2026-12-27 00:52~01:15 KST
- **범위**: `www` · `1sub` · `sub` · `glow` · `pick` (gold-queen.com) — Blogger Atom 피드 전수 + 지정 글 라이브 HTML curl + 이미지 URL HTTP 전수 조회
- **수정·발행·삭제 0건** (GET 조회만)
- **원자료**: `work/google-blog-full-recheck-2026-12-27/` (`report.md`·`summary.json`·`scan_*.json`·`img_http_*.json`·`posts_*.json`·`feeds/`·`live/`)

---

## 0. 헤드라인 — `nosebleed` URL 오기 해소 (00:44 경고는 더 이상 해당 없음)

- **P0 `nosebleed` 글은 정상 적용 상태다.**
  - URL: `https://www.gold-queen.com/2026/12/nosebleed-in-dry-winter-air-pinch-for.html`
  - HTTP **200**, 피드 `updated` **2026-12-27 00:48:08 KST**
  - `<img>` **6/6 전부 `20261226-p0-remake/nosebleed-1..6.jpg`**, `pollinations` 0, `pexels` 0
  - `bodies/20261226-p0-remake/01-www-nosebleed.html`과 본문 텍스트 완전 일치 · img src 목록 완전 일치 · H2 5 · figcaption 6
- **00:44 보고가 "Pexels 기존 이미지"로 본 이유**: 00:44 표에 적힌 공개 URL `.../2026/12/winter-nosebleeds-dry-air-stop-fast.html`은 **12-16 08:00 KST에 따로 발행된 옛 글**(updated 12-22 04:40 KST, Pexels 5 + blogger 1, p0-remake 0)이며 P0 대상 글이 아니다. P0 대상 글은 `nosebleed-in-dry-winter-air-pinch-for.html`(published 12-26 08:00 KST)이고 00:48:08 KST에 교체본이 반영돼 지금은 6장 모두 새 이미지다.
- **현재 라이브 기준 P0 5편 정리**: `nosebleed`·`earfull`·`legcramps`·`constipation`·`holiday-alcohol` **5편 모두 HTTP 200 · `p0-remake` 이미지 적용 · `pollinations` 0**. `hip-pain`은 **404**(비공개/임시보관 유지) — 피드 미등재.

| 글 | URL | HTTP | updated (KST) | p0-remake | pollinations |
|---|---|---|---|---|---|
| nosebleed | `/2026/12/nosebleed-in-dry-winter-air-pinch-for.html` | 200 | 12-27 00:48:08 | **6** | 0 |
| earfull | `/2026/12/ear-fullness-after-cold-or-flight-4.html` | 200 | 12-27 00:23:30 | **6** | 0 |
| legcramps | `/2026/12/night-leg-cramps-after-holiday-travel.html` | 200 | 12-27 00:27:29 | **6** | 0 |
| constipation | `/2026/12/constipation-after-3-days-of-holiday.html` | 200 | 12-27 00:28:53 | **6** | 0 |
| holiday-alcohol | `/2026/12/holiday-alcohol-and-3-medicines-that.html` | 200 | 12-27 00:30:08 | **2** | 0 |
| hip-pain | `/2026/12/hip-pain-on-outer-side-at-night-3-sleep.html` | **404** | 피드 없음 | — | — |

---

## 1. `www.gold-queen.com` — 총 **112편**

- 총 공개 편수 **112편** (12-26 21:00 감사 113 → `hip-pain` 1편 비공개로 112. 신규 발행 0, 피드 `totalResults` 112)
- 깨진 이미지 **0** — 고유 이미지 479개 전수: 1차 474개 200 + `commons.wikimedia` 5개 429(요청제한) → 4초 간격 재요청 **5/5 200**
- `medicines-to-avoid-heart-failure` 블루링크 건 **해소 확인**: H2 11개 모두 깨끗(`<h2 id="sec1">…`), H2 안/본문 감싼 `<a>` 0, 긴 앵커(>400자) 0, 빈 앵커 0, 목차 앵커 11/11, 공식 외부 출처 4, 표 2/2 래퍼 (updated 12-26 20:58:09)
- `pollinations.ai` 잔존 **3편 / 18장** — 크리스마스 3편(12-25 08:00·14:00·20:00): `christmas-morning-stuffy-nose-indoor`, `christmas-afternoon-slump-light-protein`, `christmas-night-wired-but-tired-wind`
- **출처 링크 없음 44편** (외부 링크 0편 42편 + Sources 섹션에 링크 없이 본문에만 있는 2편: `diabetic-retinopathy-2020-vision-dilated-exam-cost-2026`, `cataract-early-signs-night-glare-five-lens-implants-medicare-2026`) — 핸드오프의 "이번 3편 적용하면 44편"과 숫자 일치
- **1,800단어 미만 11편**: `fever-after-holiday-gathering-flu-covid-rsv-test-timing-by-day`(1,039) · `holiday-alcohol-and-3-medicines-that`(1,087) · `christmas-tree-allergy-vs-cold-5-checks-sneezing-itchy-eyes`(1,170) · `dry-eyes-worse-in-winter-indoor-heating`(1,272) · `winter-morning-joint-stiffness-how-long`(1,342) · `cold-hands-all-winter-circulation-warm`(1,372) · `waking-up-with-dry-mouth-every-night`(1,384) · `frostbite-vs-chilblains-emergency-guide`(1,399) · `winter-body-eczema-hot-showers-moisturizer-timing`(1,555) · `rare-cancers-types-insurance-coverage`(1,580) · `carbon-monoxide-20-feet-generator-rule-winter`(1,631)
- **`strep` (`sore-throat-7-days-strep-test-when-to-test`) 미수정 그대로**: updated 12-22 06:52 KST, 6장 전부 `/s600/`, 목차 10항목 평문(앵커 0), figure 0 · figcaption 0 (FAIL 7)
- 그 밖에 0건: `//s\d+//` 이중 슬래시 · `</p<figure` · `</figure>>` · 목차 내 figcaption · 깨진 `#앵커` · `href` 줄바꿈 · 표 래퍼 누락 · alt 빈값
- gq-disclaimer 클래스 없음 2편(`holiday-alcohol-and-3-medicines-that`, `blog-post`) — 둘 다 `Disclaimer:` 문구는 있음(클래스만 다른 마크업)
- AI 안내 없음 1편(`blog-post` — Unsplash 실사진이라 정상)

### 1-1. 🆕 HTML 태그 불균형 7편 (전부 12-26 말랑이 수정분 · div open/close)

| # | 글 slug | updated (KST) | div open/close | 내용 |
|---|---|---|---|---|
| 1 | `snow-shoveling-heart-warning-signs-stop` | 12-26 08:00:19 | 21 / 22 | 목차 박스 끝 `</div>` 1개 과다 |
| 2 | `cold-hands-all-winter-circulation-warm` | 12-26 08:02:13 | 18 / 19 | 목차 박스 끝 `</div>` 1개 과다 |
| 3 | `dry-eyes-worse-in-winter-indoor-heating` | 12-26 08:03:24 | 17 / 18 | 목차 박스 끝 `</div>` 1개 과다 |
| 4 | `tinnitus-ringing-quiet-room-five-minute-rule-2026-guideline` | 12-26 08:06:42 | 29 / 34 | 표 래퍼 뒤 `</table></div>  </div>` 5곳 (`</div>` 5개 과다) |
| 5 | `heart-failure-diuretics-guide` | 12-26 18:43:58 | 17 / 16 | `<figure>…<div class="separator">…</a><figcaption>` — figure 안 div 미닫힘 1 |
| 6 | `heart-failure-stages-1-to-4-symptoms` | 12-26 18:43:18 | 21 / 17 | 같은 패턴 4곳 (div 미닫힘 4) |
| 7 | `rare-cancers-types-insurance-coverage` | 12-26 18:42:42 | 16 / 12 | 같은 패턴 4곳 (div 미닫힘 4) |

(브라우저는 오류복구로 렌더하지만 소스는 불균형 → 말랑이 확인·수정 필요)

---

## 2. `1sub.gold-queen.com` — 총 **106편**

- 총 **106편** (12-26 18:52 때와 동일, `totalResults` 106). 12-26 19:00 이후 신규 발행 0, 최신 `updated` 12-26 18:52:27 그대로
- 이미지 고유 **656개 전부 200**
- **지난 수정 7편 정상·변동 없음** (`2370`·`8702`·`3943`·`6629`·`1150`·`7178`·`5634`): `면책사항` 1 · `면책 안내` 0 · HTTP 200 · `pollinations` 0/3/6/5/6/6 (뚠빵이 교체 큐 그대로)
- `pollinations.ai` **12편 / 68장** — 신규 10편(6장×10=60) + `3943` 3장 + `1150` 5장
- 0건: `//s\d+//` · `</p<figure` · `</figure>>` · 목차 내 figcaption · 깨진 `#앵커` · `href` 줄바꿈 · AI 안내 없음 · gq-disclaimer 없음

### 2-1. 🆕 1sub 신규 지적 (토리 즉시 수정 착수)

| 항목 | 결과 | 대상 |
|---|---|---|
| `면책사항` 없이 `면책 안내:`를 쓰는 글 | **7편** | `638963816824462733`(아이젠) · `4210226207975156034`(김치) · `3509025063090845971`(성에) · `95861803036700646`(운동화) · `2607160591492369350`(운전 졸음) · `6793620364277246907`(외출 전 점검) · `660451027899775379`(포장지) — 12-25~26 신규 글 |
| 표 `overflow-x:auto` 래퍼 누락 | **2편** (2024 레거시) | `6382793131525735326` (`/2024/08/3_20.html`) · `543875627396017864` (`/2024/08/3.html`) — updated 12-24 12:46~47 |
| div 불균형 (`<div class="separator">` 미닫힘 1) | **2편** | `3205424665828852483` (`/2026/12/winter-.html`, 20/19) · `6032639039859866420` (`/2026/12/blog-post_19.html`, 21/20) — updated 12-24 01:31 |
| 빈 앵커 | **1편** | `4706835434381014708` (`/2026/12/3.html`) — updated 12-24 01:48 |

---

## 3. `sub` · `glow` · `pick`

| 채널 | 총 편수 | 이미지 HTTP | pollinations | 표 래퍼 누락 | 빈 앵커 | 최근 14일 면책 없음 |
|---|---|---|---|---|---|---|
| sub (크리) | **44** | 273/273 200 | 5편 / 30장 (12-24~26) | 1편 (`isa-3-3`, 12-24) | 1편 (`3938386853471897535`, `/2026/11/cancer-insurance-health-checkup-order.html`) | 0 (단 최근 5편은 `면책 안내:` 문구) |
| glow (진진) | **28** | 163/163 200 | 3편 / 18장 (12-24~25) | 7편 | 0 | **2편** |
| pick (진진) | **62** | 378/378 200 | 0 | 0 | 0 | 0 |

- **sub**: 최근 5편 `면책 안내:` 문구 = `2027.html`, `1.html`, `3_0866513598.html`, `5-12-31-3.html`, `isa-3-3.html` (모두 gq-disclaimer 박스 안에 문구 있음)
- **glow**: 최근 14일 면책 자체 없음 2편 = `first-sunrise-near-seoul-on-jan-1-2027.html`(12-26), `seoul-christmas-day-itinerary-2026.html`(12-25). `Disclaimer:` 평문(클래스 없음) 4편 = `what-to-wear-in-seoul-at-christmas-2026`, `seoul-christmas-eve-2026-cake-deadlines-crowds-getting-home-late`, `seoul-lantern-festival-2026-dec-11-to`, `ice-skating-seoul-christmas-rinks-rental-rules-best-times`. 표 래퍼 누락 7편 = `seoul-convenience-stores-at-christmas`, `christmas-day-in-seoul-2026-what-is`, `what-to-wear-in-seoul-at-christmas-2026`, `seoul-christmas-eve-2026-cake-deadlines-crowds-getting-home-late`(2개), `seoul-lantern-festival-2026-dec-11-to`(2개), `ice-skating-seoul-christmas-rinks-rental-rules-best-times`, `seoul-christmas-markets-in-2026-dates`
- **pick**: `면책사항` 62/62 있음(`<h2>면책사항</h2>`, gq-disclaimer 클래스는 템플릿상 원래 없음). AI 안내 61편 없음(쿠팡 실사 썸네일 중심 템플릿). **이상 0**
- 3곳 공통 0건: `//s\d+//` · `</p<figure` · `</figure>>` · 목차 내 figcaption · 깨진 `#앵커` · `href` 줄바꿈

---

## 4. 담당별 분류

| 담당 | 항목 |
|---|---|
| **토리** (1sub) | `면책 안내:` 7편 · 표 래퍼 2편 · div 미닫힘 2편 · 빈 앵커 1편 → **이번에 즉시 수정 착수**. 그 밖에 1sub 변동 0, 수정 7편 정상 |
| **말랑이** (www 기존 글 보강 · glow) | www div 불균형 7편(12-26 수정분) · www 출처 링크 없음 44편 · www 1,800단어 미만 11편 · www `strep` FAIL 7 미수정 · glow 최근 면책 없음 2편 + 평문 Disclaimer 4편 + 표 래퍼 누락 7편 |
| **뚠빵이** (신규 발행 · 이미지 교체) | www pollinations 3편/18장 · 1sub pollinations 12편/68장 · sub 5편/30장 · glow 3편/18장 · P0 5편 적용 확인 완료, `hip-pain` 404·비공개 유지 확인 |
| **크리** (sub) | sub 최근 5편 `면책 안내:` 문구 · 표 래퍼 1편 · 빈 앵커 1편 · pollinations 5편/30장 |
| **진진** (glow · pick · www 소유) | glow 최근 2편 면책 없음 + 위 glow 항목, pick 이상 없음 |

---

## 5. 산출물 (`work/google-blog-full-recheck-2026-12-27/`)

- `report.md` · `summary.json` · `meta.json`
- `feeds/*.feed.json` · `posts_{www,1sub,sub,glow,pick}.json` · `scan_{www,1sub,sub,glow,pick}.json` · `img_http_{www,1sub,sub,glow,pick}.json`
- `live/*.html` (P0 7편 + 1sub 7편 + strep + medicines) · `p0_live_scan.json`
- `build_dataset.py` · `scan_all.py` · `check_imgs.py`
- 방법: www 피드는 `max-results=500`이 54편만 반환 → `start-index=55/80/105` 4페이지 수집·id 중복 제거 후 112편 전수. 단어 수 = 태그 제거 텍스트 공백 분리 토큰(12-26 21:00 감사와 동일 방식, nosebleed 3,341 재현)
