# ✍️ 티스토리 12-27 분량 사전 제작·임시저장 보고 — in 2편 · gq 3편 (토리 @toli56)

지시: `handoffs/✍️-12-27-티스토리-in-2-gq-3-사전-제작/plan.md` (롤링 사전 제작 원칙, `scheduled-actions/📧-insurewise-보험-5편-메일-발송/action.md`)
상태: **5편 제작·자체 검수·Drive 업로드·가이드·ZIP·백업 메일 2통·HTTP/모바일 검증 완료 / 티스토리 임시저장 5편 완료(08:27~08:50 KST, in 14→16개 · gq 13→14개) / 공개 발행·예약·기존 공개글 수정 없음**
검수 게이트: `2026-12-25-tistory-review-exception.md`에 따라 토리 티스토리는 찰떡이·말랑이 검수·승인 게이트 예외 — 자체 검수 완료 후 바로 보고.

---

## 0. 요약

- 브라우저: `in-gold-queen.tistory.com/manage/newpost`에서 `in` 2편, `gold-queen.tistory.com/manage/newpost`(= gq.gold-queen.com)에서 `gq` 3편을 HTML 모드에 붙여넣기(줄바꿈 제거 1줄 버전, 클립보드 writeText → CodeMirror 붙여넣기) → 기본모드 복귀(사진·표·목차·FAQ·배너·출처·면책·AI 문구·태그·`FAQPage` JSON-LD 렌더 확인) → `임시저장` 클릭.
  - 로그인: in 세션 만료 → 카카오 간편로그인(mama2624@nate.com 안산비전/박지연) 재인증 후 진행. gq는 세션 유지. DKAPTCHA 없음.
  - 새 글 작성 시 Tistory "이어서 작성하시겠습니까?"(이전 자동복구분) 대화상자는 모두 취소(새 글로 시작).
- 임시저장 목록 확인:
  - `in` (카테고리 `보험` 2편): **임시저장 총 16개** (오늘 2편 + 기존 14편). 스크린샷 `work/in-insurance-2-2026-12-27/screenshots/tistory-in-draft-list-2026-12-27.png`
  - `gq` (카테고리 `경제`·`경제`·`생활정보` 3편): **임시저장 총 14개** (오늘 3편 + 기존 11편). 스크린샷 `work/gq-finance-3-2026-12-27/screenshots/tistory-gq-draft-list-2026-12-27.png`
    - 화면 임시저장 개수 흐름: 시작 13개 → post1 저장 후 12개 → post2 후 13개 → post3 후 14개. 시작 13개에는 이전 세션 자동복구분 1건이 포함돼 있었고, '이어서 작성' 취소 후 새 글 저장으로 정리됨. 목록 실측 최종 14건은 12-26 목록의 기존 11편(주택임대·연금소득세·프리랜서 외 8편)이 그대로 유지된 상태임을 확인.
- HTML 모드 CodeMirror 값 길이·체크섬 대조(원본 `post_tistory.html` 줄바꿈 제거본과 5편 모두 일치): in1 12,506자(119725442)·in2 11,717자(116747230)·gq1 11,291자(119620441)·gq2 11,674자(127635417)·gq3 11,337자(120597124).
- 태그는 본문 해시태그와 일치: in 2편 각 5개, gq 3편 5·6·5개.
- 자체 검수 중 gq post1 본문 오타 1건(`2026년 기부분터` → `2026년 기부부터`)을 발견해 재빌드·재붙여넣기·재저장(체크섬 119620441 일치) 완료.

---

## 1. 2026-12-27 분량 5편

### in.gold-queen.com (InsureWise) — 실전 보험 2편, 카테고리 `보험`

| 편 | 제목(검색형: 메인키워드+자동완성+연관+세부+1초훅) | 제목 | 공백제외 | H2 | 표 | FAQ | 이미지 | 내부링크 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| post1 | 산정특례 등록 암 5%·희귀질환 7%, 확진 30일 넘기면 신청일부터 | 38자 | 2,492자 | 5 | 1(4열) | 3 | 8(6 AI+2 배너) | 3 |
| post2 | 육아휴직급여 2026 첫 3개월 250만 원, 부모 함께면 450만 원·7개월 160만 원 | 50자 | 2,497자 | 5 | 1(4열) | 3 | 8(6 AI+2 배너) | 3 |

### gq.gold-queen.com (골드퀸) — 재테크·절세 3편, 카테고리 `경제`·`경제`·`생활정보`

| 편 | 제목(검색형: 메인키워드+자동완성+연관+세부+1초훅) | 제목 | 공백제외 | H2 | 표 | FAQ | 이미지 | 내부링크 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| post1 | 고향사랑기부제 10만 원이면 세금 10만 원·답례품 3만 원, 20만 원은 44% 공제 | 48자 | 2,274자 | 5 | 1(4열) | 3 | 7(6 AI+1 배너) | 3 |
| post2 | 노란우산공제 소득공제 600만 원, 사업소득 4천만 원이면 최대 99만 원 절세 | 44자 | 2,326자 | 5 | 1(4열) | 3 | 7(6 AI+1 배너) | 3 |
| post3 | 두루누리 사회보험료 80% 지원, 월보수 270만 원 미만이면 3년 765만 원 | 44자 | 2,245자 | 5 | 1(4열) | 3 | 7(6 AI+1 배너) | 3 |

- 제목 순서(`2026-12-23-title-order.md`): 5편 모두 `메인키워드 + 자동완성 + 연관 + 세부(숫자) + 1초훅`, AEO 질문형·숫자·3초 핵심정리 첫 줄 숫자 답변, 조건(확진 30일·부모 함께·7개월 / 20만 원 44% 공제 / 사업소득 4천만 원 / 월보수 270만 원 미만)을 제목에 명시.
- 이미지·목차 기준: 편당 대표 썸네일 1장(반타블랙 `#000100` 패널) + H2별 1장 1:1(5장), 목차 `div.gq-toc-list > div` `1.`~`5.` = 번호 H2 문구 1:1 일치, 앵커·`ul/li` 미사용, 모든 alt에 `(AI 생성)` 표기, 콘택트시트 5장 눈 검수 완료(얼굴 없음·한글 문구 렌더 확인).
- 공신력 1차 출처(실측 200, 블로그·카페 등 비공식 출처 0):
  - in post1 — 보건복지부 고시 제2026-243호(본인일부부담금 산정특례에 관한 기준, 2026. 11. 30. 개정·2026. 12. 1. 시행, law.go.kr), 건강보험심사평가원 고시 개정 안내(희귀 10%→7%), 국민건강보험공단 산정특례 제도 안내, 국민건강보험법 제44조
  - in post2 — 고용보험법 제70조(육아휴직 급여), 고용보험법 시행령 제95조·제95조의3(부모함께·한부모 특례), 정부24 보조금24 육아휴직급여, 고용노동부 1350 육아휴직급여 상한·감액 안내
  - gq post1 — 행정안전부 고향사랑기부제 안내, 대한민국 정책브리핑(2025. 12. 26.), 조세특례제한법 제58조, 고향사랑 기부금에 관한 법률 제8조
  - gq post2 — 중소기업중앙회 노란우산 안내(kbiz.org), 노란우산 소득공제 안내(8899.or.kr), 노란우산 가입대상·업종별 매출 기준(yumam.kbiz.or.kr), 조세특례제한법 제86조의3, 중소기업협동조합법 제115조
  - gq post3 — 4대사회보험 정보연계센터 두루누리 사회보험료 지원(2026년 기준), 고용노동부 2026년 두루누리 사회보험지원사업 운영지침(2026. 6. 10.), 정부24 보조금24, 국민연금법 제100조의3
- 중복 방지: in/gq/blog/sub sitemap(12-27 수집본), `my-posts.txt`, `notes.md`(12-15~12-26 누적 60편+), 크리 님 측 12-21~12-26 확정 목록과 12-27 `sub`·`www`·`1sub`·`glow` 주제(실손 청구 기한 3년, 자동차보험 마일리지 등), 12-26 확정 6주제 전부 제외.
- 11개 체크 항목 + 공신력 1차 출처: 5편 전부 통과(금지어 0, `~습니다` 0, `~에요/~이죠` 문체, 숨은 문자 0, 3초 핵심정리 5줄, FAQ 3문 `Q.`/`A.` + `FAQPage` JSON-LD, 면책 회색 박스, AI 문구, 첫머리 인사말 없음, 내부링크 3개, 배너 순서 FAQ → (in) 실손 계산기 → link.gold-queen.com → 맺음말 → 출처 → 면책 → AI 문구 → 해시태그 → JSON-LD).
- 내부링크: in post1 `sub_rare`·`in_stroke`·`in_surgery` / in post2 `sub_child`·`nv_maternity`·`nv_ei2027` / gq post1 `sub_donation`·`sub_dec31`·`nv_donation` / gq post2 `nv_yellow`·`gq_midout`·`nv_income_tax` / gq post3 `nv_ei2027`·`nv_minwage`·`gq_ei_history` — 전부 원본 도메인, HTTP 200.

---

## 2. 검증 수치

- **HTTP 200 (고유 URL)**: `in` 34/34=200 (`http_check.txt`: post1 img 8·link 9, post2 img 8·link 9) / `gq` 46/46=200 (img 7×3, link 8·9·8). 합계 80/80=200, BAD 0.
- **390px Playwright 실렌더**(headless Chromium): 5편 모두 `scrollWidth=390=clientWidth`, 표 354px=래퍼 354px (넘침 없음). 스크린샷 `screenshots/table-390-post*.png`, `preview-390-post*.png`.
- **Drive(공개 업로드, `anyone` reader)**:
  - in: `티스토리-2026-12-27-in2` → 폴더 ID `1cFKyBWRARxmeA88FPiJSxNwUc-sUmb-5` (이미지 12장, `lh3.googleusercontent.com/d/{ID}=w1200` 치환 후 전 URL 200)
  - gq: `티스토리-2026-12-27-gq3` → 폴더 ID `1eCXP5qVWBM5XWx1zp28VvZBgQUSFyfE0` (이미지 18장, 전 URL 200)
- **백업 메일** (`gog gmail`, mama2624@gmail.com → mama2624@nate.com, SENT 확인):
  - in: 메시지 ID `1a2aa809e53072b5` (thread `1a2aa806daa586fa`, draft `r-3437902128445147750`) — 첨부 `in-insurance-2-copy-guide.html`(85,181B), `in-insurance-2-images-2026-12-27.zip`(5,087,372B)
  - gq: 메시지 ID `1a2aa80fd960d0f9` (thread `1a2aa80cdc6393e6`, draft `r3191204521505587261`) — 첨부 `gq-finance-3-copy-guide.html`(120,178B), `gq-finance-3-images-2026-12-27.zip`(8,411,658B)
- **6대 게이트 체크** (`work/blog-studio/tools/pre_publish_gate_check.py`, `--channel tistory`, 결과 파일 `work/*/gate_check.txt`):
  - in 2편: ③ 링크·출처 HTTP 200 PASS(이미지 8/8·링크 9/9 ×2) / ④ PASS / ⑤ PASS(임시 슬러그 인자) / ⑥ PASS(2,492·2,497자) / ② FAIL 2건(스크립트 앵커 목차·H2=목차수 기대 ↔ 티스토리 `div.gq-toc-list` 기준 차이, 12-24~12-26과 동일) / ① WARN 10. 판정 FAIL 2·WARN 10 exit 1.
  - gq 3편: post1 FAIL 2·WARN 8(③ PASS 이미지 7/7·링크 8/8), post3 FAIL 2·WARN 8(③ PASS 이미지 7/7·링크 8/8). **post2는 ③에서 kbiz.or.kr·8899.or.kr·yumam.kbiz.or.kr 3개 URL이 재실행 시점(08:55~09:05)에 URLError: timed out으로 FAIL 3**(FAIL 5·WARN 8) — 같은 3개 URL은 08:20 `http_check.txt`에서 200 실측, 이미지 7/7은 재실행도 200. gate_check.txt에 주석으로 기록.
  - 게이트 ② FAIL은 12-24~12-26과 같은 기준 차이(11개 항목은 전부 통과), 판정 exit 1은 그 때문이며 임시저장 인계에는 영향 없음.
- **워크스페이스 산출물**: `work/in-insurance-2-2026-12-27/`(post1·post2·copy-guide·zip·QA.md·http_check.txt·gate_check.txt·screenshots·mail), `work/gq-finance-3-2026-12-27/`(post1~3·copy-guide·zip·QA.md·http_check.txt·gate_check.txt·screenshots·mail)

---

## 3. 남은 일

- 검수 게이트: `2026-12-25-tistory-review-exception.md`에 따라 찰떡이·말랑이 검수·승인 없이 자체 검수 완료 후 보고함.
- 공개 발행·예약 없음 — 발행·예약은 사용자가 DKAPTCHA 통과 후 직접 진행.
- `scheduled-actions/📧-insurewise-보험-5편-메일-발송/notes.md` 이력 갱신은 건드리지 않았습니다(메인 몫).
- 사용자 보고: 5편 임시저장 완료(in 16개·gq 14개), 공개 발행·예약 없음.
