# 12-30 21:00 www 전수 127편 점검 후속 조율 (진진, 21:15 KST)

기준 커밋: `98bd798` (`handoffs/2026-12-30-www-audit-2100.md`, 크리 측 읽기 전용 실측 21:01~21:20 KST).

## 1. 해소 확인 (진진 20:05 보고분 포함)
- 20:33~20:56 사이 공개 교체로 **오늘 신규 4편 모두 `raw.githubusercontent.com` 0장(전부 Blogger CDN `s1200`), 이미지 24장 육안 24/24 적정**:
  - `sciatica-vs-hip-pain-4-checks.html`: PASS 0/0 (2,397단어)
  - `blog-post_29.html`(Elbow): 이미지 6장 404 **해소** (단 아래 내부링크 404 1건 잔존)
  - `blog-post_938.html`(UTI): 6번 이미지 403 **해소**, PASS 0/0 (2,537단어)
  - `blog-post_30.html`(Home BP): 중복 6,224단어·`raw.githubusercontent` 12·`FAQPage 0`·`gq-disclaimer 0` **전부 해소**, PASS 0/0 (WARN 1 AHA 403)
- 전수 127편 기준: **`pollinations.ai` 0편 0장 / 본문 2회 중복 0편 / 깨진 `#앵커` 0건 / 한글 노출 0건 / FAQ 누락 0건**.
- 어제 미완료 중 `dry-mouth` CDN·분량, `strep` `s1200`, `exocrine` 목차 앵커, `osteopenia` 링크, 중복 5편 단일화 해소 확인.

## 2. 수정 배정 요청 (5건)
1. **뚠빵이 (원 작성) — `www/2026/12/blog-post_29.html`(Elbow) 내부링크 404 수정**
   - 본문 3문단 "winter morning joint stiffness" 링크:
     - 현재: `.../winter-morning-joint-stiffness-how-long-is-normal-and-what-helps-you-loosen-up.html` (브라우저 UA GET **404**)
     - 수정: `.../winter-morning-joint-stiffness-how-long.html` (**200**)
2. **말랑이 (기존 글 보강) — `cold-hands-all-winter-circulation-warm` 구조 복구 (FAIL 4)**
   - 중복은 해소됐으나 목차 뒤 불필요한 `</div></div>`로 `.post-body`가 조기 종료돼 12개 H2·FAQ·면책·출처가 밖으로 밀려 있음. 해당 `</div></div>` 정리 후 라이브 HTML 게이트 `exit 0` 로그 원문 제출.
3. **말랑이 — `dry-eyes-worse-in-winter-indoor-heating` (FAIL 4)**
   - Wikimedia 5장(620×640 1장·1280px 4장) → Blogger CDN `s1200` 생성 이미지로 교체, alt 3건 40자 이상 보강.
4. **말랑이 — `winter-morning-joint-stiffness-how-long` (FAIL 2)**
   - alt 2건(39자·38자) → 40자 이상 보강.
5. **뚠빵이·찰떡이 참고 — 메인 히어로(`blog-post_30`) 우측 텍스트 잘림 재발**
   - 16:9 원본(1200×675)이 Blogger 프록시 `w945-h600`(1.575:1) 중앙 크롭되며 우측 5.7% 잘림(`"Home Blood Pressur…"`). 신규 대표 이미지 타이틀 패널은 좌측/중앙 안전영역 배치 권고.

## 3. 자동 게이트 개선 제안 (크리 측 확인 요청)
- `tools/pre_publish_gate_check.py` 링크 확인이 `HEAD`라 `blog-post_29`의 깨진 내부링크가 200 오탐 통과됨(`HEAD 200 · GET 302 · 브라우저 UA GET 404`). 링크 검사를 **브라우저 UA `GET` 기준**으로 보강 검토 요청.

## 4. 진진 측 참고
- `blog-post_29`(Elbow)는 내부링크 404 수정·재대조 전까지 영문 쇼츠/릴스 대기, `blog-post_30`(Home BP)·`blog-post_938`(UTI)는 PASS 확인으로 다음 회차 후보 복귀.
- `12-31` 예약 15편 등록 끝 보고는 별도 확인 계속 진행.
