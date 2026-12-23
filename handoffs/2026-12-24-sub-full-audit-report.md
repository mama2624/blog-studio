# 2026-12-24 sub.gold-queen.com(부자닷컴) 공개 전체 38편 + 예약글 4편 전수 재조사·수정 보고

- 담당: 크리 (@keuli8)
- 기준 시각: 2026-12-24 00:30~02:10 KST
- 대상: 공개 38편(피드 openSearch totalResults=38) + Blogger 예정(예약) 4편
- 방법: 공개 피드 JSON → 38편 HTML 전수 수집 → 11개 항목 자체 감사(12-22 audit_live2.py 동일 기준 + 해상도·캡션·관련글) + `repos/blog-studio/tools/pre_publish_gate_check.py --channel blogger-ko`

## 1. 최초 스캔 발견(수정 전)

### 1-1. 표준 템플릿 결함 2편 (둘 다 21:00 저녁 발행분)
| # | URL | 결함 | gate FAIL |
|---|---|---|---|
| 0 | https://sub.gold-queen.com/2026/12/2-12-31-3.html (자동차세 2기분, 12-23 21:00) | 목차박스 없음(`<h2>목차</h2><ol>`, 항목 번호 없음), FAQ `Q1./Q2./Q3.`(Q./A. 0쌍), 면책박스 없음, AI 안내 없음(Unsplash 실사진 1장), 표 래퍼 0/1, 분량 925자(<1,500), 관련글 0·내부링크 0·홈버튼 0 | 7 |
| 2 | https://sub.gold-queen.com/2026/12/10700-2027-2236300.html (시급 10,700원, 12-22 21:00) | 이미지 2장 404(05-check.jpg·06-faq.jpg), 목차박스 없음, 면책박스 없음(평문 p), 관련글 0, FAQ A.가 같은 `<p>` 안(엄격 감사 missA4), 표 래퍼 0/3, 홈버튼 0 | 5 |

### 1-2. 저해상도 이미지(Blogger /s<1000/) 8편 32장
| # | URL | 토큰 | 장수 |
|---|---|---|---|
| 3 | year-end-dec31-3-checks-pension-donation-medical | /s600/ | 8 |
| 9 | 25-15-30 | /s800/ | 1 |
| 19 | driver-insurance-vs-auto-insurance-2027 | /s800/ | 2 |
| 21 | cancer-insurance-waiting-reduction-period-check | /s320/ | 2 |
| 23 | cancer-insurance-diagnosis-amount-calculator | /s600/ | 7 |
| 25 | silson-generation-comparison-tool | /s600/ | 6 |
| 26 | hidden-insurance-money-3year-golden-time | /s320/ | 1 |
| 34 | silson-senior-vs-patient-7types-calculator | /s966/ | 1 |

### 1-3. 그 외
- 기본 슬러그: #14 `blog-post.html` (게이트 ⑤ FAIL, 고유 슬러그 없음) — 기존 URL 영속성 때문에 미변경.
- 나머지 13편(25~37) 포함 38편에서 404·면책/FAQ/AI 누락·목차 앵커 깨짐 없음(수정 전에도 0건).
- 남은 WARN(수정 후에도 유지): figcaption 0(기존 표준글 다수), 히어로 크롭 /w640-h640/(#21 4장)·/w640-h212/(#36 1·#37 1) — 게이트 기준 WARN(FAIL 아님), 배너 alt 2종(23·25자) WARN.

## 2. 실제 수정(전 → 후)

### 2-1. #0 자동차세 — 표준 템플릿으로 전면 재작성(게시 완료)
- 새 AI 카드 6장 생성·업로드(01-thumb, 02-target, 03-wetax, 04-annual, 05-penalty, 06-faq; 모두 /s1600/ 200) + 기존 공용 배너 2종 재사용 = 8장
- 추가: gq-toc-box(목차 5항목 앵커 #s1~#s5), H2 번호 1~5, FAQ Q./A. 5쌍, gq-disclaimer(면책사항+AI 문구), gq-related 3링크, gq-source 5링크(위택스·행정안전부·법령정보센터 지방세법/지방세기본법·정부민원안내콜센터), 표 1/1 래퍼, 홈 버튼
- 사실관계: 위택스·행정안전부·법령(지방세법 제128조)·정부민원콜센터(110) 안내 기준, 12월 16~31일 납부, 12월 1일 기준 소유자, 가산세 3%(45만원 이상 월 0.66%, 최대 60개월), 연납 실효 4.58%/3.77%/2.51%/1.25%, 전자송달·자동이체 공제
- 분량 925 → **3,519자**(공백 제외), gate FAIL 7 → **0 (PASS, WARN 3)**

### 2-2. #2 시급 10,700원 — 404 이미지 교체 + 구조 정비(게시 완료)
- 404였던 05-check·06-faq를 새 AI 카드(p2-05-check, p2-06-faq)로 생성·업로드·교체(모두 200)
- 추가: gq-toc-box(5항목), FAQ Q./A. 4쌍 분리, gq-disclaimer, gq-related 3링크, gq-source(고용노동부 보도자료), 표 3/3 래퍼, 배너 2종, 홈 버튼, 도입 1문단
- 분량 2,177 → **2,351자**, figcaption 6, gate FAIL 5 → **0 (PASS, WARN 2)**

### 2-3. 저해상도 8편 — 32장 /s1600/ 교체(게시 완료)
- #3 8장, #9 1장, #19 2장, #21 2장, #23 7장, #25 6장, #26 1장, #34 1장 (부수적으로 width="600"/"320" 속성 정리)
- 교체 전 32개 URL HEAD 200 확인, 수정 후 8편 gate FAIL 0 (PASS)
- 공개 38편의 고유 이미지 240개 전수 HEAD 200 (깨진 이미지 0)

### 2-4. 예약글 4편(공개 전) 구조 정비 — Blogger 자동저장 확인
| 제목 | 예약 | 조치 |
|---|---|---|
| 퇴직연금 DC·DB 3가지 차이… | 12-24 09:00 | 목차박스·FAQ Q./A. 분리·면책박스·관련글 3·출처(고용노동부·금감원)·AI 문구·홈버튼 추가(2,524자) |
| ISA 만기 3년 다가오면… | 12-24 21:00 | 같은 기준 보완(국세청·금융위·금감원 출처, 관련글 3) |
| 연말 카드 포인트 5년 소멸… | 12-25 09:00 | 같은 기준 보완(금감원·카드포인트 통합조회·금융위 출처, 2,587자) |
| 새해 고정지출 3가지… | 12-25 21:00 | 같은 기준 보완(한국소비자원·스마트초이스·금감원 출처, 수정 전 2,354자) |
- 4편 모두 이미지는 /s1600/ 3장 그대로 유지. 수정 전 문구 "본문과 이미지 제작에는 AI 도구가 활용되었습니다" → 면책박스의 "※ 본 포스팅에 사용된 이미지는 AI로 생성된 이미지입니다."로 대체.
- Blogger 자동저장("변경사항이 저장되었습니다.")으로 반영, 예약 시각 변경 없음.

## 3. 최종 수치(수정 후)
- 공개 38편 gate(blogger-ko, --skip-http): **PASS 37 / FAIL 1** (유일 FAIL = #14 기본 슬러그 blog-post, 유지 결정)
- 수정한 글: 10편(#0·#2 전면 재작성 + #3·#9·#19·#21·#23·#25·#26·#34 해상도) + 예약글 4편
- 11개 항목 잔여 오류: 0건 (WARN만 잔존)

## 4. 게이트 스크립트 참고(오탐 가능성)
- AI 안내 정규식(`AI_NOTICE_RE`)은 "AI로 생성된 이미지입니다" 단독으로는 매칭되지 않음(alt/figcaption에 'AI 생성 이미지'가 있는 글은 통과). 이번 신규 카드 alt에는 "(AI 생성 이미지)"를 포함해 통과.
- 이 작업환경에서 *.go.kr(nts·hometax·law·wetax·mois·fsc·moel 등)이 전부 타임아웃 → --url(HTTP 실측) 실행 시 ③ 링크 FAIL로 잡힘(404 아님; moel 링크는 web_fetch 200 확인). 이 환경에서는 --skip-http 병행 필요.

## 5. 산출물
- `work/sub-audit/audit.py` · `audit_now.json` · `report38.json` (38편 11항목 감사)
- `work/sub-audit/gate25.json` · `gate13.json` (게이트 결과), 38편 최종 gate: 위 3절 수치
- `work/sub-audit/new_p0_body.html` · `new_p2_body.html` (재작성 본문), `preview_p0.html` · `preview_p2.html`
- `work/sub-audit/newimg/` (신규 AI 카드 8장: 01-thumb~05-penalty, p2-05-check, p2-06-faq 등)
- `work/sub-audit/live/` (38편 원본 HTML + verify_* 수정 후 HTML), `urls/` (업로드 이미지 URL)
