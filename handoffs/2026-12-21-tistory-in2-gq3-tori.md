# ✍️ 티스토리 정기 제작 — in 2편 · gq 3편 (2026-12-21 08:00 루틴, 토리 @toli56)

지시: `handoffs/✍️-티스토리-12-21-in-2-gq-3-제작-임시저장/plan.md` (2026-12-21 08:00 KST)
상태: **5편 제작·티스토리 임시저장·백업 메일·작업실 보고 완료** (공개 발행·예약은 하지 않음 — DKAPTCHA는 사용자 몫)

---

## 1. 당일 제작·임시저장 5편

### in.gold-queen.com (InsureWise) — 보험 2편, 카테고리 `보험`

| 편 | 제목 | 제목 길이 | 공백제외 | H2 | 표 | FAQ | 이미지 | 내부링크 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| post1 | 보험 가입 2년 지나 자살하면 보험금 나오나요? 재해사망보험금은 갈려요 | 39자 | 2,462자 | 5 | 1(3열) | 3 | 8(6 AI+2 배너) | 3 |
| post2 | 유전자 검사 받으면 보험 가입 거절되나요? 생명윤리법 제46조가 금지하는 3가지 | 44자 | 2,500자 | 5 | 1(3열) | 3 | 8(6 AI+2 배너) | 3 |

### gq.gold-queen.com (골드퀸연) — 실전 재테크·절세 3편, 카테고리 `경제`·`경제`·`생활정보`

| 편 | 제목 | 제목 길이 | 공백제외 | H2 | 표 | FAQ | 이미지 | 내부링크 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| post1 | 신용점수 올랐는데 대출 이자 그대로? 금리인하요구권 10영업일 신청 기준 | 40자 | 2,372자 | 5 | 1(3열) | 3 | 7(6 AI+1 배너) | 3 |
| post2 | 7억 아파트 취득세 얼마? 6억·9억 구간 세율과 85㎡ 농어촌특별세 | 38자 | 2,484자 | 5 | 1(3열) | 3 | 7(6 AI+1 배너) | 3 |
| post3 | 전세 3억을 보증금 1억 월세로 바꾸면 월 얼마? 전월세 전환율 5.25% 계산 | 44자 | 2,372자 | 5 | 1(3열) | 3 | 7(6 AI+1 배너) | 3 |

- 주제: ① 자살보험금 2년 기준(생명보험 표준약관 제5조·상법 제659조·제732조의2·대법원 2015다243347·2010다45777·2017다281367) ② 유전자 검사와 보험 가입(생명윤리법 제46조 유전정보 차별·검사 결과 제출 강요 금지·제67조 벌칙·DTC 검사·상법 제651조 고지의무) ③ 금리인하요구권(은행법 제30조의2·시행령 제18조의4·10영업일 통보) ④ 7억 아파트 취득세(지방세법 제11조 제1항 제8호·제151조·농어촌특별세법 제4·5조·85㎡) ⑤ 전월세 전환율(주택임대차보호법 제7조의2·시행령 제9조·2026.11.26 기준금리 3.25%→상한 5.25%).
- 중복 0: `scheduled-actions/📧-insurewise-보험-5편-메일-발송/notes.md`(12-15~20), 크리 `@keuli8` 최근 7일(`📝-골드퀸-1sub-블로그-발행/notes.md`), `work/blog-studio/data/my-posts.txt`(5,336편), 사이트맵 4곳(in 278·gq 356·blog 848·sub 33) 전수 대조. 12-18(확정일자·증여세 10년·중도상환) / 12-19(퇴직금 중간정산·임차권등기명령·1세대 1주택 15억) / 12-20(청약 가점·금융소득 2,000만 원·중개보수·수익자 미지정·2027 보험약관) 주제와 겹침 없음.
- 지시 제외 주제 반영: 크리 님 측 12-20 확정 **과민성 방광 vs 전립선비대증 실손 기준**, **주담대 연말 고정·변동 갈아타기 기준**은 두지 않음.

---

## 2. 11개 체크 항목(2026-12-20 rescan 기준) — 5편 전부 통과

| # | 항목 | 결과 |
|---|---|---|
| 1 | 출처 표기·공신력(1차 공식 출처만, `word-break:break-all`) | 5편 모두 law.go.kr 조문·판례·표준약관·정부기관 안내 등 공식 출처만. 지난 이틀 확인한 1차 URL 전부 재확인 HTTP 200. 출처 영역 `word-break`·`overflow-wrap:anywhere`로 390px 넘침 0 |
| 2 | 목차 `div.gq-toc-list > div` (앵커·ul/li 미사용) | 5편 모두 5줄, H2 5개와 1:1 (`toc_match true`) |
| 3 | 목차↔H2 소제목 번호·문구 1:1 일치 (H2 4~5개, 질문형 2~3개+) | 5편 모두 `1.`~`5.` 일치, 전부 질문형 |
| 4 | 표 모바일 390px 깨짐 없음 (`white-space:nowrap` 금지, `overflow-x:auto` 354px 내) | 5편 모두 표 1개, `table-layout:fixed`·`white-space:nowrap` 미사용. Playwright headless 390px 실렌더: 표 폭 354px = 래퍼 354px, 문서 폭 390px(넘침 0). 증빙 `screenshots/table-390-post*.png` |
| 5 | FAQ `Q.`/`A.` 분리·추임새 없음, `FAQPage` JSON-LD | 5편 모두 3문3답 + JSON-LD 유효 |
| 6 | 면책사항 명시·본문 구분 박스(`rgb(243,244,246)` + 좌측 4px 선) | 5편 모두 `면책사항` 제목 + 회색 박스 좌측 강조선 |
| 7 | AI 이미지 안내 문구 | 5편 모두 `본 포스팅에 사용된 이미지는 AI로 생성된 이미지입니다.` |
| 8 | 첫머리 인사말 없음 | 5편 모두 도입부 바로 사실 진술, 인사말 0 |
| 9 | 내부링크 (in·gq·blog·네이버 4대·구글블로그 5곳 구분 없이 2~3개 원본 도메인, HTTP 200) | 편당 3개 (in: in.gold-queen.com·sub.gold-queen.com / gq: gq.gold-queen.com·blog.naver.com/jiyn74), 전부 HTTP 200 |
| 10 | `link.gold-queen.com` 배너 + (`in` 필수) 실손보험금 계산기 링크·배너 | 5편 link 배너 포함, `in` 2편 실손 계산기 링크 + 배너 포함 |
| 11 | 모든 `<img>`·`<a>` HTTP 200, 숨은 문자 0건, 공백 제외 2,000~2,500자, `~에요/~이죠`(`~습니다` ≤3), 금지어 0건 | 5편 전부 200, 숨은 문자 0건(`check_hidden_chars.py`), 2,462·2,500·2,372·2,484·2,372자, `~습니다` 0회, 금지어 0건 |

- 공통: AEO/GEO 질문형 제목·검색 설명·핵심정리 첫 줄·FAQ, 3초 핵심정리, 해시태그 10개.
- `check_guide.py`: in **RESULT OK**, gq **RESULT OK**. `build_all.py` 5편 통과(금지어 0, 습니다 0, altAI 6/6, toc True).
- 무료 계산기·웹앱은 이번 2편·3편 모두 기존 실손 계산기·정부24/부동산원 공식 계산기 안내로 충분해 신규 제작은 하지 않음(주제상 직접 이득 없음).

---

## 3. 이미지·링크 HTTP 200 검수 결과

- 이미지: 편당 6장(반타블랙 `#000100` 패널 썸네일 1 + 본문 사진 3 + 정보 카드 2), 총 30장 AI 생성·콘택트시트(`post*/images/contact_sheet.png`) 육안 검수 완료. alt 전부 `(AI 생성)` 포함·상세 설명.
- Drive 업로드(공개 anyone/reader) 후 `https://lh3.googleusercontent.com/d/{ID}=w1200` 치환 완료(`publish_urls.py` BAD 0):
  - in: 폴더 `티스토리-2026-12-21-in2` (`1rgYbmoYlcGeRfEdgOmBUmePjwrckJEWU`) 12장
  - gq: 폴더 `티스토리-2026-12-21-gq3` (`16ogSWVY2X2JZrN0k3p2YGZt5F7aWR0s2`) 18장
- 최종 HTML `http_check.txt`: **in 34/34 HTTP 200**, **gq 49/49 HTTP 200** — 합계 83개 URL 전부 200.
- 대표 외부 출처: law.go.kr(상법 659·732조의2·651조, 생명윤리법 46·63·67조, 생명보험 표준약관, 대법원 2015다243347, 은행법 30조의2·시행령 18조의4, 지방세법 11·151조, 농어촌특별세법 4·5조, 주택임대차보호법 7·7조의2·10조의2·시행령 9조), nibp.kr(DTC 인증시스템), cancer.go.kr(국립암센터), fsc.go.kr, easylaw.go.kr, fine.fss.or.kr, gov.kr, namdong.go.kr, adrhome.reb.or.kr, renthome.go.kr.

---

## 4. 티스토리 직접 임시저장 (Kakao 간편로그인 `mama2624@nate.com`)

- **in** (`in-gold-queen.tistory.com/manage`, 카테고리 `보험`, 태그 10개씩): 임시저장 개수 **9 → 10 → 11**. 2편 제목 목록 확인.
  - 증빙: `work/in-insurance-2-2026-12-21/screenshots/tistory-in-post1-before-save-2026-12-21-0803-2026-12-21-080239.png`, `tistory-in-post2-before-save-2026-12-21-0806-2026-12-21-080556.png`, `tistory-in-draft-list-11-2026-12-21-0807-2026-12-21-080616.png`, `tistory-in-after-save-count11-2026-12-21-0807-2026-12-21-080628.png`
- **gq** (`gold-queen.tistory.com/manage` — gq.gold-queen.com 연결, 카테고리 `경제`·`경제`·`생활정보`, 태그 10개씩): 임시저장 개수 **3 → 4 → 5 → 6**. 3편 제목 목록 확인.
  - 증빙: `work/gq-finance-3-2026-12-21/screenshots/tistory-gq-post1-before-save-2026-12-21-0809-2026-12-21-080853.png`, `tistory-gq-post2-before-save-2026-12-21-0813-2026-12-21-081239.png`, `tistory-gq-post3-before-save-2026-12-21-0816-2026-12-21-081539.png`, `tistory-gq-draft-list-6-2026-12-21-0816-2026-12-21-081603.png`, `tistory-gq-after-save-count6-2026-12-21-0816-2026-12-21-081552.png`
- 저장 뒤 `기본모드` 복귀 → 본문 이미지(Drive URL)·표·배너·면책사항 렌더링 확인 완료. 발행/예약 누르지 않음.

---

## 5. 백업 메일 (mama2624@gmail.com → mama2624@nate.com, draft get 확인 후 발송)

- in: `[InsureWise] 2026-12-21 in.gold-queen.com 보험 2편 HTML·이미지 백업` — **messageId `1a295be3e2fb1081`** — 첨부 `in-insurance-2-copy-guide.html`(83.8KB), `in-insurance-2-images-2026-12-21.zip`(2.11MB, 12장+가이드)
- gq: `[InsureWise] 2026-12-21 gq.gold-queen.com 재테크·절세 3편 HTML·이미지 백업` — **messageId `1a295be717eaf716`** — 첨부 `gq-finance-3-copy-guide.html`(119.5KB), `gq-finance-3-images-2026-12-21.zip`(3.13MB, 18장+가이드)

---

## 6. 산출물 경로

- `work/in-insurance-2-2026-12-21/`: `post1~2/post_tistory.html`·`preview.html`·`content.py`·`images/`, `in-insurance-2-copy-guide.html`, `in-insurance-2-images-2026-12-21.zip`, `drive-map.tsv`, `http_check.txt`, `screenshots/`, `QA.md`, `README.txt`, `mail/mail_body.txt`
- `work/gq-finance-3-2026-12-21/`: `post1~3/post_tistory.html`·`preview.html`·`content.py`·`images/`, `gq-finance-3-copy-guide.html`, `gq-finance-3-images-2026-12-21.zip`, `drive-map.tsv`, `http_check.txt`, `screenshots/`, `QA.md`, `README.txt`, `mail/mail_body.txt`
- `scheduled-actions/📧-insurewise-보험-5편-메일-발송/notes.md` 갱신은 메인 몫이라 손대지 않았습니다.
