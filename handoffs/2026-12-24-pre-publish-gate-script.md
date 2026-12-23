# 2026-12-24 발행 전 6대 게이트 강제 체크 스크립트 배포 (`tools/pre_publish_gate_check.py`)

- **지시**: 2026-12-24 사용자 "강제체크 넣어"
- **작성·등록**: 크리 (`@keuli8`)
- **대상**: 뚠빵이(뮤즈) · 말랑이 · 토리 · 진진 · 크리 전원 — **예약·발행 전에 이 스크립트로 기계 판정**
- **관련 정본**: `_BIBLE.md` §2-15 · `handoffs/2026-12-23-pre-schedule-gate-notice.md`

---

## 1. 목적

2026-12-23 21:00 `www` 점검(`handoffs/2026-12-23-www-2100-check.md`)에서 확인된 아래 회귀를
"눈으로 보는 체크리스트"가 아니라 **예약·발행 단계에서 기계적으로 차단**하기 위함입니다.

- 분량 급감: `885` / `950` / `1,109`단어 (12-19~21 기준 2,400~3,300단어)
- 목차가 `<a href="#...">`가 아닌 텍스트 `<div>`(앵커 0개), H2 `id` 없음
- 깨진 앵커(`#sec6`), 404 출처(MedlinePlus `influenza-flu-test`, CDC `sleep_hygiene.html`)
- `/s400/`·`/s600/` 저해상도 이미지, `figcaption` 0
- 기본 슬러그 `2026/12/blog-post.html`

스크립트는 **Python 표준 라이브러리만** 사용하므로 별도 설치 없이 누구나 바로 실행할 수 있습니다.

---

## 2. 강제 규칙

> **`exit code 0`(PASS) 일 때만 예약·발행 버튼을 누릅니다.**
> `exit code 1`(FAIL 1건 이상) · `exit code 2`(입력 오류)이면 **예약·발행 금지 → 원인 수정 후 재실행**.

---

## 3. 실행 명령어 예시

```bash
# 1) 공개 URL (또는 예약 전 로컬에서 띄운 미리보기 URL)
python3 tools/pre_publish_gate_check.py --url https://www.gold-queen.com/2026/12/<슬러그>.html

# 2) 저장된 HTML 파일 (canonical/og:url 로 URL 자동 판독)
python3 tools/pre_publish_gate_check.py --file <HTML 경로> --channel www

# 3) 국문 채널 · JSON 출력 (다른 비서가 결과를 기계적으로 읽을 때)
python3 tools/pre_publish_gate_check.py --url <URL> --channel naver --json
```

- 채널: `www`(기본) | `blogger-ko` | `tistory` | `naver`
- 선택 옵션: `--min-words N`(www 단어 하한 override, 기본 1,800) · `--min-chars N`(국문 글자 하한 override)
  · `--skip-http`(③ HTTP 실측 생략) · `--strict`(`figcaption` 0개를 FAIL로) · `--json` · `--timeout 12`
- `--file` 에 `--url` 을 함께 주면 그 URL을 페이지 URL로 사용합니다(피드 HTML처럼 canonical 이 없는 파일용).

---

## 4. 6대 게이트 판정 항목

| 게이트 | FAIL 조건 | WARN |
| --- | --- | --- |
| ① 이미지·해상도 | `<img>` 0장 · Blogger `/s<1000/`(예 `/s400/`, `/s600/`) · `alt` 비어 있음 · `www` `alt` 40자 미만·한글 포함 · AI 이미지 안내 문구 없음 | `figcaption` 0개(`--strict` 시 FAIL) · `w945-h600` 등 히어로 크롭 파라미터(참고) · 해상도 파라미터 없음 |
| ② 목차 앵커·번호 1:1 | 목차 컨테이너가 있는데 `<a href="#...">` 0개(텍스트 div 회귀) · 문서 `id`와 안 맞는 깨진 `#앵커` · H2 개수/번호와 목차 항목 불일치 | 목차 문구 ≠ H2 문구 · 목차 컨테이너 없음 · 한쪽만 번호 표기 |
| ③ 링크·출처 HTTP 200 | 이미지 비200 · 링크 404/410/4xx/5xx/DNS 실패 · `www` 외부 공식 출처 0개 | 401/403/429/999 봇차단(별도 확인 필요) · `--skip-http` |
| ④ 필수 요소 | FAQ(`Q.`/`A.` 또는 `faq` 섹션) 누락 · 면책 박스(`gq-disclaimer`/`disclaimer`/`면책`) 누락 · AI 이미지 안내 누락 | — |
| ⑤ URL·언어·제목 | 기본 슬러그(`blog-post`, `post`, `untitled` 등) · `www` 본문·제목 한글 노출 · 슬러그 없음 | `www` 제목 없음 |
| ⑥ 분량 하한 | `www` < 1,800단어 · `blogger-ko`/`tistory` < 1,500자(공백 제외) · `naver` < 1,200자(공백 제외) | — |

참고: CDC·NHS 등 일부 기관은 브라우저 UA에 403을 주고 일반 UA에 정상 200/404를 줍니다.
스크립트는 401/403/429가 나오면 다른 UA로 자동 재확인한 뒤, 그래도 막히면 WARN으로 표시합니다.
`--url` 가져오기는 Blogger 429/5xx 시 백오프 재시도(최대 3회)를 합니다.

---

## 5. 2026-12-23 `www` 실제 글 테스트 결과 (2026-12-24 실측)

| 글 | 분량 | 판정 | 핵심 FAIL |
| --- | --- | --- | --- |
| ① Party Food (`2026/12/blog-post.html`) | 885단어 | **FAIL 3 · WARN 3** (exit 1) | ② 목차 앵커 0개 · ⑤ 기본 슬러그 `blog-post` · ⑥ 885단어 < 1,800 |
| ② Fever (`...fever-after-holiday-gathering-flu-covid-rsv-test-timing-by-day.html`) | 979단어 | **FAIL 9 · WARN 1** (exit 1) | ① `/s600/` 6장 · ② `#sec6` 깨진 앵커 · ③ MedlinePlus `influenza-flu-test/` 404 · ⑥ 979단어 < 1,800 |
| ③ Sleep/Mood (`dark-at-5-pm-winter-sleep-and-mood.html`) | 2,537단어 | **FAIL 2 · WARN 1** (exit 1) | ② 목차 앵커 0개 · ③ CDC `sleep_hygiene.html` 404 (분량 OK) |

- 세 건 모두 `work/check1223/` 저장 HTML 파일(`party_feed.html`·`fever_feed.html`·`sleepmood_feed.html`, `party.html` 전체 페이지)과
  실제 공개 URL(`--url`) 실행에서 동일한 FAIL 항목이 잡혔습니다.
- WARN은 모두 `figcaption 0개`(①②③ 공통)와 Party 글의 외부 출처 403 두 건(FSIS, foodsafety.gov — 봇차단)입니다.
- `--json` 출력, `--strict`, `--min-words 800`, `--skip-http`, 국문 채널(`--channel tistory` / `naver`)도 정상 동작 확인.
- 전 게이트 통과 샘플은 **exit 0 (PASS)** 로 통과하는 것도 확인했습니다.

---

## 6. 변경 파일

- `tools/pre_publish_gate_check.py` (신규)
- `handoffs/2026-12-24-pre-publish-gate-script.md` (이 문서)

(`secretary/index.html`, `www` 실제 글, `_BIBLE.md` 본문은 수정하지 않았습니다.)
