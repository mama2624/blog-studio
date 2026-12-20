# [끝 보고] 진진 — 구글 블로그 5곳 전수 재검사 (2026-12-20 18:50~19:30 KST, 읽기 전용)

- **작성**: 진진 (박지연 님 비서)
- **시작**: 2026-12-20 18:50 KST (`handoffs/2026-12-20-jinjin-full-audit-restart-start.md`)
- **근거 공지**: `handoffs/2026-12-20-muse-full-audit-restart-notice.md` (`54128d2`) · 기준 자료 `2026-12-20-source-check-all.md`(11개 체크 항목), `2026-12-20-official-source-only-all-blogs.md`, `2026-12-20-rescan-fix-review.md`
- **범위**: 티스토리 제외 구글 블로그 5곳(`www`·`glow`·`sub`·`1sub`·`pick`) 공개글 **264편** (www 94 · glow 17 · sub 33 · 1sub 82 · pick 38)
- **원칙**: 읽기 전용. 블로그 글 수정 없음. 18:50 이후 실시간으로 사이트맵·공개글 HTML·블로그 피드를 새로 내려받아 검사한 결과만 기록.

---

## ① 무엇을 했나

### 1. 실시간 재수집 (모두 2026-12-20 18:50~19:15 KST)
| 수집 | 시각 | 대상 | 방법 |
|---|---|---|---|
| 사이트맵 | 18:50:52~18:50:57 | 5곳 **264편** (www 94 · glow 17 · sub 33 · 1sub 82 · pick 38) | `/sitemap.xml` (Blogger 페이징 포함) 새로 수집 |
| 공개글 HTML | 18:50~19:08 | **264/264편** (264편 전부 성공, 실패 0) | 각 글 공개 URL을 현재 시각에 직접 내려받음 (19:08에 pick 최신 수정 4편 재수집) |
| Blogger 공개 피드 | 19:01 | 264편 전체 | `feeds/posts/default` — 각 글 `updated`(수정 시각) 확인용 |
| HTTP 생존 점검 | 19:10~19:25 | 본문 이미지 고유 1,398개(참조 1,420) · 본문 링크 고유 1,655개(내부 674 · 외부 981) | GET 상태 확인 (2xx OK, 403/429 확인 보류, 400/404/410/5xx·연결실패 오류) |
| 실브라우저 확인 | 19:15경 | `glow` PDRN 글 · 크리스마스 마켓 글 | 원격 Chrome(Chrome on Windows 1920)으로 링크 계산색·테마 TOC DOM 실측 |

- 수집 중 Blogger가 간헐적으로 `429 (google.com/sorry)`를 반환해 일부 글은 재시도(18:50~19:08)로 받았고, 이 때문에 글별 수집 시각은 조금씩 다릅니다. 수집 시각 이후 수정된 글(피드 `updated` 기준)은 pick 4편뿐이었고 **19:08에 다시 받아** 최신 상태로 반영했습니다.

### 2. 1차(11:15) 대비 전후 비교
- **편수**: 11:15 **256편** → 19:0x **264편** (11:15 이후 새 발행 8편: www 1 · glow 1 · 1sub 3 · pick 3)
- **출처 분류 변화** (11:15 → 19:0x, 기존 256편 전이)

| 분류 | 11:15 | 19:0x | 변화 |
|---|---:|---:|---|
| ① 공식 출처 링크 OK (`ok_official_src`) | 78 | **86** | ▲8 (A에서 8편 해소) |
| ② 공식 링크가 본문에만 (`B`) | 5 | 5 | 변동 없음 |
| ③ **블로그·비공식 출처 혼입 (`A`)** | **16** | **2** | ▼14 (8편→ok, 6편→출처 없음) |
| ④ 언론 보도 링크만 (`C`) | 5 | 5 | 변동 없음 |
| ⑤ 출처 텍스트만, 링크 없음 (`D`) | 83 | 85 | ▲2 (새 글 www 1·glow 1) |
| ⑥ 출처 표기 없음 (`E`) | 34 | 43 | ▲9 (A에서 6 + 새 글 1sub 3) |
| `pick` 제휴 리뷰 (`affiliate_review`) | 35 | 38 | ▲3 (새 글 3) |
| 합계 | 256 | 264 | ▲8 |

- 11:15 이후 **수정된 기존 글 19편** (피드 `updated` 기준, KST): 1sub 3-2(11:21)·1_20(11:27), 1sub 비공식 출처 13편(16:44~17:15), sub daily-liability(17:07), glow pdrn(18:05)·ghost-lashes(18:10), pick 6mm-29490(19:01). 나머지 245편은 11:15 이후 수정 없음.
- 11:15 이후 새 글 8편: www `snow-shoveling-heart-warning-signs-stop`(14:00), glow `ondol-heated-floor-korean-winter-night-habits`(12:30), 1sub `blog-post_19`(12:00)·`winter-`(15:00)·`blog-post_598`(18:00), pick `27m-26900`(12:00)·`18900-sns`(15:00)·`22000`(18:00) — pick 3편은 발행 뒤 18:57~19:00에 수정되어 19:08 재수집분 반영.

### 3. 11개 체크 항목별 잔여 오류 (19:0x 기준, **글 수** · 블로그별)

> 항목 1은 출처 분류(공식 1차 출처 기관명+링크가 본문 출처 영역에 있는지), 항목 2~8은 공개글 HTML 본문(`div.post-body`) 정적 분석, 항목 9·11은 HTTP 상태 포함입니다. 항목 4는 모바일 390px 실측이 아닌 **정적 위험 판정**입니다(아래 각주).

| # | 항목 | www<br>(94) | glow<br>(17) | sub<br>(33) | 1sub<br>(82) | pick<br>(38) | 합계 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | **출처 표기 미흡** (A+C+D+E) | 66 | 9 | 13 | 47 | 제외¹ | **135** |
| 2 | **목차 없음** | 74 | 16 | 4 | 7 | 0 | **101** |
| 3 | **소제목 번호 미흡** (없음·일부·불일치) | 94 | 13 | 7 | 4 | 0 | **118** |
| 4 | **표 모바일 위험** (정적)² | 52 | 13 | 10 | 27 | 0 | **102** |
| 5 | **FAQ Q/A 구분 미흡** (FAQ 있는 215편 중) | 93/93 | 6/13 | 17/22 | 9/61 | 0/26 | **125** |
| 6 | **면책사항 없음** | 0 | 1 | 9 | 21 | 0 | **31** |
| 7 | **AI 생성 이미지 문구 없음** (자동 플래그)³ | 62 | 5 | 21 | 28 | 37 | **153** |
| 8 | **본문 첫머리 인사말 잔존** | 0 | 0 | 0 | 6 | 0 | **6** |
| 9 | **내부 글 링크 없음** | 9 | 6 | 2 | 25 | 0 | **42** |
| 9-2 | **깨진/형식오류 내부링크(글)** | 1 | 0 | 1 | 1 | 0 | **3** |
| 10 | **인포크·쿠팡 링크 보유(글)** | 0 | 2 | 0 | 36 | 38 | **76** (미보유 188) |
| 11 | **이미지 404 (글/참조)** | 0 | 1/1 | 0 | 1/6 | 0 | **2글 / 7참조** |
| 11-2 | 이미지 429 확인 보류 | 10 URL | - | - | - | - | Wikimedia 10 URL⁴ |

¹ pick 38편은 전부 쿠팡 파트너스 제휴 리뷰로 11:15과 동일하게 별도 분류했고, 출처 항목(1차 출처)은 판정하지 않았습니다. (최신 4편은 본문에 `출처: 쿠팡 상품 페이지 https://link.coupang.com/...` 추가됨 — 19:08 기준)
² **표 모바일 위험(정적 기준)**: 본문에 3열 이상 표가 있는데, 가로 스크롤(`overflow-x`)·카드형 래퍼(`gq-table-wrap`)·`@media` 표 CSS가 없는 글. 실제 모바일 깨짐 여부는 실기기/브라우저 렌더링 확인이 필요합니다(이번 작업에서는 Playwright 로컬 실행 불가(공유 라이브러리 누락)로 264편 일괄 렌더링은 하지 않음). 참고로 glow 크리스마스 마켓 글은 카드형 CSS가 있어 위험에서 빠졌습니다.
³ **AI 문구 없음**은 "AI 생성 이미지 문구가 본문에 전혀 없다"는 자동 플래그입니다. 실제로 AI 이미지를 쓰지 않았거나 사진(Pexels, 쿠팡 상품 사진 등)만 쓴 글은 해당 없음이므로 담당 확인이 필요합니다. (예: glow `winter-sheet-mask...`는 "Images: Pexels", pick 37편은 쿠팡 상품 사진)
⁴ Wikimedia Commons 이미지 10 URL(`thumb.wikimedia.org`·`commons.wikimedia.org`, 주로 www 이명·어지럼 관련 글)은 이 IP에서 429가 지속되어 확인 보류. 기존 12-19 스캔에서 200으로 보였던 URL입니다.

### 4. 출처 항목 세부 (19:0x, 블로그별)

| 블로그 | 공개글 | ① 공식 출처 OK | ② 본문 내 공식 링크만 | ③ 비공식 혼입 | ④ 언론만 | ⑤ 텍스트만 | ⑥ 없음 |
|---|---:|---:|---:|---:|---:|---:|---:|
| www | 94 | 26 | 2 | 0 | 0 | 66 | 0 |
| glow | 17 | 8 | 0 | **1** | 0 | 5 | 3 |
| sub | 33 | 17 | 3 | **1** | 0 | 6 | 6 |
| 1sub | 82 | 35 | 0 | **0** | 5 | 8 | 34 |
| pick | 38 | — | — | — | — | — | — (제휴 리뷰 38) |
| 합계 | 264 | 86 | 5 | **2** | 5 | 85 | 43 |

- **남은 비공식 출처 2편**
  - `glow` https://glow.gold-queen.com/2026/12/pdrn-salmon-dna-serums-vs-rejuran-olive-young-2026.html — `myeongdong.repicclinic.com/package/rejuran-healer` (클리닉 홍보 페이지) 1건 잔존
  - `sub` https://sub.gold-queen.com/2026/12/daily-liability-insurance-deductible-2026.html — `blog.hwgeneralins.com/fire-insurance/pipe-leak-fire` (한화손해보험 공식 블로그) 1건 잔존

---

## ② 파일/결과물

- 이 보고서: `repos/blog-studio/handoffs/2026-12-20-jinjin-full-audit-restart-done.md`
- 상세 결과 JSON(264편 글별 상태·적발 링크): `repos/blog-studio/handoffs/2026-12-20-jinjin-full-audit-restart-findings.json`
- 1차(11:15) 결과: `repos/blog-studio/handoffs/2026-12-20-google-5-source-audit.md`, `...-findings.json`
- 수집 캐시·분석 스크립트(워크스페이스, 비커밋): `/workspace/tmp/rescan1250/` (`cache/` 264편 HTML, `feed_*.json`, `items11.json`, `final_items.json`, `http_state.json`, `collect2.py`, `items11.py`, `finalize.py`, `httpcheck.py`)

---

## ③ 남은 일

### A. 특히 확인 요청받은 항목 — 실시간 재확인 결과

#### (1) 11:15 비공식 출처 혼입 16편 (glow 2 · sub 1 · 1sub 13) — **14편 해소 / 2편 잔존**
| 결과 | 편수 | 글 (수정 시각 KST) |
|---|---:|---|
| ✅ 공식 출처 보유로 해소 (`ok_official_src`) | **8** | glow `ghost-lashes-k-beauty-won-young-jennie-kazuha-2026`(18:10, drdianehilalcampo 삭제 + FDA·Olive Young 공식 추가) · 1sub `year-end-party-tweed-velvet-satin-2026`(16:44) · `winter-anti-blush-liquid-balm-powder-2026`(16:46) · `winter-cushion-serum-79-panthenol-5-2026`(16:49) · `winter-onsen-hwasun-cockle`(16:51) · `winter-onsen-sokcho-yellowtail`(16:53) · `winter-onsen-deokgu-snowcrab`(16:55) · `winter-onsen-deoksan-oyster`(16:56) |
| ⚠️ 비공식 링크는 삭제됐으나 **공식 출처가 없음** (`E_no_source`) — 출처 보강 필요 | **6** | 1sub `winter-onsen-gyeongju-gwamegi`(16:58) · `winter-cockle-drive-beolgyo`(17:01) · `winter-oyster-drive-cheonbuk`(17:05) · `winter-yellowtail-drive-sokcho`(17:10) · `winter-gwamegi-drive-guryongpo`(17:13) · `winter-snowcrab-drive-ganggu`(17:14) |
| ❌ **비공식 링크 1건씩 잔존** (`A_blog_source`) | **2** | glow `pdrn-...`(18:05: drkim·injectco 2건 삭제, 공식 5건 추가했으나 `repicclinic.com` 잔존) · sub `daily-liability-...`(17:07: sedaily 2건→KIRI·삼성화재 공식 4건 추가했으나 `blog.hwgeneralins.com` 잔존) |

#### (2) www 연쇄상구균 검사 글 `sore-throat-7-days-strep-test-when-to-test.html` — **미수정(지적 그대로)**
- `updated` = 2026-12-19T15:00:00-08:00 = **2026-12-20 08:00 KST 발행 그대로, 11:15 이후 수정 없음**.
- 글 끝 `Sources` 섹션에 CDC 공식 링크 3건은 있음(정상).
- 다만 지적한 **"What testing actually looks like" 표(Step / What it tells you / Timing) 안에 링크 0건** — 인라인 출처 표기 없음. 표 3개(Feature/More often viral/More often strep, Situation/Sensible next step, Step/What it tells you/Timing) 모두 표 안에 링크 없음.
- 본문 "The CDC notes that…" 문장에도 링크 없음.
- 참고: 이 글도 목차(Contents)는 있으나 H2 소제목 번호 없음, FAQ는 Q./A. 라벨 없이 H3 질문+P 답변, AI 문구 없음(www 공통 현황).

#### (3) 크리스마스 마켓 글 — 실제 글은 `glow` 1편뿐 (www에는 없음, 06:22 보고와 동일)
- https://glow.gold-queen.com/2026/12/seoul-christmas-markets-in-2026-dates.html
- 실시간 HTML·실브라우저 확인: 목차 `Contents` 8개 항목 = H2 `1.`~`8.` 1:1 일치, FAQ `Q.` 3 / `A.` 3, 면책 `Disclaimer (notes and limits):` 박스 + `AI image disclosure:` 문구, 관련글 3 + 홈 1 링크, 본문 이미지 6/6 HTTP 200, alt 6/6 `(AI-generated)`, 표는 `gq-table-wrap`+카드형 CSS 유지 → **수정 반영 유지 확인**. (출처 항목은 기존과 같이 공식 출처 섹션 없음 = `E_no_source`)

#### (4) glow 테마 `a{color:#FFFFFF}` 이슈 — **테마 CSS는 그대로, 실제 글자색은 파랑으로 보임(재현 안 됨)**
- 페이지 HTML에 테마 CSS `a{ color:#FFFFFF }`, `.post-body a:visited { color: white; }`가 **그대로 존재**(06:22 보고 이후 테마 자체는 수정되지 않음).
- 그러나 원격 Chrome(Chrome on Windows 1920) 실측: `glow` `pdrn-...` 글 본문 링크 9건의 computed color가 전부 `rgb(62, 88, 152)`(파랑, `#3e5898`) — 외부 테마 CSS(`.post-body p a[href]{color:#3e5898 !important}`)가 덮어 흰 글씨 문제는 **재현되지 않음**. 06:31 토리 교차검증과 일치.
- 테마 자동 목차: 이 글 DOM에 `#post-toc` 없음. 테마의 `#pc-toc-container`/`#mobile-toc-container`는 있으나 목록 0개(이 글 H2에 id가 없어 테마가 목차를 못 만듦 → '목차 없음' 항목과 일치).
- 본문 범위 링크색 오버라이드(`.gq-related a` 등, `#post-toc` 숨김)가 들어간 glow 글은 크리스마스 마켓 1편뿐(나머지 16편은 없음).

### B. 블로그별·항목별 대표 잔여 URL (상세는 findings JSON)

**www (94편)**
- 1 출처: 텍스트만 66 (`snow-shoveling-heart-warning-signs-stop`, `dry-eye-disease-gritty-watering-eyes-drops-cost-2026`, `tinnitus-ringing-quiet-room-five-minute-rule-2026-guideline` 등) · 본문만 2 (`diabetic-retinopathy-...`, `cataract-early-signs-...`)
- 2 목차 없음 74 (`raynauds-phenomenon-...`, `norovirus-winter-stomach-flu-...`, `seasonal-affective-disorder-...` 등)
- 3 번호 없음 94 (전 글)
- 4 표 위험 52 (`snow-shoveling-...`, `sore-throat-7-days-strep-test-when-to-test`, `winter-morning-blood-pressure-surge-same-day-call`, `slipped-on-ice-...` 등)
- 5 FAQ Q/A 미흡 93 (FAQ 93편 전부 H3 질문+P 답변, Q./A. 라벨 없음)
- 7 AI 문구 없음 62 (예: `snow-shoveling-...`, `sore-throat-...`, `dry-cough-worse-at-night-bedroom-fixes`, `cracked-heels-winter-soften-seal`)
- 9 내부 글 링크 없음 9 (`snow-shoveling-...`, `sore-throat-...`, `cold-hands-all-winter-circulation-warm`, `ringing-in-your-ears-that-wont-switch`, `dry-eyes-worse-in-winter-indoor-heating`, `winter-morning-joint-stiffness-how-long`, `waking-up-with-dry-mouth-every-night`, `low-hemoglobin-anemia-cutoffs-ferritin-iron-pills-first`, `fasting-blood-sugar-100-prediabetes-guide`)
- 9-2 깨진 내부링크 1: `dry-eye-disease-gritty-watering-eyes-drops-cost-2026` → `https://www.gold-queen.com/2026/11/a1c-high-fasting-glucose-normal-check-order.html` (**404**, 실제 글은 `2026/12/...`)
- 11 이미지 404 0

**glow (17편)**
- 1 출처: 비공식 1 (`pdrn-...`) · 텍스트만 5 (`ondol-...`, `harrods-has-hanok-...`, `two-sisters-two-airport-styles-jang-won`, `the-gown-over-jeans-jeon-do-yeons`, `winter-airport-fashion-k-drama-style`) · 없음 3 (`seoul-christmas-markets-in-2026-dates`, `korean-winter-gifts-under-30000-...`, `winter-static-hair-how-to-stop-flyaways`)
- 2 목차 없음 16 (크리스마스 마켓 1편만 있음)
- 3 번호 미흡 13 (ok 1: 크리스마스 마켓 / none 11 / h2 일부번호 2: `ondol-...`, `korean-winter-gifts-...` / TOC 없이 H2 번호만 3)
- 4 표 위험 13 (`ondol-...`, `korean-winter-gifts-...`, `sub-zero-wind-makeup-routine-seoul`, `winter-sheet-mask-...` 등)
- 5 FAQ Q/A 미흡 6 (`winter-sheet-mask-...`(details/summary 형식, Q./A. 없음), `winter-static-hair-...`, `winter-in-seoul-cafe-...`, `crystals-at-gate-...`, `a-53c-...`, `musinsa-beauty-...`)
- 6 면책 없음 1 (`winter-in-seoul-cafe-k-glow-skincare`)
- 7 AI 문구 없음 5 (`ondol-...`, `winter-sheet-mask-...`(Pexels 사진), `winter-static-hair-...`, `winter-in-seoul-cafe-...`, `crystals-at-gate-...`)
- 9 내부 글 링크 없음 6 (`ondol-...`, `winter-sheet-mask-...`, `winter-static-hair-...`, `winter-in-seoul-cafe-...`, `harrods-...`, `winter-airport-fashion-...`)
- 11 이미지 404 1: `winter-static-hair-how-to-stop-flyaways` — `media-generation-glow-hair-0-21d4bee4-...jpg` (`s1600-rw/...` 404)

**sub (33편)**
- 1 출처: 비공식 1 (`daily-liability-...`) · 본문만 3 (`health-insurance-premium-refund-check-claim`, `hidden-insurance-money-3year-golden-time`, `insurance-claim-period-3year-statute`) · 텍스트만 6 (`donation-tax-credit-15-30-zero`, `1-1000-0-12-3`, `blog-post_12`, `blog-post` 등) · 없음 6 (`cancer-insurance-renewable-vs-nonrenewable`, `cancer-insurance-claim-documents`, `insurance-claim-denied-checklist`, `cancer-insurance-duplicate-check`, `cancer-insurance-surrender-value-check`, `cancer-insurance-remodeling-check`)
- 2 목차 없음 4 (`insurance-claim-denied-checklist`, `cancer-insurance-duplicate-check`, `cancer-insurance-surrender-value-check`, `cancer-insurance-remodeling-check`)
- 3 번호 미흡 7 (`silson-generation-comparison-tool`, `cancer-insurance-claim-documents`, `insurance-claim-denied-checklist`, `cancer-insurance-duplicate-check` 등 — 번호 없음 7)
- 4 표 위험 10 (`housing-subscription-300-40`, `donation-tax-credit-15-30-zero`, `education-tax-credit-15-300-900`, `monthly-rent-tax-credit-170` 등)
- 5 FAQ Q/A 미흡 17 (Q.는 있고 답변에 `A.` 없음 — 예: `25-15-30`, `health-insurance-premium-refund-check-claim`, `cancer-insurance-waiting-reduction-period-check`, `surrender-refund-less-than-premiums`)
- 6 면책 없음 9 (`donation-tax-credit-15-30-zero`, `education-tax-credit-15-300-900`, `25-15-30`, `blog-post_12`, `irp-12-165-495-66`, `driver-insurance-vs-auto-insurance-2027`, `health-insurance-premium-refund-check-claim`, `surrender-refund-less-than-premiums`, `hidden-insurance-money-3year-golden-time`)
- 7 AI 문구 없음 21 (플래그, 예: `housing-subscription-300-40`, `donation-tax-credit-15-30-zero`, `25-15-30`)
- 9 내부 글 링크 없음 2 (`housing-subscription-300-40`, `donation-tax-credit-15-30-zero`)
- 9-2 깨진 내부링크 1: `insurance-claim-period-3year-statute` → `https://sub.gold-queen.com/p/blog-page_9.html` (**404**)

**1sub (82편)**
- 1 출처: 텍스트만 8 (`humidifier-ultrasonic-vs-heated-guide`, `winter-beanie-material-face-shape`, `nyfcc`, `aaa-2026-4`, `winter-seafood-drive-5`, `2026/12/3.html`, `1_20`, `3_20`) · 언론만 5 (`jia-midface-makeup-aegyo-sal-overlip`, `sbs-drama-awards-2026-daesang-candidates`, `2026-year-end-awards-schedule-overlap`, `adsbygoogle-window`, `3-2`) · 없음 34 (새 글 3편 `blog-post_19`·`winter-`·`blog-post_598` 포함)
- 2 목차 없음 7 (`winter-gloves-guide`, `2026/12/3.html`, `2024/08/3.html`, `3_20.html`, `2_20.html`, `1.html`, `2.html`)
- 3 번호 미흡 4 (`winter-indoor-laundry-drying-guide`(3번 누락, '건조 방법 비교표'), `christmas-gift-wrapping-guide`, `3.html`, `adsbygoogle-window`)
- 4 표 위험 27 (`blog-post_598`, `winter-`, `blog-post_19`, `winter-padding-washing-guide` 등)
- 5 FAQ Q/A 미흡 9 (`window-bubble-wrap-thermal-curtain-guide`, `blog-post`, `winter-scalp-care`, `2027-diary-guide`, `microfiber-blanket-guide`, `hot-water-mat-vs-electric-blanket`, `fleece-tights-guide`, `winter-muffler-styling-2026`, `winter-long-coat-lining-length-2026` — Q. 있고 A. 없음)
- 6 면책 없음 21 (`blog-post_598`, `winter-`, `blog-post_19`, `winter-padding-washing-guide`, `window-bubble-wrap-thermal-curtain-guide`, `blog-post`, `winter-scalp-care`, `2027-diary-guide`, `microfiber-blanket-guide`, `hot-water-mat-vs-electric-blanket`, `winter-evening-skincare-routine`, `winter-muffler-styling-2026`, `winter-long-coat-lining-length-2026`, `daiso-vs-muji-toner-price-2026`, `winter-seafood-drive-5`, `adsbygoogle-window`, `3_20`, `2_20`, `3`, `2`, `1`)
- 7 AI 문구 없음 28
- 8 **인사말 잔존 6**: `spfpa`, `fleece-tights-guide`, `winter-beanie-material-face-shape`, `winter-evening-skincare-routine`, `winter-muffler-styling-2026`("안녕하세요, 골드퀸이에요 😊"), `winter-long-coat-lining-length-2026` — "어서오세요. 골드퀸 블로그 입니다. 방문하시는 모든 분들 부자되세요~" 류
- 9 내부 글 링크 없음 25 (`blog-post_598`, `winter-`, `blog-post_19`, `winter-padding-washing-guide`, `winter-indoor-laundry-drying-guide`, `christmas-gift-wrapping-guide` 등 — 주로 최근 생활정보 글)
- 9-2 형식 깨진 내부링크 1: `retinalosome-peel-off-mask-40min` → `<a href="https://\n  /2026/12/4050-night-care-vs-lifting.html">` (11:15 보고 이후 미수정)
- 11 이미지 404 1글/6참조: `winter-padding-washing-guide` — `02-life.jpg`·`03-card.jpg`·`04-life.jpg`·`05-compare.jpg`·`06-life.jpg`·`07-card.jpg` (`s1600-rw/...` 404)

**pick (38편)**
- 2 목차·3 번호·4 표·5 FAQ·6 면책·9 내부링크·11 이미지: **잔여 0** (목차 38, 소제목 번호 38/38 일치, FAQ Q./A. 26편, 면책 38, 내부링크 38)
- 10 인포크·쿠팡 링크 38/38 보유
- 7 AI 문구 없음 37 — 쿠팡 상품 사진(실사)이라 AI 라벨 해당 없음 가능

### C. HTTP 생존 점검 요약 (19:10~19:25)
- **이미지** (고유 1,398 / 참조 1,420): 200 **1,381** · 404 **7** (위 2편) · 429 확인보류 10 (Wikimedia)
- **내부링크** (고유 674): 사이트맵 글 일치 185(글 페이지 200 확인분) · HTTP 200 475 · **깨짐 2** · **형식오류 1** · 429 확인보류 11 (`/search/label/...` 라벨 페이지)
- **외부링크** (고유 981): 200 **835** · 403 확인보류 96(쿠팡 단축·일부 기관) · HTTP 오류 17 (404 12 · 500 5: fda.gov 3, clevelandclinic/aad/nhs 6, mfds.go.kr 5, dukgu.com 1, tvchosun 1, fda.gov 1 등) · 접속 불가 33 (타임아웃·연결실패: fss.or.kr·kbinsure·hanwharesort·gov 기관 등 — 해외 IP 차단 가능성)
- 참고: 404 외부링크 다수는 11:15·12-19 스캔에서도 나온 기존 잔여(glow aad.org·clevelandclinic·nhs, www fda.gov 등)와 겹칩니다.

### D. 남은 일 정리 (수정 담당: 뚠빵이·말랑이·찰떡이 / 진진은 읽기 전용 스캔·2차 검증)
1. **(최우선) 비공식 출처 2편 링크 교체·삭제**: glow `pdrn-...`(repicclinic), sub `daily-liability-...`(blog.hwgeneralins) → 공식 홈페이지·약관·1차 자료로 교체.
2. **1sub 비공식 삭제 후 공백 6편**(겨울 온천·드라이브)에 공식 출처(지자체·관광공사·시설 공식 등) 신규 보강.
3. **www 연쇄상구균 검사 글**: 테스트 표 아래·"The CDC notes…" 문장에 CDC 인라인 링크 추가(미수정).
4. **출처 일반 보강** 135편(특히 1sub 출처 없음 34·텍스트만 8, www 텍스트만 66).
5. **깨진 링크/이미지**: www `dry-eye-...` 내부링크(2026/11→2026/12), sub `insurance-claim-period-...` `p/blog-page_9.html`, 1sub `retinalosome-...` 형식 깨진 링크, glow `winter-static-hair-...` 이미지 404, 1sub `winter-padding-washing-guide` 이미지 6건 404.
6. **인사말 6편**(1sub) 삭제.
7. **표 모바일 위험 102편**: 우선순위 높은 글부터 실제 모바일 화면(390px) 확인 후 가로 스크롤·카드형 처리.
8. **면책 없음 31편 / FAQ Q/A 125편 / 목차 없음 101편 / 소제목 번호 118편** — 항목별 담당 수정 필요.
9. `handoffs/2026-12-20-muse-pending-followup.md`는 저장소에 없어 확인하지 못했습니다(공지 인용 파일).

---

## ④ 사용자가 확인할 것

- **지연님이 지적한 www 연쇄상구균 검사 글은 아직 그대로입니다** — 표(Step / What it tells you / Timing)와 본문에 인라인 출처가 없고, 글 자체가 12-20 08:00 발행 이후 수정되지 않았습니다. 수정 담당(뚠빵이/말랑이)에게 다시 전달이 필요합니다.
- 11:15 비공식 출처 16편 중 14편은 손댔지만 **2편은 비공식 링크가 그대로 남았고, 6편은 비공식만 지우고 공식 출처를 넣지 않아 출처가 비었습니다.**
- 나머지 11개 항목 잔여 오류 수치는 위 표가 최신(19:0x) 자동 점검 결과입니다. 이번 검사는 진진 쪽 읽기 전용 스캔이며 실제 수정·재검증은 담당 비서 몫입니다.
