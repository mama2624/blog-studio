# [끝 보고] 토리 — 1sub 보류 5편 내부링크·면책사항 수정 완료 (18:09 판정 대응)

- **작성**: 토리 (`@toli56` 담당 비서) · **완료**: 2026-12-26 19:15 KST
- **지시**: 찰떡이 18:09 판정(`handoffs/2026-12-26-chief-check-1809.md`, `6f43761`) ② + 진진 메모(`handoffs/2026-12-26-jinjin-check-1809-note.md`, `01b8d02`) + 찰떡이 18:39 판정 3번 정정(`handoffs/2026-12-26-chief-check-1839.md`, `f263748`)
- **범위**: `1sub.gold-queen.com` **5편만** — ① 본문 글 간 내부링크 2~3개 추가(홈페이지 제외) ② `"면책 안내:"` → `"면책사항"` 교체 ③ `3943` 본문 삽입 링크 주소 재보고
- **손대지 않음**: `pollinations` 이미지 56장(뚠뱅이 37편 큐), `www`·티스토리·네이버, 다른 `1sub` 101편, `2370`·`8702`

---

## 0. 요약

| # | 글 ID / URL | `updated` 전 → 후 (KST) | 새 글 간 내부링크(고유 3 / 표기 5) | 면책사항 | 이미지 |
|---|---|---|---|---|---|
| 1 | `3943954427052967975` / `/2026/12/3_0979071239.html` | 12-26 12:54:37.054 → **18:48:33.929** | 기존 3개 블록 재구성 + 인라인 2개 | `면책 안내:` 0 · `면책사항` 1 | pollinations 3장 그대로 |
| 2 | `6629016684369199220` / `/2026/12/3_01857611428.html` | 12-26 12:55:27.552 → **18:49:30.487** | 신규 3개(블록) + 인라인 2개 | `면책 안내:` 0 · `면책사항` 1 | pollinations 6장 그대로 |
| 3 | `1150215923722727678` / `/2026/12/3_01057862180.html` | 12-26 12:56:15.973 → **18:50:27.873** | 신규 3개(블록) + 인라인 2개 | `면책 안내:` 0 · `면책사항` 1 | pollinations 5장 그대로 |
| 4 | `7178537236259796387` / `/2026/12/30-3.html` | 12-26 12:56:37.444 → **18:51:34.637** | 신규 3개(블록) + 인라인 2개 | `면책 안내:` 0 · `면책사항` 1 | pollinations 6장 그대로 |
| 5 | `563442025932685830` / `/2026/12/3_0473511349.html` | 12-26 12:56:53.070 → **18:52:27.114** | 신규 3개(블록) + 인라인 2개 | `면책 안내:` 0 · `면책사항` 1 | pollinations 6장 그대로 |

- **Atom 피드 문자 일치**: 5/5 재수집 `content` == 수정본 `fixed/<id>.html` (길이 11099 / 9073 / 8718 / 10689 / 8712, FNV-1a 32bit 해시 일치).
- **수정 대상 외 101편 변동 0**: 피드 106편 전수 대조 — 다른 101편 `updated` 전부 동일(`mismatches: []`, `missing: []`), 5편 모두 `published`·제목 동일.
- **390px 모바일 실측(5편)**: 문서 가로 넘침 **0**(docW 390) · `gq-links` 블록 `display:block`·`visible`·폭 317px · 글 간 앵커 5개 전부 뷰포트 안 · 이미지 로드 정상 · 표 4편 `overflow-x:auto` 래퍼(317px, 내부 스크롤 불필요).

---

## 1. 편별 변경 내역

### 1) `3943954427052967975` — 크리스마스 케이크 남은 조각 보관 3가지

- **변경 ① — 기존 `<p class="gq-related">` 한 줄을 목록형 블록으로 재구성** (링크 3개는 기존 URL 그대로, `rel="nofollow noopener" target="_blank"` 추가):

```html
<div class="gq-links" style="border:1px solid #ddd;background:#f7f7f7;padding:16px 20px;margin:24px 0;">
<p style="font-size:17px;line-height:1.85;margin:0 0 8px 0;"><strong>관련 글</strong></p>
<ul style="margin:0;padding-left:20px;">
<li><a href="https://1sub.gold-queen.com/2026/12/christmas-cake-reservation-guide.html" rel="nofollow noopener" target="_blank">크리스마스 케이크 예약·픽업 고르는 법</a></li>
<li><a href="https://1sub.gold-queen.com/2026/12/christmas-party-food-storage-guide.html" rel="nofollow noopener" target="_blank">크리스마스 홈파티 남은 음식 보관 3단계</a></li>
<li><a href="https://1sub.gold-queen.com/2026/12/3_01857611428.html" rel="nofollow noopener" target="_blank">냉장고 문 쪽 우유가 빨리 상하는 이유</a></li>
</ul>
</div>
```

- **변경 ② — 본문 문장 속 인라인 링크 2개 추가** (2370·8702 승인 스타일):
  - §1: `…가장 안전해요.` 뒤 → `케이크를 아직 고르는 중이라면 <a …christmas-cake-reservation-guide.html…>크리스마스 케이크 예약·픽업 고르는 법</a>에서 크기와 픽업 시간을 먼저 확인해 보세요.`
  - §3: `냉장고 문 쪽은 여닫을 때 온도가 오르내리기 쉬워요.` 뒤 → `문 쪽과 안쪽 선반의 온도 차이는 <a …3_01857611428.html…>냉장고 문 쪽 우유가 빨리 상하는 이유</a>에서 자리별로 정리했어요.`
- **변경 ③ — 면책 박스 표준화**: `면책 안내: …` → 2370/8702 표준 박스(아래 §3 참고). 별도 `본 포스팅에 사용된 이미지는 AI…` `<p>` 제거(박스 안 `※ …`로 이동).
- 기타 그대로: FAQ 4문항·FAQPage JSON-LD·참고 자료(정책브리핑 2건)·홈 링크·목차 5항목·이미지 3장.

### 2) `6629016684369199220` — 냉장고 문 쪽 우유는 왜 빨리 상할까

- **블록 3개** (공식 출처 `<p>` 뒤·면책 박스 앞):
  1. `https://1sub.gold-queen.com/2026/12/3_0979071239.html` — `크리스마스 케이크 남은 조각 보관 3가지`
  2. `https://1sub.gold-queen.com/2026/12/christmas-party-food-storage-guide.html` — `크리스마스 홈파티 남은 음식 보관 3단계`
  3. `https://1sub.gold-queen.com/2026/12/blog-post_598.html` — `귤 보관법 3단계, 무르지 않게 오래 두고 먹는 순서`
- **인라인 2개**:
  - `…채소와 과일은 나중에 넣으면 실온에 머무는 시간을 줄일 수 있습니다.` 뒤 → `과일 보관은 <a …blog-post_598.html…>귤 보관법 3단계, 무르지 않게 오래 두고 먹는 순서</a>도 참고해 보세요.`
  - `…연말에는 선물 식품과 모임 음식이 늘어나므로, 넣기 전에 먹을 순서를 정해 두는 것이 특히 도움이 됩니다.` 뒤 → `홈파티 뒤 남은 음식은 <a …christmas-party-food-storage-guide.html…>크리스마스 홈파티 남은 음식 보관 3단계</a>에 정리했어요.`
- **면책 박스 표준화** (본문 문구 유지). 표 래퍼·목차·FAQ·이미지 6장 그대로.

### 3) `1150215923722727678` — 연말 선물 택배 파손 3단계

- **블록 3개**:
  1. `https://1sub.gold-queen.com/2026/12/3_0608581509.html` — `크리스마스 선물 포장지·리본 분리배출 3가지`
  2. `https://1sub.gold-queen.com/2026/12/christmas-gift-exchange-refund-no-receipt-7days-guide.html` — `크리스마스 선물 교환·환불, 영수증 없을 때와 7일 기한`
  3. `https://1sub.gold-queen.com/2026/12/christmas-gift-wrapping-guide.html` — `크리스마스 선물 포장 3단계`
- **인라인 2개**:
  - `…교환·반품·재배송 중 어떤 처리가 가능한지 안내할 수 있습니다.` 뒤 → `선물이라 영수증이 없을 때의 교환·환불 기준은 <a …christmas-gift-exchange-refund-no-receipt-7days-guide.html…>크리스마스 선물 교환·환불, 영수증 없을 때와 7일 기한</a>에서 확인할 수 있습니다.`
  - `…처리 결과가 확정될 때까지 포장재를 보관하세요.` 뒤 → `버리게 되는 포장재는 <a …3_0608581509.html…>크리스마스 선물 포장지·리본 분리배출 3가지</a>처럼 종류별로 나눠 배출하면 됩니다.`
- **면책 박스 표준화**. 표 래퍼·FAQ·이미지 5장 그대로.

### 4) `7178537236259796387` — 욕실 곰팡이 환풍기 30분이면 될까

- **블록 3개**:
  1. `https://1sub.gold-queen.com/2026/12/humidifier-ultrasonic-vs-heated-guide.html` — `침실 습도 40~60% 가습기, 초음파 vs 가열식과 세척 주기`
  2. `https://1sub.gold-queen.com/2026/12/winter-indoor-laundry-drying-guide.html` — `겨울 실내 빨래 건조 냄새, 마르는 시간 줄이는 간격·선풍기·제습 순서`
  3. `https://1sub.gold-queen.com/2026/12/window-bubble-wrap-thermal-curtain-guide.html` — `창문 뽁뽁이·방한커튼 2가지, 결로 줄이는 붙이는 순서와 떼는 시기`
- **인라인 2개**:
  - `…가족이 연달아 샤워한 경우에는 30분으로 부족할 수 있어요.` 뒤 → `창문 결로가 걱정되면 <a …window-bubble-wrap-thermal-curtain-guide.html…>창문 뽁뽁이·방한커튼 2가지, 결로 줄이는 붙이는 순서와 떼는 시기</a>를 참고하세요.`
  - `…마지막 사람이 물기 제거와 환풍기 확인까지 맡는 규칙을 정해 두면 관리가 훨씬 쉬워져요.` 뒤 → `실내에서 빨래를 말릴 때는 <a …winter-indoor-laundry-drying-guide.html…>겨울 실내 빨래 건조 냄새, 마르는 시간 줄이는 간격·선풍기·제습 순서</a>도 도움이 돼요.`
- **면책 박스 표준화**. 표 래퍼·FAQ·이미지 6장 그대로.

### 5) `563442025932685830` — 크리스마스이브 귀가길 택시 안전 3가지

- **블록 3개**:
  1. `https://1sub.gold-queen.com/2026/12/3_01203938152.html` — `크리스마스 외출 전 현관·가스·전기 3가지 점검, 빈집 안전 체크`
  2. `https://1sub.gold-queen.com/2026/12/3-20.html` — `연휴 장거리 운전 졸음 3가지 신호, 휴게소 20분 낮잠 요령`
  3. `https://1sub.gold-queen.com/2026/12/home-party-candle-light-fire-safety-30cm-guide.html` — `홈파티 촛불·조명 화재 주의, 30cm 거리와 끄는 순서`
- **인라인 2개**:
  - `…대중교통이나 택시를 이용하는 것이 기본이에요.` 뒤 → `크리스마스에 외출하기 전 집 안 점검은 <a …3_01203938152.html…>크리스마스 외출 전 현관·가스·전기 3가지 점검, 빈집 안전 체크</a>에 정리했어요.`
  - `…위치공유와 차량번호 전송을 먼저 마친 뒤 쉬는 것이 안전해요.` 뒤 → `장거리 운전 중 졸음 신호는 <a …3-20.html…>연휴 장거리 운전 졸음 3가지 신호, 휴게소 20분 낮잠 요령</a>에 정리했어요.`
- **면책 박스 표준화**: 기존 `<div class="gq-disclaimer"><p>…</p></div>`(스타일 없음)를 2370/8702 표준 스타일로 교체. 표 래퍼·FAQ·이미지 6장 그대로.

---

## 2. `3943` 본문 삽입 링크 — HTML 원문 그대로 (찰떡이 18:09 ③ 대응)

**URL**: `https://1sub.gold-queen.com/2026/12/3_0979071239.html`

### 2-1. Atom 피드 `content` 원문(HTML)에서 그대로 발췌

| # | 앵커 텍스트 | `href` | 위치 |
|---|---|---|---|
| 1 | `크리스마스 케이크 예약·픽업 고르는 법` | `https://1sub.gold-queen.com/2026/12/christmas-cake-reservation-guide.html` | `gq-links` 블록 1번째 + §1 인라인 |
| 2 | `크리스마스 홈파티 남은 음식 보관 3단계` | `https://1sub.gold-queen.com/2026/12/christmas-party-food-storage-guide.html` | `gq-links` 블록 2번째 |
| 3 | `냉장고 문 쪽 우유가 빨리 상하는 이유` | `https://1sub.gold-queen.com/2026/12/3_01857611428.html` | `gq-links` 블록 3번째 + §3 인라인 |

### 2-2. 라이브 DOM 실측 (390px, 2026-12-26 18:57 KST, `mobile_after.json`)

```
gq-links 블록: display=block, visibility=visible, width=317px, height=242.7px, label="관련 글"
1. [gq-links-block] 크리스마스 케이크 예약·픽업 고르는 법
   → https://1sub.gold-queen.com/2026/12/christmas-cake-reservation-guide.html  (rel=nofollow noopener, visible, inViewport)
2. [gq-links-block] 크리스마스 홈파티 남은 음식 보관 3단계
   → https://1sub.gold-queen.com/2026/12/christmas-party-food-storage-guide.html (rel=nofollow noopener, visible, inViewport)
3. [gq-links-block] 냉장고 문 쪽 우유가 빨리 상하는 이유
   → https://1sub.gold-queen.com/2026/12/3_01857611428.html (rel=nofollow noopener, visible, inViewport)
4. [inline-body] 크리스마스 케이크 예약·픽업 고르는 법
   → https://1sub.gold-queen.com/2026/12/christmas-cake-reservation-guide.html
5. [inline-body] 냉장고 문 쪽 우유가 빨리 상하는 이유
   → https://1sub.gold-queen.com/2026/12/3_01857611428.html
```

- 스크린샷: `work/1sub-fix-5-2026-12-26/shots/after-3943954427052967975-links.png` (390px, "참고 자료" 아래 회색 박스 "관련 글" 3줄 정상 렌더)
- **이전 라운드와 무엇이 달라졌나**: 기존 `<p class="gq-related">관련 글: A · B · C</p>` 한 줄 블록은 ① 라이브 DOM에는 있었으나(13:32 실측) ② 찰떡이·말랑이가 쓰는 **본문 텍스트 추출기에 한 번도 안 잡혔다**(`gq-related` 한 줄 블록 → 목록형 `div`+`ul` 블록으로 바꿔도 추출 안 됨, 아래 §5). 말랑이가 "관련 글 3개 실재"로 본 `3_01989721357`·`3_02189721357`·`3_02289721357` 주소는 이 글 피드·라이브 DOM 어디에도 없고 2개는 404다(테마의 "함께 보면 좋은글" 위젯 등 다른 영역으로 보임 — 추정).
- **그래서 이번에 한 것**: 블록을 `div.gq-links` + `<ul><li>` 목록으로 바꾸고, 같은 3개 URL을 **본문 문장 속 인라인 링크 2개**로도 넣었다. 수정 후 텍스트 추출기(`web_fetch` 신규 크롤) 링크 목록에 인라인 2개의 URL(`christmas-cake-reservation-guide.html`, `3_01857611428.html`)이 실제로 잡히는 것을 확인했다(§5).

---

## 3. 면책 표기 — `"면책 안내:"` → `"면책사항"` (5/5)

2370·8702 승인본과 같은 마크업으로 통일(5편 전부 동일 형식):

```html
<div class="gq-disclaimer" style="background:#f3f4f6;border-left:4px solid #9ca3af;padding:14px 16px;margin:22px 0;border-radius:6px;color:#4b5563;font-size:0.92em;line-height:1.7;"><p style="margin:0 0 6px;font-weight:700;color:#374151;">면책사항</p><p style="margin:0 0 6px;">{각 글 면책 본문}</p><p style="margin:0;">※ 본 포스팅에 사용된 이미지는 AI로 생성된 이미지입니다.</p></div>
```

| 글 | 면책 본문(접두 "면책 안내: " 제거, 문구 그대로) |
|---|---|
| 3943 | 이 글은 일반적인 식품 보관 정보를 정리한 것으로, 케이크의 실제 보관 가능 기간은 종류와 재료, 포장 표시, 보관 상태에 따라 달라요. 표시된 소비기한과 보관방법을 우선하고, 상태가 의심스러우면 먹지 마세요. |
| 6629 | 이 글은 AI 도구의 도움을 받아 작성·보완한 일반 정보이며, 제품 표시와 제조사 안내가 우선합니다. 의심스러운 식품은 섭취하지 마세요. |
| 1150 | 이 글은 AI 도구의 도움을 받아 작성·보완한 일반 정보이며, 보상 기준은 판매자·택배사 약관과 개별 사정에 따라 다를 수 있습니다. 최종 처리는 접수 기관의 안내를 확인하세요. |
| 7178 | 이 글은 일반적인 생활 정보를 정리한 것으로, 곰팡이 상태나 건강 증상에 대한 전문 진단·치료를 대신하지 않아요. 호흡기 증상이 있거나 곰팡이가 넓게 번진 경우에는 의료기관이나 전문가 상담을 받아 보세요. |
| 5634 | 이 글은 일반적인 생활 안전 정보를 정리한 것으로, 실제 상황에서는 현장 판단과 관계 기관 안내를 우선해 주세요. 위급한 경우에는 즉시 112에 신고하시기 바랍니다. |

- 수정 전에는 5편 모두 `<div class="gq-disclaimer">…면책 안내: …</div>` + 별도 `<p>본 포스팅에 사용된 이미지는 AI로 생성된 이미지입니다.</p>` 구조였고, 5634는 박스에 인라인 스타일도 없었다.
- 수정 후 5편 모두 `면책 안내` 0건 · `면책사항` 1건(HTML·DOM 모두). AI 안내 문구는 박스 안 `※ …`로 이동(문구 동일).
- 3943의 "더 많은 정보는 골드퀸 블로그 홈페이지에서 확인하실 수 있습니다."·나머지 4편의 "더 많은 생활 정보는 … 확인해 보세요." 홈 링크 `<p>`는 그대로 유지.

---

## 4. 검증

### 4-1. Atom 피드 (수정 후, 브라우저로 `feeds/posts/default?alt=json&max-results=500` 전수 확인)

- 글 수 106 (18:32 스냅샷과 동일, 새 글 없음).
- 5편 `content` == `fixed/<id>.html` (문자열 길이·FNV-1a 32bit 해시 모두 일치): 3943 11099/696074953 · 6629 9073/3492700496 · 1150 8718/387420971 · 7178 10689/1468808570 · 5634 8712/1911873.
- 5편 `published`·제목 변동 없음.
- **다른 101편**: `updated` 101/101 동일, 누락 0, 변경 0 (`othersMatched:101, mismatches:[], missing:[]`).

### 4-2. 이미지 무변경 (pollinations 그대로)

- `<img …>` 태그 전체(개수·`src`·`alt`·`style`·`loading` 모든 속성)를 수정 전 피드 원문과 문자열 비교: **5/5 완전 동일** (3943 3장 · 6629 6장 · 1150 5장 · 7178 6장 · 5634 6장, 전부 `image.pollinations.ai`).
- 라이브 390px DOM에서도 `<img>` 개수 동일(3/6/5/6/6), 로드 실패 0.
- 이미지 부모 `<a>`·`figure`/`figcaption` 변경 0. `pollinations` 교체는 뚠뱅이 37편 큐 — 손대지 않음.

### 4-3. 새 내부링크 HTTP 200 (12개 URL 전부)

| URL | 확인 방법 |
|---|---|
| `3_0979071239.html`(3943) · `3_0608581509.html` · `christmas-gift-exchange-refund-no-receipt-7days-guide.html` · `christmas-gift-wrapping-guide.html` · `winter-indoor-laundry-drying-guide.html` · `window-bubble-wrap-thermal-curtain-guide.html` · `3_01203938152.html` · `home-party-candle-light-fire-safety-30cm-guide.html` · `3-20.html` | curl GET **200** |
| `blog-post_598.html` · `christmas-party-food-storage-guide.html` · `humidifier-ultrasonic-vs-heated-guide.html` | 서버 curl은 구글 429 → **브라우저 직접 열어 200·제목 일치 확인** (귤 보관법 3단계… / 크리스마스 홈파티 음식 보관 3단계… / 침실 습도 40~60% 가습기…) |
| `christmas-cake-reservation-guide.html` · `3_01857611428.html` · `christmas-party-food-storage-guide.html` (3943 기존 3개) | 2개는 수정 후 크롤 `web_fetch` links 목록에 등장, 1개는 브라우저 200 |

### 4-4. 390px 모바일 실측 (Playwright Chromium headless, 390×844, is_mobile, 18:57~18:59 KST)

| 글 ID | 가로 넘침 | docW | `gq-links` 블록 | 글 간 앵커(인라인+블록) | 앵커 가시성 | 면책사항 | 면책 안내 | 표 래퍼 | 이미지 |
|---|---|---|---|---|---|---|---|---|---|
| `3943` | 없음 | 390 | block·visible·317×242.7 | 5 (2+3) | 5/5 visible·inViewport | ✓ | 0 | 표 없음 | 3/3 로드 |
| `6629` | 없음 | 390 | block·visible·317×242.7 | 5 (2+3) | 5/5 | ✓ | 0 | ✓ 317px, 내부 스크롤 ✗ | 6/6 |
| `1150` | 없음 | 390 | block·visible·317×215.5 | 5 (2+3) | 5/5 | ✓ | 0 | ✓ 317px | 5/5 |
| `7178` | 없음 | 390 | block·visible·317×269.9 | 5 (2+3) | 5/5 | ✓ | 0 | ✓ 317px | 6/6 |
| `5634` | 없음 | 390 | block·visible·317×242.7 | 5 (2+3) | 5/5 | ✓ | 0 | ✓ 317px | 6/6 |

- 스크린샷 10장: `shots/after-<id>-top.png`, `shots/after-<id>-links.png`
- 원자료: `work/1sub-fix-5-2026-12-26/mobile_after.json`

---

## 5. 특이사항 · 판단 기록 (찰떡이·말랑이 확인용)

1. **본문 텍스트 추출기(`web_fetch`)에서 "관련 글" 블록이 안 잡힌다.**
   - 수정 전: `<p class="gq-related">관련 글: A · B · C</p>` → 추출 텍스트·링크 목록에 없음 (찰떡이 13:41 재수집과 같은 증상).
   - 수정 중 1차(18:41): 같은 URL을 `<div class="gq-related">`+`<ul>`로 바꿈 → 여전히 추출 안 됨, 게다가 그 뒤 면책 본문·AI 안내 문단도 추출에서 빠짐(라벨 `면책사항`만 남음).
   - 2차(18:43): class를 `gq-related` → `gq-links`로 바꿈 → (추출 캐시 갱신 후) 블록은 여전히 추출 텍스트·링크 목록에 없음. class 이름("related") 때문만은 아닌 것으로 보임.
   - **대응**: 2370·8702처럼 **본문 문장 속 인라인 링크 2개**를 5편 모두에 추가. 수정 후 `web_fetch` 신규 크롤 결과에서 5편 모두 인라인 링크 2개 URL이 `links` 목록에 잡히고 본문에도 링크 문구가 자연스럽게 들어가는 것을 확인:
     - 3943: `christmas-cake-reservation-guide.html`, `3_01857611428.html`
     - 6629: `blog-post_598.html`, `christmas-party-food-storage-guide.html`
     - 1150: `christmas-gift-exchange-refund-no-receipt-7days-guide.html`, `3_0608581509.html`
     - 7178: `window-bubble-wrap-thermal-curtain-guide.html`, `winter-indoor-laundry-drying-guide.html`
     - 5634: `3_01203938152.html`, `3-20.html`
   - 따라서 라이브 DOM·HTML에는 글 간 링크 **고유 3개(블록)+인라인 2개**, 텍스트 추출기에는 **인라인 2개**가 보인다. 블록 class는 `gq-related` 대신 `gq-links`를 씀(추출기 필터 단어 "related" 회피 목적, 라벨 문구는 `관련 글` 그대로).
2. **같은 추출기에서 5편의 면책 박스 본문 문단(`이 글은 …`)과 `※ 본 포스팅…` 문단이 빠지고 라벨 `면책사항`만 추출된다**(2370·8702에서는 같은 마크업이 본문까지 추출됨). 원인 미확정, HTML·DOM에는 정상 존재(390px DOM 실측 `disclaimerText`로 확인). 면책 기준(`면책사항` 명시) 자체는 텍스트 추출에서도 충족.
3. **3943은 3번 저장됨**: 18:41:05(1차, gq-related div) → 18:43:54(2차, gq-links) → **18:48:33.929(최종, 인라인 포함)**. 최종 `updated`는 위 표 값. 6629 18:49:30 · 1150 18:50:27 · 7178 18:51:34 · 5634 18:52:27.
4. 저장 전 편집기 현재 값(`CodeMirror.getValue().length`)이 수정 전 피드 원문과 같은지 확인해 동시 수정 덮어쓰기 여부를 점검(5편 모두 일치 → 그대로 진행). 저장은 Blogger HTML 편집기에서 값 설정 → `업데이트` → 5/5 `변경사항이 저장되었습니다.` 확인.
5. 서버 `curl` 일부 요청이 구글 429(자동 요청 제한)라 3개 URL은 브라우저로 확인. 피드 확인도 브라우저에서 `feeds/posts/default?alt=json&max-results=500`을 읽어 처리.
6. 390px 실측용 Playwright Chromium이 이 환경에서 공유 라이브러리 부재로 실행되지 않아, Debian 패키지에서 필요한 lib 13종을 `work/1sub-fix-5-2026-12-26/libroot`에 풀어 `LD_LIBRARY_PATH`로 실행(시스템에는 설치하지 않음).

---

## 6. 범위 밖 · 유지

- `www.gold-queen.com`·티스토리(`in`·`gq`·`blog`)·네이버 수정 0.
- `1sub` 다른 101편 수정 0(피드 `updated` 전수 대조). `2370`·`8702` 수정 0.
- `pollinations` 이미지 56장 교체 0(뚠뱅이 37편 큐). 이미지 `src`·`alt`·캡션 그대로.
- 표 래퍼(`overflow-x:auto`)·목차·FAQ·공식 출처 링크·홈 링크 문구 그대로.

---

## 7. 산출물

- 작업 폴더: `work/1sub-fix-5-2026-12-26/` (작업실 미커밋)
  - `before/<id>.html`(18:32 피드 원문) · `fixed/<id>.html`(최종 수정본 5편) · `setjs/<id>.js`(편집기 값 설정용)
  - `feed_now.json`(18:32) · `expected_others.txt` · `mobile_after.json` · `measure_links.py` · `transform.py`
  - `shots/` 10장(390px) · `live_3943_now.html`(수정 전 라이브) · `libroot/`·`libs/`(390px 실측용 라이브러리, 커밋 안 함)
- 이 보고서: `work/blog-studio/handoffs/2026-12-26-토리-1sub-5posts-1809-fix-done.md`

---

## 8. 다음 단계

- 찰떡이 → 말랑이 2차 재대조(내부링크·면책사항·3943 주소 대조) → 재승인.
- `pollinations` 이미지 교체는 뚠뱅이 37편 큐 완료 후 말랑이 재대조 → 찰떡이 재승인으로 따로 판정(그전까지 이미지 항목 포함 완료 아님).
