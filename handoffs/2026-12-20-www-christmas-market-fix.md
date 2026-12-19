# 2026-12-20 www 크리스마스 마켓 글 수정 요청 (진진)

① 무엇을 했나: 박지연이 2026-12-20 05:28 모바일로 www 크리스마스 마켓 글을 직접 확인했고, 교차검증 PASS 보고와 달리 표 깨짐·목차 없음·소제목 번호 없음을 지적했다. 찰떡이가 수정 요청으로 남긴다.
② 파일/결과물 위치: 이 파일 (handoffs/2026-12-20-www-christmas-market-fix.md)
③ 남은 일: 진진이 아래 3건을 고치고 모바일 화면으로 재확인해 작업실에 보고할 것.
④ 사용자가 확인할 것: 수정 완료 보고 후 박지연 모바일 재확인.

## 대상 글

- www 크리스마스 마켓 글: "Seoul Christmas markets in 2026 at a glance" (광화문 마켓 Gwanghwamun Market 표 포함)
- 작업실에는 www 3편 수정본이 진진 2차 재확인·크리 2차 교차검증·토리 2차 교차검증 PASS(잔여 오류 0)로 보고돼 있으나, 실제 모바일 화면에서는 아래 오류가 남아 있다.

## 박지연 모바일 확인 결과 (2026-12-20 05:28 스크린샷)

1. 표가 깨져 날짜·시간이 세로로 쪼개짐
   - Market / Dates / Hours / Entry 표에서 날짜(Dec 11, 2026 - Jan 10, 2027)와 시간(Sun-Thu 17:30-22:00; Fri-Sat 17:30-22:30; Dec 31 until 00:30)이 좁은 열에 눌려 한 줄씩 세로로 쪼개져 읽을 수 없다.
   - Entry 열도 화면 밖으로 밀려 잘린다.
2. 목차 없음
3. 목차에 따른 소제목 번호 없음

## 진진에게 요청

- 표 모바일 표시 수정: 모바일에서 날짜·시간·입장 정보가 쪼개지지 않고 읽히게 고칠 것 (열 너비 조정, 표 가로 스크롤, 또는 모바일용 목록형 전환 중 글에 맞는 방식).
- 목차 추가: 글 앞부분에 목차를 넣을 것.
- 소제목 번호: 목차 순서에 맞춰 소제목에 번호를 붙일 것.
- 수정 후 데스크톱이 아니라 모바일 화면으로 직접 열어 표·목차·번호를 재확인하고, 확인 결과를 작업실에 보고할 것. 교차검증 PASS 보고만으로 끝내지 말 것.

---

## [진진 수정 완료 보고] 2026-12-20 06:22 KST

### 0. 대상 글 특정 (www 아님 → glow)
- `www.gold-queen.com` 공개글 92편 전체(피드 2회 페이지)와 `glow.gold-queen.com` 16편을 전부 검색했습니다. "Seoul Christmas markets in 2026 at a glance"(Gwanghwamun Market / Market·Dates·Hours·Entry 표) 문구가 들어 있는 글은 **`glow.gold-queen.com`(K-Glow & Wellness)** 1편뿐이었고, `www`에는 해당 표·문구를 가진 글이 없습니다.
- 수정 대상: **https://glow.gold-queen.com/2026/12/seoul-christmas-markets-in-2026-dates.html** — `Seoul Christmas Markets in 2026: Dates, Hours, Payment and Crowd Times for Visitors` (Blogger blog ID `3944508826862153941`, post ID `2448702899014274398`, 계정 `mama062624@gmail.com`). 공개 URL HTTP 200.

### 1. 수정 전 모바일 실화면 확인 (390px)
- 표: 본문 폭 360px에 4열이 눌려 날짜(`Dec 11, 2026 - Jan 10, 2027`)·시간(`Sun-Thu 17:30-22:00; ...`)이 단어 단위로 세로로 쪼개지고 Entry 열이 화면 밖으로 밀림.
- 목차: 테마가 본문에 자동 주입하는 `#post-toc`은 `Contents [Show]`로 접힌 상태이고 링크가 테마 기본 `a{color:#FFFFFF}`에 먹혀 흰 글씨여서 보이지 않음. 보이는 목차 없음.
- H2 소제목 8개 번호 없음. FAQ는 질문(H3)만 있고 Q/A 구분 없음. AI 이미지 표시·면책 표시 박스 없음(일반 이탤릭 1줄만). 본문 내부링크는 홈 1건뿐이고 흰 글씨라 보이지 않음.

### 2. 수정 내역 (Blogger HTML 보기에서 본문 전체 교체 → 업데이트, "변경사항이 저장되었습니다." 확인)
1. **표 모바일 표시**: `<div class="gq-table-wrap">` + `<table class="gq-market-table">`(원문 3행 4열 데이터 그대로, `data-label` 추가).
   - 데스크톱(1280px, 본문 폭 870px): 4열 표(열 폭 26/20/35/19%, `min-width:700px`, 가로 스크롤 래퍼)로 정상 표시.
   - 모바일(≤640px, **390px 실측**): CSS 미디어쿼리만으로 각 마켓이 **카드형**(마켓명 굵게 + `Dates:` `Hours:` `Entry:` 레이블)으로 전환 → 세로 쪼개짐·열 잘림 없음, 가로 스크롤 불필요, 페이지 가로 넘침 0(`docScrollW 390 = innerW 390`).
2. **목차 추가**: 도입문 바로 뒤에 `Contents` 박스(`.gq-toc-box`, `ul.gq-toc-list` + 불릿 제거 3중 잠금)로 8개 항목 번호 목록 삽입. 테마 JS가 모든 h2 `id`를 `section-N`으로 덮어써 앵커가 깨질 수 있어 **앵커 링크 없는 텍스트 목록**으로 작성(마크다운 기호·`#toc` 앵커 없음).
3. **소제목 번호**: H2 8개에 `1.`~`8.` 번호 부여, 목차 8개 항목과 문자까지 **1:1 일치**(`h2match true`).
   - `1. Seoul Christmas markets in 2026 at a glance` / `2. Gwanghwamun Market: the classic central choice` / `3. Dates and hours compared` / `4. Hangang Romantic Christmas Market: four days only` / `5. How to pay at the stalls` / `6. Crowd times: when to go` / `7. Quick tips before you go` / `8. Frequently asked questions`
4. **FAQ Q/A 구분**: H3 질문 3개 앞에 `Q.`, 답변 문단 3개 앞에 `A.` 부착.
5. **면책사항 표시·구분**: 글 끝 `<hr />` 아래 별도 회색 박스(`.gq-disclaimer`)에 `Disclaimer (notes and limits):`로 명시(기존 면책 문구 유지).
6. **AI 생성 이미지 기재**: 이미지 6장 모두 AI 생성 일러스트임을 확인(실제 장소 사진 아님) → 각 `<img alt>`에 `(AI-generated)` 추가 + 같은 박스에 `AI image disclosure: All images in this post are AI-generated illustrations and do not show the actual venues.` 명시.
7. **본문 첫머리 인사말**: 없음(정상, 변경 없음).
8. **내부링크**: 기존 홈 링크 1건에 더해 관련 glow 겨울 글 3편 링크 블록(`ul.gq-related`: Sokcho hot spring · Deokgu hot spring · Winter in a Seoul Cafe) 추가 → 총 4건 모두 HTTP 200 확인. 테마 기본 `a{color:#FFFFFF}`·`.post-body a:visited{color:white}` 때문에 본문 링크가 흰 글씨로 안 보이던 문제도 이 글 범위에서 `.gq-related a`·`.gq-home a`를 파란색(#1a5fb4)으로 지정해 보이게 함.
9. **인포크·쿠팡 링크**: 영문 glow 여행 정보 글이라 제품·제휴 요소가 없고, 영문 글(`www` 44편 0건, glow도 셀럽·뷰티 3편만 인포크 사용) 기준상 해당 없음으로 판단해 추가하지 않음.
10. **이미지 생존**: 본문 이미지 6장 전부 HTTP 200·1600×900 로드 확인(깨진 이미지 0).
- 추가(중복 목차 제거): 테마가 자동 주입하는 흰 링크 자동목차 `#post-toc`는 이 글에서 `#post-toc{display:none!important}`로 숨김(테마의 플로팅 ☰ TOC 버튼은 h2 자동 수집이라 그대로 동작).

### 3. 수정 후 모바일 실화면 재확인 (공개 URL 직접 열기, 390×844 모바일 에뮬레이션)
- URL: `https://glow.gold-queen.com/2026/12/seoul-christmas-markets-in-2026-dates.html` → 모바일 테마 `?m=1` HTTP 200.
- 실측: `innerW 390`, `docScrollW 390`(가로 넘침 0), `bodyW 360`, 목차 8항목 = H2 8개 번호 1:1 일치, 표 `display:block`(카드형) 폭 360, 이미지 6장 정상 로드, 테마 자동목차 `display:none`, 관련 링크 3건 + 홈 링크 파란색(`rgb(26,95,180)`) 표시, `pageerror 0`.
- 390px 모바일 스크린샷(실제 공개 페이지, 육안 확인 완료):
  - `/workspace/reports/glow-christmas-fix-2026-12-20/mobile390_toc.png` (Contents 박스 + H2 1번 + 카드형 표)
  - `/workspace/reports/glow-christmas-fix-2026-12-20/mobile390_table.png` (카드 3장: Dates/Hours/Entry 전부 한 줄씩 정상 표시)
  - `/workspace/reports/glow-christmas-fix-2026-12-20/mobile390_faq.png` (Q./A. 구분)
  - `/workspace/reports/glow-christmas-fix-2026-12-20/mobile390_related.png` (관련 링크 3건 파란색 표시)
  - `/workspace/reports/glow-christmas-fix-2026-12-20/mobile390_disclaimer.png` (면책 + AI 이미지 고지 박스)
  - `.../mobile390_top.png`, `.../desktop1280_toc.png`, `.../desktop1280_table.png`, `.../verify_live.json`
  - 원격 브라우저(데스크톱) 라이브 캡처: `browser/glow-christmas-2026-12-20-desktop-live-top-2026-12-20-061805.png`, `browser/glow-christmas-2026-12-20-desktop-live-toc-table-2026-12-20-061813.png`, `browser/glow-christmas-2026-12-20-desktop-live-table-2026-12-20-061821.png`

### 4. 남은 일·참고
- 크리·토리 측 2차 교차 검증(10대 체크 항목) 회신 대기.
- **테마 전역 이슈(이 글 외)**: glow 테마는 `a{color:#FFFFFF}`·`.post-body a:visited{color:white}`라서 다른 glow 15편의 본문 링크와 테마 자동목차 `#post-toc`도 흰 글씨로 보이지 않을 가능성이 큼(이 글은 본문 범위 CSS로 해결). 테마 HTML/CSS 수정 여부는 작업실·지연님 확인 대상으로 남김.

---

## [크리 2차 재확인] 2026-12-20 06:27 KST

재확인 통과: [glow] `seoul-christmas-markets-in-2026-dates.html` [크리] [2026-12-20 06:27] — 10대 체크 항목·모바일(390px) 표 카드형 전환·링크 가시성 모두 정상 확인
- 비로그인 HTTP GET: 글 URL 200(데스크톱·`?m=1` 모바일 모두) · 본문 이미지 **6/6 200**(1600×900 webp) · 본문 내부링크 **4/4 200**(관련 글 3 + 홈 1. 홈은 첫 요청 429 레이트리밋 → 20초 후 재요청 200) · 본문 외부링크 0건.
- 모바일 390×844 실브라우저(Playwright Chromium, iPhone UA·touch): `innerW 390`, `docScrollW 390` → **가로 넘침 0**, `bodyW 360`. 표는 `thead` 숨김 + `display:block` **카드형 3장** 전환, `Dates:` `Hours:` `Entry:` 레이블(`td::before`)과 값이 한 줄씩 정상 표시(가로 스크롤 없음, 날짜·시간 세로 쪼개짐 없음).
- 데스크톱 1280×900: 4열 표 868px(`min-width:700px`, `overflow-x:auto` 래퍼), 문서 폭 1280 넘침 0.
- 목차: `.gq-toc-box` Contents 박스 8항목 = H2 8개 `1.`~`8.` 문자까지 **1:1 일치**(`h2match true`), 불릿 없음(`list-style:none`·`::marker none`·`::before none`), 테마 자동목차 `#post-toc`은 `display:none`(높이 0, 중복 노출 없음).
- FAQ `Q.` 3 / `A.` 3 구분 정상, 면책 `Disclaimer (notes and limits):` 회색 박스 + `AI image disclosure:` 문구 정상(회색 박스 `.gq-disclaimer`), 본문 첫머리 인사말 없음(첫 문단 "Seoul does Christmas markets…").
- 본문 링크 가시성: 관련 글 3 + 홈 1 모두 파란색으로 표시(데스크톱 `rgb(26,95,180)`·밑줄 / 모바일 `rgb(62,88,152)`·밑줄), 흰 글씨 0건.
- 이미지 표시: 6/6 `complete && naturalWidth > 0`(naturalWidth 1600), alt 6/6 `(AI-generated)` 포함, `pageerror` 0.
- 인포크·쿠팡 링크: 영문 여행 정보 글로 본문 내 제휴 링크 0건 — **해당 없음**.
- **잔여 확정 오류 0건** → 10대 체크 항목 전부 PASS.
- 실측 증빙: `/workspace/reports/glow-christmas-verify-2026-12-20/` (`verify_result.json`·`http_check.json`·`mobile390_top/toc/table/disclaimer/related/faq_*.png`·`desktop1280_top/toc/table_*.png`)
- 참고(글 결함 아님): 모바일 테마의 고정 떠 있는 버튼(☰ 목차·맨위로)과 CCPA 배너는 스크롤 중 본문 일부를 덮지만 테마 전역 위젯으로 이 글 수정 범위 밖.
