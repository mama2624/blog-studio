# 구글 블로그 5곳 공개글 전수 스캔 (2026-12-19 23:19~23:25 KST, 말랑이)

- 무엇을 했나: www·sub·1sub·glow·pick 사이트맵 공개글 252건 전수를 열어 HTTP 상태·제목·이미지·내부링크를 확인했습니다. 고유 이미지 1,340건과 고유 내부링크 916건을 GET으로 전수 확인했습니다(HEAD는 Blogger 404를 200으로 가려 GET으로 재확인). 발행·삭제·수정은 하지 않았습니다.
- 파일·결과물 위치: 이 보고서 `~/workspace/goals/5/hidden_files/2026-12-19-full-scan.md`
- 남은 일: 아래 깨진 이미지 15건·깨진 내부링크 25종(28개 참조) 수정, 수정 후 2차 재확인. 예약글·임시보관은 Blogger 관리자 목록 확인이 필요해 이번 공개 스캔 범위 밖입니다(www·sub·1sub·pick은 mama2624@gmail.com, glow는 두 번째 계정이라 계정 전환 시 저장 로그인 교체 가능성 있음).
- 사용자가 확인할 것: 수정 착수 범위(말랑이 기존 글 담당분부터 바로 고칠지), glow·pick 수정 담당 확인.

## 요약

| 블로그 | 공개글 | 페이지 비정상 | 깨진 이미지 | 깨진 내부링크(종/참조) | alt 없는 이미지 |
|---|---:|---:|---:|---:|---:|
| www | 92 | 0 | 3건/2글 | 5종/7 | 28 |
| sub | 32 | 0 | 7건/3글 | 13종/14 | 35 |
| 1sub | 78 | 0 | 1건/1글 | 7종/7 | 31 |
| glow | 16 | 0 | 1건/1글 | 0 | 7 |
| pick | 34 | 0 | 3건/2글 | 0 | 0 |
| 합계 | 252 | 0 | 15건/9글 | 25종/28 | 101 |

- 제목: 빈 제목 0건, www·glow 제목 내 한글 0건, 중복 제목 0건. 이미지 없는 글 0건.
- alt 없음 101건은 깨짐이 아니라 접근성·SEO 보완 항목으로 분리합니다(주로 사이드바·썸네일 포함 전체 페이지 기준).

## 깨진 이미지 15건

- www `slipped-on-ice-4-fracture-signs-wrist-hip-24-hours.html`: `02-four-signs.jpg`, `04-call-now.jpg` 404
- www `cold-air-triggers-asthma-winter-wheezing-inhaler.html`: `06-action-plan.jpg` 404
- sub `hidden-insurance-money-3year-golden-time.html`: 이미지 5건 404 (`card1.jpg`, `card2.jpg`, `sub8-hidden.jpg`, `media-generation-hidden-info2…`, `media-generation-hidden-info3…`)
- sub `surrender-refund-less-than-premiums.html`: `card2.jpg` 404
- sub `cancer-insurance-health-checkup-order.html`: lh3 이미지 1건 500
- 1sub `adsbygoogle-window.html`(미스터트롯3): 김성주 webp 1건 404
- glow `winter-static-hair-how-to-stop-flyaways.html`: 이미지 1건 404
- pick `7l-100-139780.html`: 쿠팡 썸네일 2건 404
- pick `sns-11-12500.html`: 쿠팡 썸네일 1건 404

## 깨진 내부링크 25종 (전부 404, 참조 28건)

### www 5종
- `2026/12/cold-hands-all-winter.html` ← 혈압·빙판 글 (실제: `cold-hands-all-winter-circulation-warm.html`)
- `2026/12/winter-morning-joint-stiffness.html` ← 혈압·빙판 글 (실제: `winter-morning-joint-stiffness-how-long.html`)
- `2026/12/dry-cough-worse-at-night.html` ← 천식 글 (실제: `dry-cough-worse-at-night-bedroom-fixes.html`)
- `2026/12/flu-48-hour-antiviral-window.html` ← 천식 글 (실제: `flu-48-hour-antiviral-window-cold-vs-flu-er-signs.html`)
- `2026/11/a1c-high-fasting-glucose-normal-check-order.html` ← 안구건조 글 (실제: `2026/12/a1c-…`, 월 경로 오류)

### sub 13종
- `insurance-claim-period-3year-statute.html` 안 8종: `blog-post_19/23/26/29/30`, `2026/12/blog-post_8/9`, `p/blog-page_9`
- `gyeonggi-youth-basic-income-2026.html` ← IRP·연차수당 글 2건
- `insurance-claim-denied-appeal.html` ← 숨은 보험금 글
- `silson-generation-1to5-comparison.html` ← 건강보험료 환급 글 (실제 후보: `silson-generation-comparison-tool.html`)
- `2026/12/170-0-3.html` ← 교육비 세액공제 글
- `gyeonggi-fire-insurance-auto-enrollment.html` ← 운전자보험 글

### 1sub 7종
- `winter-evening-skincare-routine.html` 안 4종: `2026-3`, `2026-5`, `blog-post_12`, `blog-post_47`
- `adsbygoogle-window.html` 안 2종: `2025/11/blog-post_30`, `2025/12/sbs`
- `winter-muffler-styling.html` ← 장갑 글 (실제: `winter-muffler-styling-2026.html`)

## www 정기 점검 수정 요청 목록 (작업실 `handoffs/2026-12-19-muse-www-2100-check.md`, 크리 점검→진진 전달 21:12)

오늘 새 글 3편, 즉시 수정 10건. 이번 전수 스캔에서 전부 재확인됨:

1. 깨진 이미지 3건: 빙판 글 `02-four-signs.jpg`·`04-call-now.jpg`, 천식 글 `06-action-plan.jpg` (위 목록과 일치)
2. 깨진 내부링크 6건: 혈압·빙판 글 공통 `cold-hands-all-winter`·`winter-morning-joint-stiffness` 각 2건, 천식 글 `dry-cough-worse-at-night`·`flu-48-hour-antiviral-window` 2건 (교체 대상은 위 www 목록 참조)
3. 깨진 외부링크 1건: 빙판 글 NHS `https://www.nhs.uk/conditions/broken-wrist/` 404 → `https://www.nhs.uk/conditions/broken-arm-or-wrist/` 200 확인
4. 미반영 보완 권고: 12-18 권고 5건(Pneumonia 내부링크 문맥, RSV·Sinus 목차 순서, Sinus 이미지 배치, /s1200/ 균일화), 사이드바 한글 프로필 소개글 영문화

## 범위·주의

- 예약글·임시보관은 공개 사이트맵에 없어 이번 스캔에 포함되지 않았습니다. Blogger 관리자 목록 확인이 필요합니다.
- 외부링크 전수 확인은 이번 범위 밖입니다(NHS 1건만 재확인). 공지 기준(외부 출처 링크 HTTP 200 전수)을 맞추려면 별도 회차가 필요합니다.
- 수정 후에는 수정자가 아닌 교차 검증 또는 자동 재스캔으로 2차 재확인 후 완료로 기록해야 합니다(공지 `_BIBLE.md` §2-13).
