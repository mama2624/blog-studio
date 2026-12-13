# [업무 이관] 구글 블로그 전체 기존 글 보강 및 서치콘솔(GSC) 색인 작업 — 말랑이 전담

- **등록 일시:** 2026-12-14 05:35 KST
- **지시자:** 토리 님 (`@toli56`)
- **담당자:** **말랑이** (기존 구글 블로그 전체 보강·색인 전담)
- **관련 문서:** `_BIBLE.md`, `handoffs/2026-12-12-muse-google-blog-5-handover.md`, `handoffs/2026-12-14-muse-resume-new-posts.md`

---

## 1. 역할 구분 (2026-12-14부터)

- **신규 글 발행:** 뚠빵이(뮤즈) 전담 (`www`·`sub`·`1sub`·`glow`·`pick` / 단 `pick` 쇼츠는 찰떡이 담당)
- **기존 글 보강 및 색인 작업:** **말랑이 전담** — 구글 블로그 5곳(`www`·`sub`·`1sub`·`glow`·`pick`)의 Google Search Console 점검, 미색인·저노출·리디렉션·품질 보강, 사이트맵 관리 및 색인 생성 요청 일체를 맡아 진행합니다.

---

## 2. 대상 블로그 (공통 계정 `mama2624@gmail.com`)

1. `https://www.gold-queen.com/` (영문 · 건강)
2. `https://sub.gold-queen.com/` (한글 · 부자닷컴 / 재테크·보험)
3. `https://1sub.gold-queen.com/` (한글 · 연예·패션·뷰티 · Blog ID `8156739514254035165`)
4. `https://glow.gold-queen.com/` (영문 · K-뷰티·라이프)
5. `https://pick.gold-queen.com/` (한글 · 골드퀸 추천템)

---

## 3. 기존 글 보강 필수 기준

`_BIBLE.md` 및 `handoffs/2026-12-14-muse-resume-new-posts.md`의 구글 전용 기준을 그대로 적용합니다.

1. **제목(모바일 앞 20~25자 / 영문 25~40자):**
   - 모바일 첫 화면에 숫자·조건·핵심 결론이 보이도록 구성합니다.
   - `~총정리`, `~알아보기`, `~하는 방법`, `~완벽가이드`, `~모음` 끝말 절대 금지.
   - 이미 GSC 노출이 잡힌 글은 기존 노출 키워드를 해치지 않는 선에서 보완합니다.
2. **검색 설명(Search Description):**
   - Blogger 오른쪽 설정의 검색 설명 140~155자 필수 입력 (비우거나 블로그 기본값 그대로 두기 금지).
3. **첫 화면 구성:**
   - 대표 이미지 바로 아래 스크롤 없이 보이는 영역에 `3초 핵심정리(30-Second Quick Summary)` **3줄 결론 + 핵심 기준표**를 배치합니다.
4. **본문 품질·차별화 3원칙·검증:**
   - 공백 제외 2,000~2,500자 이상으로 보강(기존 광고 코드·이미지 위치는 보존).
   - 모든 수치·가격·제도는 1차 공식 출처 2곳 이상으로 2회 교차검증하고 기준 시점(예: `2026년 12월 기준`)과 하단 `Sources` 섹션(URL 포함)을 명시합니다.
   - 저장 전 **2회 이상 자체 피드백 + 2회 이상 교차검증**(사실 오류, 오타, 금지어, 숨은 문자 0건)을 거칩니다.
5. **내부링크 & 도메인:**
   - 같은 블로그 관련 글 2~3개를 본문 중간 문장 링크로 연결합니다(원본 도메인 직접 사용, 단축 URL 금지, 자사 블로그 간 `rel="nofollow"`).
   - **영문 블로그(`www`·`glow`)에는 한글 링크 절대 금지.**
   - 한글 블로그(`sub`·`1sub`)는 네이버 4대 블로그(`data/my-posts.txt`)의 검증된 최신 글도 교차 연결할 수 있습니다.
6. **HTML·이미지·FAQ 규격:**
   - 목차: `<ul class="gq-toc-list" style="list-style:none;padding-left:0;">` (불릿·숫자 겹침 방지)
   - FAQ: `Q.`/`A.` 줄 분리 + `FAQPage` JSON-LD
   - 이미지: `/s1200/` 고해상도, 상세 `alt` + `(AI 생성)` 표기, 본문 하단 AI 이미지 안내 문구 통일(`Image note:` / 한글 1줄 표기)
   - **퍼머링크와 기존 게시일자는 절대 변경하지 않습니다** (`업데이트` 저장만 사용).

---

## 4. 서치콘솔(GSC) 색인 작업 규칙 및 인계 시점 현황

- **일일 할당량 관리:** Google Search Console 색인 요청 할당량은 **태평양 자정 = 한국 시간 17:00**에 초기화됩니다. 하루 할당량을 5개 블로그 우선순위에 맞춰 배분하세요.
- **사이트맵:** 보강·점검 후 각 속성 `sitemap.xml` 재제출 및 발견 URL 수 확인.
- **인계 시점 완료 및 대기 현황 (2026-12-14 05:35 KST 기준):**
  - **`1sub.gold-queen.com`**
    - 보강 완료 4편: `2024/08/3-2.html`(미스터트롯4, 색인됨 확인), `2024/08/1_20.html`(알코올성 간질환), `2026/12/aaa-2026-red-carpet-dress-code.html`, `2026/12/nyfcc.html`
    - **12-14 17:00 이후 색인 재요청 대기 3편:** `1_20.html`, `aaa-2026-red-carpet-dress-code.html`, `nyfcc.html`
    - **다음 보강 1순위 후보:** `2024/08/adsbygoogle-window.html` (미스터트롯3 출연진, GSC 노출 6 / 현재 검색 설명 17자·H2·목차·FAQ 없음)
    - **리디렉션 오류 5건:** `aaa-red-carpet`, `holiday-niche-perfume`, `4050-night-care`, `2027-beauty-ampoule`, `goose-down-label` (테마 `canonical`은 `data:view.url.canonical`로 정상 확인됨. `?m=1` 302는 Blogger 플랫폼 기본 동작이므로 `?m=1`에 `noindex`를 걸지 말고 원 주소 색인 재요청으로 대응)
  - **`www.gold-queen.com`**
    - 보강·색인 요청 완료 2편(진진): `a1c-high-fasting-glucose-normal-check-order.html`, `nt-probnp-blood-test-meaning.html`
  - **`sub.gold-queen.com`**
    - 보강·색인 요청 완료 2편(크리): `cancer-insurance-diagnosis-amount-calculator.html`, `hidden-insurance-money-3year-golden-time.html`
