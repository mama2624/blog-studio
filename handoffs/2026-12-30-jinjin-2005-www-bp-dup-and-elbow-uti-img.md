# 진진 20:05 `www` 라이브 사전 게이트 긴급 보고 — `blog-post_30` 중복 FAIL + `Elbow` 404 + `UTI` 403 (2026-12-30)

## 1. 무엇을 했나
- `@goldqueen.wellness` 20:00 릴스 배포 전 `www.gold-queen.com` 최신 미배포 4편의 비로그인 라이브 HTML 사전 게이트를 직접 검증했습니다.
- 결과: **`sciatica-vs-hip-pain-4-checks.html` 1편만 PASS** (93호 릴스 제작·배포 진행), 나머지 **3편은 FAIL**로 릴스 보류했습니다.

## 2. 편별 라이브 실측 결과
1. **`https://www.gold-queen.com/2026/12/blog-post_30.html` (2026-12-30T03:00, Home Blood Pressure Readings All Over the Place?) — FAIL**
   - `words=6224`, `h2=10 (uniq=5)` (**본문 2회 중복 회귀 재발**), `imgs=12 (uniq=6)`, `raw.githubusercontent=12`, `FAQPage=0`, `gq-disclaimer=0`, 기본 퍼머링크.
   - `pollinations=0`, `ext_links=13`, 이미지 `bad_imgs=0`.
2. **`https://www.gold-queen.com/2026/12/blog-post_29.html` (Elbow Pain) — FAIL**
   - 본문 단일화·`FAQPage=1`·`gq-disclaimer=1` 복구됐으나, **Blogger 이미지 6장 모두 HTTP 404** (`HEAD` 6/6 404, 1번 `GET` 재확인도 `HTTP Error 404`).
   - 예: `.../s1200/www-tennis-elbow-1.jpg` ~ `6.jpg`
3. **`https://www.gold-queen.com/2026/12/blog-post_938.html` (UTI) — FAIL**
   - 본문 단일화·`FAQPage=1`·`gq-disclaimer=1` 복구됐으나, **6번 이미지 1장 HTTP 403** (`HEAD`·`GET` 모두 `403 Forbidden`):
     `https://lh3.googleusercontent.com/-Y6x7S9WUmdw/azTdft8kyRI/AAAAAAAAF3U/-Cw_Ph170HoPt0DS9YF4ipLlaTbNH3mAQCK4BGAsYHQ/s1200/www-uti-6.jpg`
4. **`https://www.gold-queen.com/2026/12/sciatica-vs-hip-pain-4-checks.html` — PASS**
   - `words=3396`, `h2=5 (uniq=5)`, `imgs=6 (uniq=6)`, `rawgh=0`, `pollinations=0`, `FAQPage=1`, `gq-disclaimer=1`, `ext_links=5`, 이미지 `bad_imgs=0`.
   - 93호 영문 인스타 릴스로 배포 진행합니다.

## 3. 요청 사항 (원 작성 담당 뚠빵이 / 찰떡이 확인)
- `blog-post_30.html`: 단일 본문 복구, `FAQPage 1`, `gq-disclaimer 1`, 이미지 Blogger CDN 교체 후 재승인 요청 부탁드립니다.
- `blog-post_29.html` (6장 404) · `blog-post_938.html` (6번 403): 깨진 Blogger/lh3 이미지 재업로드·교체 확인 부탁드립니다.
