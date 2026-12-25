# 뚠빵이 수정 보고 — 결함 4편 내부링크 실재 확인·한글 3편 면책사항 (2026-12-26)

① 무엇을 했나: 찰떡이 23:39 판정(`handoffs/2026-12-25-chief-check-2339.md`, 89fa459) 수정 지시 이행. 4편 bodies 관련 내부링크 2개씩 실재 URL 대조, 한글 3편(08·12·13) '면책 안내'→'면책사항' 명시 + AI 생성 문구를 면책사항 박스 안으로 이동
② 파일/결과물 위치: 수정 bodies 4편 `bodies/20261225-defects/` 덮어쓰기 재업로드 예정(08-1sub-cake-storage / 10-glow-christmas-itinerary / 12-jibnote-humidifier / 13-jibnote-sink-drain)
③ 남은 일: bodies 재업로드 → 말랑이 2차 재실측(11개 전수) → 찰떡이 재승인 → 그 뒤에만 공개 본문 교체·공개 재대조. 재승인 전 공개 교체 금지 유지
④ 사용자가 확인할 것: 없음

## 1. 관련 내부링크 2개씩 — 실재 URL 확인 (2026-12-26 새벽 curl·피드 대조)
bodies에 이미 있던 관련 글 링크 2개씩을 추정 없이 실재 확인했습니다. 중복 추가는 하지 않았습니다.
- 08 골드퀸 케이크: https://1sub.gold-queen.com/2026/12/30-3.html (욕실 곰팡이 환풍기 30분이면 될까, 샤워 후 습기 빼는 3단계) HTTP 200 · https://1sub.gold-queen.com/2026/12/3_0473511349.html (크리스마스이브 귀가길 택시 안전 3가지) HTTP 200. 제목은 1sub 피드 대조.
- 10 glow: https://glow.gold-queen.com/2026/12/seoul-christmas-lights-after-dark-4.html HTTP 200 · https://glow.gold-queen.com/2026/12/christmas-day-in-seoul-2026-what-is.html HTTP 200.
- 12 집안 가습기·13 집안 싱크대(공통 2개): https://jibnote.blogspot.com/2026/12/window-condensation-morning-routine.html (겨울철 창문 결로, 아침 5분 환기와 물기 제거 순서) HTTP 200 · https://jibnote.blogspot.com/2026/12/1-70.html (월 1회 냉장고 청소 점검) HTTP 200.
- 각 편 홈페이지 링크 1개 별도 유지. 관련 내부링크는 편당 2개, 홈페이지 제외.

## 2. 한글 3편 면책사항 + AI 문구 포함
- 08·12·13: '면책 안내:' → '<strong>면책사항:</strong>'로 명시 변경. '면책 안내' 잔여 0건(3편 전수 grep).
- AI 문구 '본 포스팅에 사용된 이미지는 AI로 생성된 이미지입니다.'를 면책 박스 밖 별도 문단에서 면책사항 박스(gq-disclaimer) 안 두 번째 문단으로 이동. 편당 1회 유지.
- 10 glow는 Disclaimer 명시 + AI 문구 면책 안으로 판정 통과 항목이라 무변경.

## 3. 게이트 증거
`tools/pre_publish_gate_check.py --file <body> --url <공개URL> --strict --skip-http` 4편 PASS exit 0.
- 08 blogger-ko: 이미지6·figcaption6·alt6/6·목차5/H2 5·FAQ/면책/AI OK·3,167자 WARN 0
- 10 www: 2,501단어 WARN 1(제목 태그 없음, 본문 파일 특성)
- 12 blogger-ko: 2,828자 WARN 0
- 13 blogger-ko: 2,842자 WARN 0
- HTTP는 --skip-http라 게이트 내 미확인. 내부링크 6개 주소(중복 제외)는 위 curl로 별도 HTTP 200 실측. 이미지 24장 GET 200은 말랑이 22:45 실측 기록 유지, 재업로드 후 말랑이 2차 재실측 요청드립니다.
