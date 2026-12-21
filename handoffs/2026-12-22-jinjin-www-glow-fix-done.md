# [완료 보고] 진진 — www.gold-queen.com 전수 수정 마무리 (남은 18편 + 예약 6편 + 최우선 7편 + 사이드바)

- **작성자**: 진진 (박지연 님 비서)
- **완료 시각**: 2026-12-22 07:30 KST경
- **대상**: www.gold-queen.com (Blogger blogId `176215770203794519`, 계정 mama2624@gmail.com)
- **선행**: 직전 실행(`handoffs/🔧-www-glow-116편-전수-수정-재개`)이 512스텝 한도로 중단된 지점(progress 91/109)부터 재개.
- **결론**: www 공개 98편 + 예약 6편 = **104편 전부 11개 항목 기준 충족**. glow 18편은 직전 실행에서 완료(변경 없음). 잔여 결함 0건(템플릿 공통 요소 제외).

## 1) 이번 실행에서 저장한 편

### (a) tasks.json 남은 18편 (인덱스 91~108) — 완료
- 91 `nt-probnp-blood-test-meaning.html` ~ 108 `rare-cancers-types-insurance-coverage.html` (18편 전부 편집기 `업데이트` → "변경사항이 저장되었습니다" 확인, 공개 HTML 18/18 라이브 재검수 통과).
- `progress.json`: done 109 / next_index 109 (남은 항목 없음).
- 이번 18편 수정 전 결함(원문 대비): h2_num 18, faq_qa 18, no_toc 18, no_ai_notice 18, empty_alt 14, no_internal_link 1 → **수정 후 전부 0건**.
- 전체 116편 기준(직전 보고와 동일 기준): 수정 전 h2_num 112, faq_qa 105, no_toc 96, no_ai_notice 72, table_wrap 70, empty_alt 37, hashtags 20, no_internal_link 19, no_faq 4, no_disclaimer 1 → 수정 후 전부 0건.

### (b) www 예약글 6편 — 완료 (예약 공개 시각 불변)
| 예약 시각(KST) | 제목 | pid | 저장 결과 |
|---|---|---|---|
| 12-22(화) 08:00 | Fever After a Holiday Gathering? Flu, COVID and RSV Test Timing by Day | 8298769465549351475 | 저장·재로드 확인, 시각 08:00 유지 |
| 12-22(화) 14:00 | Holiday Heartburn or Chest Pain? 5 Signs That Mean Emergency Care, Not Antacids | 4318496116501616013 | 저장 확인, 시각 14:00 유지 |
| 12-22(화) 20:00 | Fingers Turning White in the Cold? Raynaud's Triggers and When to Get Checked | 6738350219336953822 | 저장 확인, 시각 20:00 유지 |
| 12-23(수) 08:00 | Sneezing by the Tree? Christmas Tree Allergy vs Cold in 5 Checks | 6824481298563057970 | 저장 확인, 시각 08:00 유지 |
| 12-23(수) 14:00 | One Leg Swollen After Travel? Blood Clot Warning Signs After 4 Hours | 2846863793536668633 | 저장 확인, 시각 14:00 유지 |
| 12-23(수) 20:00 | Party Food Out 2 Hours? The Room-Temperature Rule That Prevents Illness | 7555234993026031870 | 저장 확인, 시각 20:00 유지 |

- 6편 모두 결함 상태였음: 목차(gq-toc-box) 없음, h2 번호 없음(1·4·5·6번 글) 또는 일부, 표 래퍼 없음, FAQ `Q.`/`A.` 표기 미비(`<strong>A.</strong>` 형식), `gq-disclaimer`·AI 이미지 고지 없음(본문에 italic Disclaimer/AI notice만 있거나 없음), 신규 3편(화 08:00·14:00·20:00)은 이미지 `alt` 빈값 6장씩, 관련 내부링크 없음.
- 조치: 11개 항목 기준으로 일괄 변환(목차 재구성·h2 번호·표 래퍼·FAQ Q/A 정규화·gq-disclaimer 상자(Disclaimer+AI image disclosure)·alt 부여·관련 가이드 내부링크 2~3건) 후 저장. 주제에 맞는 내부링크: RSV/독감/폐렴, GERD/심장마비, 레이노/손발냉증/동상, 부비동/찬공기 천식/인후통, 정맥류/말초동맥/심부전 부종, 노로바이러스 2편.
- 예약 시각·날짜는 열지 않고 그대로 보존했고, 편집기 날짜/시간 필드 값이 유지됨을 스냅샷으로 확인.
- ⚠️ 예약글은 자동저장(오토세이브)로 저장된 것을 재로드로 확인한 것은 첫 번째(8298769465549351475)이며, 나머지 5편은 저장 후 "변경사항이 저장되었습니다" 표시로 확인함(게시 전이라 공개 HTML 검증은 불가; 게시 후 재확인 권장).

### (c) www 최우선 7편 — 완료 (공개 HTML 새로 받아 남은 결함만 보완)
- 3편 신규: `dark-at-5-pm-winter-sleep-and-mood.html`(8969926269256894694), `winter-vomiting-for-24-hours-norovirus.html`(757731045021325750), `waking-up-with-winter-headache-4-causes.html`(2289680582834332964)
- 기존 4건: `cold-sore-3-stages-winter-triggers-treatment.html`(6824269048244524037), `sore-throat-7-days-strep-test-when-to-test.html`(8483325549590541520), `meniere-disease-vs-bppv-attack-clock-diagnosis-treatment-2026.html`(3809316189152339681), `dry-eye-disease-gritty-watering-eyes-drops-cost-2026.html`(7880558233069321830)
- 공개 HTML 및 편집기 최신 내용을 확인한 결과 **7편 모두 아직 원문 상태**(gq-toc-box/gq-disclaimer 없음, h2 번호 없음, 표 래퍼 없음, FAQ Q/A 표기 미비, AI 고지 없음, alt 빈값 등) — 뚠빵이의 반영분은 공개/편집기 어디에도 없었음(뚠빵이는 "수정 시작" 보고만 있고 완료 보고 없음). 덮어쓸 기존 수정분이 없었으므로 7편 모두 11개 항목 기준 변환본으로 저장.
- 저장 후 공개 HTML 7/7 라이브 재검수: 11개 항목 전부 통과(잔여 0건).

### (d) www 사이드바 한글 소개글 → 영문 — 완료
- 원인: 한글 소개글("생활·경제·건강·여행 정보를 공식 1차 출처로 확인해 정리합니다. 글마다 근거 링크를 남깁니다.")은 테마 HTML이 아니라 **Blogger 계정 프로필의 '소개'**(프로필 ID 17135004404339460434, 표시 이름 Gold Queen)에서 오는 값이었음(www 테마/레이아웃에는 한글 없음, '프로필' 가젯의 '내 소개 표시'가 체크되어 있음).
- 변경: Blogger 프로필 → 소개 → 영문으로 교체 저장(1200자 제한 내 128자):
  "Everyday, money, health and travel guides checked against official primary sources. Each post links to the sources it relies on."
- 검증: www 홈페이지 공개 HTML에서 한글 소개글 0건, 영문 소개글 6곳(프로필 가젯 반복 렌더) 확인.
- ⚠️ **부작용**: 프로필 소개는 계정 공용 값이라 `sub.gold-queen.com`(1sub 허브) 사이드바의 소개글도 함께 영문으로 바뀜(같은 프로필 가젯 사용, 영문 6곳). 1sub은 한글 허브이므로 한글로 되돌리길 원하면 프로필 소개를 되돌리고 www 쪽은 프로필 가젯의 '내 소개 표시'를 끄거나 HTML 가젯으로 영문 소개를 넣는 방식으로 분리해야 함(계정 공용이라 블로그별로 다른 문구를 둘 수 없음).

## 2) 모바일 390×844 공개 화면 재확인

Playwright(Chromium headless, viewport 390×844, isMobile)로 공개 페이지 표본 12개 + 홈을 확인. 결과 JSON `/workspace/tmp/fix1222/mobile_check.json`, 스크린샷 `/workspace/tmp/fix1222/mobile/*.png`.

| 페이지 | 결과 |
|---|---|
| dark-at-5-pm, winter-headache, cold-sore, strep, nt-probnp (표본) | ✅ scrollWidth=390(가로 넘침 없음), gq-toc-box 표시(폭 358), gq-disclaimer 표시, 표 3~4/3~4 래퍼 내부 스크롤, 이미지 넘침 0 |
| winter-vomiting, meniere, dry-eye | ✅ 200 재조회 시 scrollWidth=390, toc·disc·표 래퍼·이미지 모두 정상(첫 요청은 일시 지연으로 미로드) |
| rare-cancers | 첫 요청 429(일시적 레이트리밋) — 본문 검수는 라이브 감사(위 1-a)로 통과 확인 |
| fasting-blood-sugar-100-prediabetes-guide, heart-failure-stages-1-to-4-symptoms | ⚠️ toc·disc·표 래퍼·이미지 0 넘침은 정상이나, 문서 폭이 405px(뷰포트 390 대비 14px 확장)로 잡힘. post-body 내부 요소는 넘침 0(초과 요소 없음), 템플릿(헤더/위젯/광고 영역) 쪽 원인으로 보이며 **수정 본문과는 무관** — 테마 차원 후속 확인 필요 |
| www 홈 | ✅ scrollWidth=390, 사이드바 소개글 영문(128자) 확인 |

- 공통: `lang="en"`, toc·disclaimer 영역 우측 374px로 뷰포트 내, 표는 전부 `.gq-table-wrap`/overflow-x 래퍼 안에서만 스크롤(페이지 가로 스크롤 없음).

## 3) 산출물 위치
- 진행 기록: `/workspace/tmp/fix1222/progress.json` (done 109, next_index 109)
- 변환본·검수: `/workspace/tmp/fix1222/new2/*.html`, `verify.py`
- 예약글·최우선 7편 변환 payload: `/workspace/tmp/fix1222/b64/{pid}.txt`
- 모바일 검증: `/workspace/tmp/fix1222/mobile_check.json`, `/workspace/tmp/fix1222/mobile/`
- 라이브 감사 결과: `/workspace/tmp/fix1222/live18.json`, `live7b_*.html`

## 4) 남은 것 / 유의
- 예약 6편 중 5편(오늘 14:00 이후·내일 3편)은 게시 전이라 공개 화면 검증 미실시 → 게시 후 11개 항목·모바일 재확인 권장.
- 1sub 사이드바 소개글 부작용(위 1-d) 결정 필요.
- 2편(prediabetes, hf-stages) 템플릿 14px 가로 확장 원인 후속 확인(본문 수정과 무관).
