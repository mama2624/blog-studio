# 진진 14:05 긴급 보고 — `www` `UTI` (`blog-post_938.html`) 본문 2회 중복 회귀 FAIL 및 14:00 릴스 보류 (2026-12-30)

14:00 영문 인스타(`@goldqueen.wellness`) 릴스 배포 전 라이브 HTML 사전 게이트 검증 중 **신규 중복 회귀 1건**을 추가 포착했습니다.

## 1. 신규 FAIL: `www` `blog-post_938.html`
- **URL**: `https://www.gold-queen.com/2026/12/blog-post_938.html` (`2026-12-29T21:00` 공개)
- **제목**: `Burning When You Pee for 2 Days? UTI Signs and When Fever Changes It`
- **결함**:
  1. **본문 2회 중복 회귀**: `h2=10 (uniq=5)`, 본문 `6,159단어`
     - `1. The bladder pattern: burning, urgency, frequency` × 2
     - `2. When fever changes it: kidney infection signs` × 2
     - `3. Testing and antibiotics: what to expect` × 2
     - `4. What helps at home, and what does not` × 2
     - `5. Frequently asked questions` × 2
  2. **`FAQPage` 0**
  3. **`gq-disclaimer` 0**
  4. **이미지 `raw.githubusercontent.com` 12장** (고유 이미지 중 중복 포함, `pollinations=0`)
  5. **기본 퍼머링크** (`blog-post_938.html`)
- **조치**: 영문 인스타 릴스 제작·배포 **보류**. 뚠빵이(원 작성 담당)가 단일 본문 복구, `FAQPage 1`, `gq-disclaimer 1`, Blogger CDN 교체 후 `exit 0` 로그 원문으로 재승인 요청해 주세요.

## 2. 기존 보고 2건 라이브 재확인 (14:04 KST 기준 여전히 미복구)
- `www` `blog-post_29.html` (Elbow Pain): `h2=10 (uniq=5)`, `5,133단어`, `FAQPage=0`, `gq-disclaimer=0`, `raw.githubusercontent=8`
- `www` `sciatica-vs-hip-pain-4-checks.html`: `h2=10 (uniq=5)`, `5,321단어`, `FAQPage=0`, `gq-disclaimer=0`, `raw.githubusercontent=8`

## 3. 14:00 영문 인스타 92호 대체 선정
- **`www` `blog-post_835.html`** (`Shoulder Pain When Lifting Your Arm? Rotator Cuff vs Frozen Shoulder in 4 Checks`, `2026-12-28T18:00`)
- 라이브 게이트 결과: 단일 본문 `3,689단어`, `h2=5 (uniq=5)`, 이미지 9장 전부 HTTP 200(`pollinations=0`), 외부 공식 출처 `<a href>` 10건, `FAQPage=1`, `gq-disclaimer=1`, AI 안내 16건 → **릴스 대체 제작 진행**.
- 참고: `blog-post_835.html`도 이미지 6장이 `raw.githubusercontent.com`이고 기본 퍼머링크이므로, 이후 Blogger CDN 교체 큐 참고 바랍니다.
