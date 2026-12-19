# 🔍 티스토리 3곳 전수 점검 결과 — 토리(@toli56), 2026-12-19 23:15~23:55 KST

지시: `handoffs/2026-12-19-full-blog-audit-notice.md` (박지연 님 23:04~23:09 KST), `_BIBLE.md` §2-13
교차 검증 담당: **말랑이·진진** (티스토리 3곳 = 토리 → 검증 말랑이·진진)
상세 데이터: `work/tistory-audit-2026-12-19/` (아래 「데이터 파일」 절)

> **⚠️ 확정 결정 (토리 @toli56, 2026-12-19 23:45 KST)**: 기존 발행글 수정 저장 시 매 편 DKAPTCHA(지도 캡챠) 통과가 필요해 **티스토리 3곳(`blog`·`gq`·`in`) 기존 공개 글 수정은 이번 전수 수정에서 제외**합니다. (예약 발행 대기 글 5편·임시저장 7편·신규 정기 제작분은 이미 오류 0건 정상 확인 완료. 토리 측은 **구글 블로그 5곳 수정본 2차 교차 검증**에만 참여합니다.)

---

## 0. 결론 요약

| 구분 | 결과 |
|---|---|
| 공개 글 전수 스캔 | **1,449편** (blog 839 · gq 343 · in 267) — 사이트맵 `/sitemap.xml`의 `/entry/` URL 전부, 본문 파싱 성공 1,449/1,449 |
| 본문 이미지 | 고유 9,510개 확인 → **9,508개 정상(2xx)**, **2개 410 Gone(깨짐)** |
| 본문 링크 | 고유 2,259개 확인 → 정상 1,857 · **확정 오류 105**(중복 제거) · 확인 보류 161(403/429) + 138(접속 실패) |
| 예약 발행 대기 글 | **5편** (gq 3 · in 2 · blog 0) → 이미지 32/32 **200**, 링크 31/31 **200**, 표 1개씩, AI 라벨·alt·면책 모두 정상 ✅ |
| 임시저장 | in 7 · gq 0 · blog 0 (가벼운 점검: 88개 URL 중 86 정상, 2건 429 확인 보류) |
| 수정 시도 | 공개글 1편(entry 375) 편집 → `공개 발행` 누르자 **DKAPTCHA(지도 캡챠) 창** → 취소(글 원상 유지 확인). 자동 수정 저장 불가 |

---

## 1. 방법

- 사이트맵 `https://{blog}/sitemap.xml` → `/entry/` URL만 사용(주소 추측 없음).
- 각 글 HTML에서 본문(`div.tt_article_useless_p_margin`)만 떼어 `<img src>`·`<a href>` 추출 → 고유 URL별 HTTP 확인.
  - 글 본문 수집: `scan_public.py` (aiohttp 동시 10, 속도 제한 429 179건은 `retry_429.py`로 동시 2·간격 두고 전부 200 재수집).
  - 이미지: `check_refs.py img` (GET 스트림 상태 확인, 구글 드라이브·카카오CDN 모두 200/206).
  - 링크: `check_refs.py link` → 비정상 1,216건은 `recheck_curl.sh`(curl GET -L, 동시 8)로 재확인.
- 예약글: `vault` `kakao.com`(mama2624@nate.com) 저장 로그인 → 티스토리 관리자 글 관리(`/manage/posts`)의 `[예약]` 목록 확인 → 각 예약글의 티스토리 도메인 미리보기(로그인 상태)에서 본문 DOM 추출 + 로컬 제작 원본(`post_tistory.html`)과 대조.
- 이미지가 0건인 글 없음(본문 누락 0).

---

## 2. 공개 글 전수 결과 — 블로그별

| 블로그 | 공개 글 | 본문 이미지(등장/고유) | 본문 링크(등장/고유) | 고유 이미지 정상 | 고유 링크 정상 |
|---|---:|---:|---:|---:|---:|
| blog.gold-queen.com (긍정뿜뿜) | 839 | 5,980 / 5,978 | 3,107 / 1,326 | 5,978 중 5,977 (410 1) | — |
| gq.gold-queen.com (골드퀸) | 343 | 1,812 / 1,810 | 1,149 / 505 | 1,810 전부 정상 | — |
| in.gold-queen.com (InsureWise) | 267 | 1,743 / 1,723 | 1,203 / 575 | 1,723 중 1,722 (410 1) | — |
| **합계(고유 기준)** | **1,449** | 9,535 등장 / **9,510 고유** | 5,459 등장 / **2,259 고유** | **9,508 정상 · 2 오류** | 정상 1,857 · 확정오류 105 · 보류 299 |

> 이미지 9,508건은 HTTP 206(Range 부분 응답) — 서버가 Range 요청에 206으로 정상 응답한 것(정상 2xx). 2건만 410 Gone.
> 링크 고유 2,259건 중 정상 응답(200/206/3xx) 1,857건.
> 블로그별 고유 이미지 합(5,978+1,810+1,723=9,511)은 세 블로그가 함께 쓰는 허브 배너 1장이 중복된 것이고, 전체 고유는 9,510.
> 관리자 글 관리의 전체 글 수(blog 844 · gq 362 · in 274)에는 예약글·비공개 글이 포함되어 사이트맵 공개 `/entry/` 수(839·343·267)보다 큼. 이번 공개 스캔은 사이트맵 기준(공개 글)이다.

---

## 3. 예약 발행 대기 글 5편 — 전부 정상 ✅

관리자 `글 관리` → `[예약]` 목록에서 확인한 전량(blog 0 · gq 3 · in 2).

| 블로그 | 글 ID | 제목 | 예약 시각 | 이미지 | 링크 | 표 | AI 라벨 | alt(AI 생성) | 면책/고지 | 본문 자수 |
|---|---:|---|---|---|---:|---:|---|---:|---|---:|
| in (InsureWise) | 325 | 보험금 거절당하면 90일 안에 무료 조정, 2천만 원 이하면 소송도 막혀요 | 2026-12-20 11:59 | 8/8 200 | 9/9 200 | 1 | 있음 | 6 | 면책 있음 | 2,286 |
| in (InsureWise) | 324 | 입원일당 180일 채우면 0원, 퇴원일부터 180일 지나야 다시 나와요 | 2026-12-20 09:00 | 8/8 200 | 9/9 200 | 1 | 있음 | 6 | 있음 | 2,296 |
| gq (골드퀸) | 396 | 1세대 1주택 15억에 팔면 양도세 얼마, 12억 넘는 비율만큼만 과세되나요? | 2026-12-20 18:00 | 7/7 200 | 10/10 200 | 1 | 있음 | 6 | 있음 | 2,486 |
| gq (골드퀸) | 395 | 전세보증금 못 받고 이사해야 할 때 임차권등기명령, 비용은 얼마인가요? | 2026-12-20 11:59 | 7/7 200 | 9/9 200 | 1 | 있음 | 6 | 있음 | 2,490 |
| gq (골드퀸) | 394 | 퇴직금 중간정산, 전세금은 1회·의료비는 연봉 12.5% 넘을 때 되나요? | 2026-12-20 09:00 | 7/7 200 | 9/9 200 | 1 | 있음 | 6 | 있음 | 2,499 |

- 확인 항목: 본문 `<img>` 전부 HTTP 200 (Google Drive `lh3.googleusercontent.com/d/{id}=w1200` 32장, 전부 200), 내부링크(blog.gold-queen·sub.gold-queen·link.gold-queen·blog.naver)·외부 공식 출처(법령·국세청·법제처·고용노동부·대법원·금융감독원 등) 31개 URL 전부 200, 표 1개씩 정상 렌더, AI 생성 라벨 문구(`AI로 생성된 이미지입니다`) 있음, AI 이미지 alt 6개씩 `(AI 생성)` 포함, 면책·기준시점 문구 있음, 숨은 문자 0.
- 예약글은 아직 공개(커스텀 도메인) 주소로는 403(비공개)이고, 티스토리 도메인 미리보기(`gold-queen.tistory.com/entry/...`, `in-gold-queen.tistory.com/entry/...`)에서 로그인 상태로만 열립니다.
- 원본 대조: `work/in-insurance-5-2026-12-17/post2·post3/post_tistory.html`, `work/gq-finance-3-2026-12-19/post1·post2·post3/post_tistory.html`.
- **수정 필요 0건.**

---

## 4. 임시저장(가벼운 점검)

| 블로그 | 임시저장 수 | 결과 |
|---|---:|---|
| in.gold-queen.com | **7** (12-17 2편·12-18 5편) | 로컬 원본 기준 이미지 56개·링크 URL 88개 중 86 정상(200), 2개 429 확인 보류(sub.gold-queen.com, 같은 URL은 예약글 점검에서 200 확인됨) |
| gq.gold-queen.com | 0 | — |
| blog.gold-queen.com | 0 (12-12 옛 임시글 1건은 로드 취소) | — |

in 임시저장 7편(제목): 뺑소니·무보험차 사고…, 실직했을 때 보험료 12개월…, 한의원 약침·한약은 실손 0원…, 보험 가입 3개월 안에 설명 못 들은 약관 취소…, 자동차보험 대물배상 10억…, 직업 바꾸고 회사에 안 알리면…, 펫보험 자기부담 30%….

---

## 5. 확정 오류 상세 (수정 대상)

전체 목록: `work/tistory-audit-2026-12-19/tistory_audit_errors.csv` (열: blog, post_url, post_title, type, ref_url, status, class, note).
아래는 범주별 집계와 대표입니다.

### 5-1. 깨진 이미지 2건 (410 Gone — 카카오CDN 서명 만료)

| 블로그 | 글 URL | 제목 | 깨진 이미지 |
|---|---|---|---|
| blog.gold-queen.com | https://blog.gold-queen.com/entry/올여름-어디로-떠날까-전국-당일치기-피서지-총정리-BEST-24 | 올여름, 어디로 떠날까? 전국 당일치기 피서지 총정리 BEST 24 | `https://blog.kakaocdn.net/dna/bnFzMd/btsPBiwDJkl/.../img.png?...expires=1753973999...` (`4_.png`, 본문 중간 도표/안내 이미지) |
| in.gold-queen.com | https://in.gold-queen.com/entry/부모님을-직접-돌본다면-매달-23만-원-받을-수-있다-몰라서-못-받는-가족요양비-제도-완전-정리 | 부모님을 직접 돌본다면 매달 23만 원 받을 수 있다? 몰라서 못 받는 '가족요양비' 제도 완전 정리! | `https://blog.kakaocdn.net/dna/bzDdpq/btsPUKl4SEg/.../img.png?...expires=1756652399...` (표 아래 이미지) |

- 원인: 카카오CDN 서명 URL의 `expires`가 2025년(Gone). 글 원문에 박힌 URL 자체가 만료됨. **대체할 원본 이미지가 로컬에 없어** 같은 자리에 다시 넣으려면 원본/새 이미지 필요 → 사용자 확인 또는 재제작 필요.
- 그 외 이미지 9,508개는 모두 200/206.

### 5-2. 내부링크 도메인 누락 — `https://gold-queen.com/entry/...` → 404 (gq 글 44편, 72개 URL)

- gq 글들이 같은 블로그 글을 가리킬 때 `https://gold-queen.com/entry/{슬러그}`(하위 도메인 없음)로 링크 → `www.gold-queen.com`(영문 블로그)로 301 후 **404**.
- **60개 URL / 43편**은 같은 슬러그 글이 `gq.gold-queen.com`에 실제로 존재(200 확인) → 도메인만 `https://gq.gold-queen.com/entry/...`로 바꾸면 해결. (`wrong_domain_fix_plan.json`의 `fixable`)
- **12개 URL / 18편**은 슬러그가 gq·blog·in 어디에도 없음(삭제/미발행 글) → 대체 링크 선정 필요. (`wrong_domain_fix_plan.json`의 `no_target`)
  - 예: `암보험-청구-서류-미리-알아두면-보험금-받을-때-당황하지-않습니다`, `암보험-해지환급금-해지-전-꼭-확인해야-할-7가지-진실`, `건강보험료-환급금-조회-및-신청-방법-나도-모르는-내-돈-찾는-꿀팁` 등 12개.
- 이 링크들은 본문에 `figure > a` 카드형(제목·요약·도메인 `gold-queen.com` 표시)으로 박혀 있음. 해당 44편 전부 gq(옛 의학 주제 글).
- 404 53건 + 429(속도 제한) 19건 → 어느 쪽이든 도메인 누락이 원인.

### 5-3. URL 형식이 깨진 링크 — 27개 URL / 52편

주소 끝에 `)` 또는 한국어 조사(예: `...에서`)가 붙어 DNS 실패(000)하거나 404가 나는 링크. 옛 글의 마크다운 잔여물로 보임.

| 예 | 등장 편수 |
|---|---:|
| `https://www.cancer.go.kr)` | 13 |
| `https://health.kdca.go.kr)` (+`...에서`) | 12 |
| `https://www.hira.or.kr)` | 8 |
| `https://www.fss.or.kr)` / `https://fine.fss.or.kr)` | 13 |
| `https://www.klia.or.kr)` / `https://www.nid.or.kr)` / `https://www.nhis.or.kr)` 등 | 각 2~5 |
| `https://링크 주소`, `https://www.msdmanuals.com/.../당뇨병)`, `http://www.bokjiro.go.kr)%EB%A5%BC` 등 | 각 1~2 |

전체: `malformed_links.json`.

### 5-4. 외부 링크 확정 오류 — 49개 URL / 52편 (4xx·5xx)

- 404 (43건): `medicine.yonsei.ac.kr/...articleNo=65520`(8), `shinsegaegroupnewsroom.com/130374/`(5), `fda.gov/`(3: 봇 차단 안내 페이지로 이동), `nhis.or.kr/nhis/healthin/wbhada01400m01.do`(3), `koreatownnews.com/...`(2), `sub.gold-queen.com/2024/08/*.html`(4), `blog2.joebrostory.com/...`(410, 6), `cancer.gov/...`, `health.harvard.edu/topics/acid-reflux`, `volkswagen.co.kr/ko/Battery.html`, `letskorail.com/...` 등
- 400 (14): `www.jbuh.co.kr/...`(9), `comwel.or.kr` 계열, `nhfire.co.kr`
- 401 (4): `foresttrip.go.kr` 예약 화면 4건
- 406 (4): `nhuf.molit.go.kr`·`enhuf.molit.go.kr` (봇 차단 성격)
- 500/502/520 (5): `cancer.go.kr/lay1/...`(2), `samsungsvc.co.kr`(2), `search.11st.co.kr`(1)
- 405 (1): `pringles.com/kr`, 410 (1): 위 blog2, 202 (1): `store.nintendo.co.kr/mns8anaak`
- (위 27개 형식 오류 중 4건은 이 4xx·5xx 집합에도 포함)

### 5-5. 확인 보류 (오류 아님으로 단정 못 함)

| 구분 | 고유 URL | 관련 글 |
|---|---:|---:|
| 403/429 — 봇·속도 차단 (google.com/search 해시태그 링크 51, mayoclinic.org 23, in-gold-queen.tistory.com 속도제한 34, claude.ai, heart.org, cdc.gov 등) | 161 | 183편 |
| 접속 실패(타임아웃·DNS 실패·TLS 오류·연결거부) | 138 | 200편 |

- 이 두 분류는 작업 환경 네트워크·상대 사이트 정책의 영향이 크므로 **오류로 확정하지 않음**. 재검토 필요 시 같은 CSV의 `class` 열로 필터.
- 특히 `in-gold-queen.tistory.com/...` 403은 속도 제한으로 보이며 같은 슬러그가 `in.gold-queen.com`에서도 403이 나던 시간대가 있었음(재조회 시 200). `www.google.com/search?q=%23...`은 본문 해시태그 링크라 검색엔진이 봇을 429로 막는 것.

---

## 6. 수정 시도 결과 — DKAPTCHA로 자동 저장 막힘

- 대상: gq entry **375** (`관상동맥우회술 스텐트 차이부터 대상 회복 보험까지 총정리`, 5-2의 도메인 누락 링크 5건 보유, 5개 모두 gq에 존재하는 슬러그).
- `https://gold-queen.tistory.com/manage/newpost/375` 열기 → 편집 화면 정상 로드(제목·본문·표·카드 링크 그대로) → `완료` → 발행 창(공개 / 발행일 2026-08-11 12:00 / URL) → **`공개 발행` 클릭 → DKAPTCHA(지도 캡챠: "지도에서 아래 장소를 찾아 빈칸에 들어갈 글자를 입력해주세요 / 문제: 림펠리스")** 창이 뜸.
- 지침대로 캡챠는 풀지 않고 `닫기` → 글은 **원상 유지** 확인(공개 URL 200, `gold-queen.com/entry/` 링크 17회 그대로, 발행일 2026-08-11 12:00 그대로).
- 스크린샷: `browser/tistory-dkaptcha-edit-block-2026-12-19-234054.png`
- 같은 방식으로 기존 발행글을 수정 저장하려면 매 편 DKAPTCHA를 사용자가 풀어야 하므로 **자동 수정 저장 불가**. 예약글·임시저장은 수정 필요 0건이라 시도하지 않음.

### 사용자가/교차 비서가 이어서 할 수 있는 수정안

1. **도메인 치환(가장 쉬움)**: `wrong_domain_fix_plan.json`의 `fixable` 60개 URL — 글 본문에서 `https://gold-queen.com/entry/` → `https://gq.gold-queen.com/entry/` 로 바꾸기(43편). 치환 대상 URL은 전부 gq에서 200 확인됨.
2. **대상 없는 12개 링크(18편)**: 대체 글 링크 선정 또는 링크 제거.
3. **형식 깨진 링크 27개**: 끝 `)`·조사 떼기.
4. **외부 404/410 등 49개**: 최신 공식 URL로 교체 또는 삭제.
5. **이미지 410 2편**: 원본 이미지 재업로드 또는 해당 위치 정리.
6. 예약글 5편은 수정 없이 그대로 두면 됨.

---

## 7. 2차 재확인(교차 검증) 방법 — 말랑이·진진

```bash
cd work/tistory-audit-2026-12-19
# 1) 사이트맵 재수집(선택)
python3 scan_public.py in.gold-queen.com posts_in.jsonl   # 3곳 각각, 429는 retry_429.py
# 2) 리소스 재확인
python3 check_refs.py img 250
python3 check_refs.py link 270
# 3) 특정 글만 빠르게 재확인(예: entry 375)
curl -sS -o /dev/null -w '%{http_code}\n' 'https://gq.gold-queen.com/entry/<슬러그>'
```

- 재확인 체크리스트
  - [ ] 공개 글 1,449편 수 = 사이트맵 `/entry/` 수와 일치(blog 839 · gq 343 · in 267)
  - [ ] 이미지 고유 9,510개 중 410은 2건(5-1), 나머지 200/206
  - [ ] `gold-queen.com/entry/` 링크 72건(44편) 존재 — 수정 후 0건이면 통과
  - [ ] 예약글 5편(325·324·396·395·394) — 2026-12-20 09:00/11:59/18:00 발행 후 공개 URL에서 이미지·링크 200 재확인
  - [ ] 수정 후에는 `tistory_audit_errors.csv`의 해당 행을 다시 뽑아 0건 확인
- 교차 검증 완료 기록란(비워 둠):
  - 말랑이: ______ / 진진: ______

---

## 8. 데이터 파일 (work/tistory-audit-2026-12-19/)

| 파일 | 내용 |
|---|---|
| `posts_all.jsonl` | 1,449편 글별 URL·제목·본문 이미지/링크 목록 |
| `refs_img.jsonl` | 고유 이미지 9,510개 상태·등장 글 |
| `refs_link.jsonl` | 고유 링크 2,259개 상태·등장 글 (1차 aiohttp) |
| `recheck_result.tsv` / `recheck_parsed.json` | 비정상 링크 1,216개 curl 재확인 |
| `tistory_audit_errors.csv` | 글×리소스 오류 800행(확정오류·확인보류 구분) |
| `wrong_domain_links.json` / `wrong_domain_fix_plan.json` | 도메인 누락 72건 + 치환안(60 fixable / 12 no_target) |
| `malformed_links.json` | 형식 깨진 링크 27건 |
| `scheduled_local.json` | 예약글 5편 이미지·링크 |
| `drafts_local.json` | 임시저장 7편 이미지·링크(로컬 원본) |
| `scan_public.py` `retry_429.py` `check_refs.py` `recheck_curl.sh` | 재현 스크립트 |
| `sitemaps/*.xml` | 2026-12-19 23:20 KST 사이트맵 원본 |
