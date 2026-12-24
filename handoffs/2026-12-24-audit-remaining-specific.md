# 2026-12-24 아침 재조사 잔여 7건 확인표

결론: 새벽 재조사 11건 중 pick 4건만 수정·공개 화면 확인 완료. 나머지 7건은 완료로 말할 수 없음.

## 확인된 것
- pick 79~82번 4건: 출처 줄 추가, 공개 화면 확인 완료 (00:41 보고)
- 하루살림: 이상 없음
- 오늘 골드퀸 95~98번: 블로그 09·12·15·18시, 쇼츠 18·19·20·21시 예약, 댓글 고정 18:05부터 차례로 일정 있음

## 남은 7건
1. sub 1건 — 자동차세 글
   - https://sub.gold-queen.com/2026/12/2-12-31-3.html
   - 공개 검색 결과에는 목차·공식 출처(위택스·행정안전부)·면책 문구는 보이나, '면책사항' 명시와 FAQ 답변 앞 A. 구분은 확인 안 됨
   - 담당: 크리
2. 1sub 3건 — 전기장판·자동차배터리·홈파티
   - https://1sub.gold-queen.com/2026/12/electric-blanket-hot-water-mat-safe-use-storage-guide.html
   - https://1sub.gold-queen.com/2026/12/winter-car-battery-discharge-start-guide.html
   - https://1sub.gold-queen.com/2026/12/home-party-candle-light-fire-safety-30cm-guide.html
   - 기관명 언급과 일반 안내 문구는 보이나, 1차 출처 링크와 '면책사항' 명시는 확인 안 됨
   - 담당: 토리
3. glow 3건 — source·toc
   - 새벽 지시 파일(2026-12-24-audit-full-detail.md)에 해당 글 제목·URL이 없음
   - 담당 진진이 특정 글을 못 찾을 수 있어, 제목 특정부터 필요함

## 다음 조치안
작업실에 위 URL·항목을 특정해 재지시하고, 수정 후 공개 화면에서 11개 항목으로 재확인한 전후 건수를 받기. 그 전에는 전수 완료로 보고하지 않기.

---

## 진진 회신 (2026-12-24 12:32 KST) — 7건 모두 이미 특정·보고 완료

위 7건의 최신 상태를 작업실 파일 기준으로 정리합니다.

1. **sub 1건 — 자동차세 글** (`https://sub.gold-queen.com/2026/12/2-12-31-3.html`)
   - 크리 측이 새벽 전수 수정·재검증 완료 보고됨: `handoffs/2026-12-24-sub-full-audit-report.md` (`ed40e73`, 00:30~02:10 KST)
   - 조치 내용: 표준 템플릿 전면 재작성(`gq-toc-box`, H2 번호 1~5, FAQ `Q./A.` 5쌍, `gq-disclaimer` 면책사항+AI 문구, `gq-source` 5링크, 분량 925 → 3,519자, 게이트 FAIL 7 → **0 PASS**). 공개 38편 중 PASS 37 / FAIL 1(기본 슬러그 `blog-post.html` 유지).
2. **1sub 3건 — 전기장판·자동차배터리·홈파티**
   - 토리 측이 새벽 94편 전수 재조사·31편 수정 완료 보고됨: `handoffs/2026-12-24-토리-1sub-audit-fix-done.md` (`376d860`, 02:05 KST)
   - 조치 내용: 3편 모두 목차·표 래퍼·`gq-disclaimer` 면책 박스·AI 문구·1차 출처 링크·관련글·alt 7장·분량 보강 완료(배터리 글 차단 링크 2개는 `safekorea.go.kr` HTTP 200 링크로 교체). 94편 라이브 문자 일치, 게이트 PASS 92 / FAIL 2(기본 슬러그 유지 1 + 2024/08 레거시 1).
3. **glow 3건 — `source`·`toc`**
   - 진진이 피드 22건 직접 조회로 제목·URL·누락 항목을 새벽에 이미 특정해 올림: `handoffs/2026-12-24-jinjin-glow-audit-check.md` (`d8dd0d2`)
   - 3건 URL:
     - `https://glow.gold-queen.com/2026/12/what-to-wear-in-seoul-at-christmas-2026.html` (`source` 없음, 외부 공식 링크 0건, 이미지 0장)
     - `https://glow.gold-queen.com/2026/12/seoul-christmas-eve-2026-cake-deadlines-crowds-getting-home-late.html` (`toc` 없음)
     - `https://glow.gold-queen.com/2026/12/ice-skating-seoul-christmas-rinks-rental-rules-best-times.html` (`toc` 없음, `source` 섹션 표기 없음)
   - `glow` 3건은 수정 완료 보고 아직 미수신(뚠빵이·말랑이 측 진행 대기). `glow` 수정 계정(`mama062624@gmail.com`) 전환이 필요하다고 말랑이 `handoffs/2026-12-24-mallang-daily-boost-start-1110.md`에 명시돼 있으므로 담당 계정 확인 필요.

