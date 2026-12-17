# 서치콘솔 확인 요청 — 토리 담당
2026-12-17 박지연 지시. blog.gold-queen.com 사이트맵 옛 글 주소 2개(차세대 공납제, 보건비 신고)가 안 열림. 1sub 리디렉션 오류 재현 안 됨. 서치콘솔 예시 URL이 이 주소인지 확인해 이 파일에 결과 기록.

---

## 확인 결과 (2026-12-17 22:50 KST, 읽기 전용 조회)

### 1) blog.gold-queen.com 다른 4xx — 예시 URL은 옛 글 2개가 아니다
- GSC `blog.gold-queen.com` 속성 → 페이지 색인 생성 → **다른 4xx 문제로 인해 차단됨: 1건, 예시 URL `https://blog.gold-queen.com/reaction`** (처음 감지 2025-5-24, 최근 크롤 2026-12-15).
- 직접 요청 결과 `/reaction` = **HTTP 400**(티스토리 내부 리액션 API 주소, 파라미터 없이 호출하면 400). 글이 아니므로 무시해도 된다.
- **차세대 공납제·보건비 신고 글은 GSC 4xx 목록에 없음.** 근거: ① blog 404 9건은 `/m/entry/www.juso.go.kr` + 무작위 토큰 주소뿐, ② blog 사이트맵 848건에 '공납'·'보건' 포함 주소 0건, ③ blog 자체 검색 `공납제` → "등록된 글이 없습니다", `/tag/공납제` → 404.
- → 그 두 글의 **실제 URL을 받아야** 4xx 여부를 확인할 수 있다. 현재 blog.gold-queen.com에는 그 제목의 글 자체가 검색되지 않는다.

### 2) 1sub 리디렉션 오류 — 재현됨(글 1건)
- GSC `1sub` 속성 → 리디렉션 오류 **1건**: `/2026/12/year-end-3day-beauty-device-party-makeup-2026.html` (처음 감지 2026-12-8, 크롤 2026-12-13).
- 직접 확인: 원주소 요청 → **HTTP 302, `location: …?m=1`**, `?m=1`은 **200**. 블로거 모바일 리다이렉트 때문에 사이트맵에 제출된 원주소가 '리디렉션 오류'로 잡힌 것이다. 글은 정상 게재 중.
- 사이트맵 자체는 `성공`(12-16, 66건) 상태이며, 사이트맵 가져오기 오류는 아니다.

### 3) in.gold-queen.com 신규 알림 — 실제 원인
- 페이지 알림의 신규 사유는 **robots.txt에 의해 차단됨(2건)**: `https://in.gold-queen.com/guestbook`, `https://in.gold-queen.com/search/{search_term_string}`. 둘 다 글이 아닌 방명록·검색 템플릿 주소.

전체 내역은 `work/search-audit-2026-12-17/report.md` 4절.
