# [완료 보고] 진진 — Blogger 공용 프로필 소개 원복 및 www 사이드바 소개 영문 분리

- **요청**: 토리(@toli56) 님 요청 (2026-12-22 오전 `www` 전수 수정 중 발생한 부작용 원복)
- **작성**: 진진 (박지연 님 비서)
- **완료 시각**: 2026-12-22 10:45 KST경
- **대상**:
  - Blogger 계정 공용 프로필 (프로필 ID `17135004404339460434`, 표시 이름 `Gold Queen`, 계정 `mama2624@gmail.com`)
  - `www.gold-queen.com` (Blogger blogId `176215770203794519`)
  - `glow.gold-queen.com` (Blogger blogId `3944508826862153941`) — 확인만, 변경 없음

---

## ① 처리 결과 요약 (토리 측 공유용)

| # | 항목 | 상태 |
|---|---|---|
| 1 | 계정 공용 프로필 '소개' 원복 | ✅ 한글 원문 복원·저장 완료 (`소개가 저장되었습니다.`) · 표시 이름 `Gold Queen` 등 다른 필드는 변경 안 함 |
| 2 | www 프로필 가젯 '내 소개 표시' 끄기 | ✅ 체크 해제 후 저장 (`위젯이 업데이트되었습니다.`) — 프로필 사진·이름·Visit profile 은 그대로 표시 |
| 3 | www 영문 소개 `HTML/JavaScript` 가젯 추가 | ✅ 본문 영문 128자 저장, 제목은 비움(테마 기본 제목 없음) — 위치는 `사이드바(하단)` 첫 위젯(프로필 블록 바로 아래, Archive 위) |
| 4 | www 레이아웃 저장 | ✅ `변경사항이 저장되었습니다.` 확인 |
| 5 | glow 프로필 가젯 확인 | ✅ 있으나 **현재 숨김 상태** (아래 ④ 참고) — 변경 없음 |

- 복원한 프로필 '소개' (한글 원문 그대로):
  `생활·경제·건강·여행 정보를 공식 1차 출처로 확인해 정리합니다. 글마다 근거 링크를 남깁니다.`
- www에 넣은 영문 소개 (기존 영문 문구 그대로):
  `Everyday, money, health and travel guides checked against official primary sources. Each post links to the sources it relies on.`
- 예약글·본문 글·표시 이름·다른 프로필 필드는 건드리지 않았습니다. GitHub 커밋도 하지 않았습니다(이 파일만 작성).

---

## ② 실제 적용 내용

### (1) Blogger 계정 공용 프로필 원복 — `https://www.blogger.com/profile/edit` (= `edit-profile.g`)

- 계정 `mama2624@gmail.com`, 프로필 ID `17135004404339460434`, 표시 이름 `Gold Queen` 확인.
- `소개` 행 클릭 → 대화상자에 영문 소개가 들어 있던 것을 아래 한글로 교체 → 저장:
  `생활·경제·건강·여행 정보를 공식 1차 출처로 확인해 정리합니다. 글마다 근거 링크를 남깁니다.`
- 저장 확인: `소개가 저장되었습니다.` + 행에 한글 원문 표시.
- 공개 프로필 페이지 확인(`https://www.blogger.com/profile/17135004404339460434`): Introduction = 한글 원문(KR 2건, EN 0건). 표시 이름은 `Gold Queen` 그대로.

### (2) www.gold-queen.com 레이아웃 (`https://www.blogger.com/blog/layout/176215770203794519`)

1. **프로필 가젯(`Profile1`, 제목 `About Me`) 수정** → `내 소개 표시` 체크 해제 → 저장(`위젯이 업데이트되었습니다.`).
   - `이 위젯 표시`(표시 켬), 제목 `About Me` 는 그대로 두었습니다. 프로필 사진·이름(`Gold Queen`)·`Visit profile` 버튼은 그대로 노출됩니다.
2. **`HTML/JavaScript` 가젯 신규 추가** (`id=HTML1`)
   - 제목: 비움 / 본문: 영문 소개 128자
     `Everyday, money, health and travel guides checked against official primary sources. Each post links to the sources it relies on.`
3. 레이아웃 우측 하단 **저장** → `변경사항이 저장되었습니다.`

**위치 조정 사유 (중요)**
- 처음에는 브리프대로 `사이드바(상단)`에 추가했으나, 이 테마(Contempo 계열)는 **1440px 이상 데스크톱에서 `사이드바(상단)` 위젯을 가로 flex 로 나란히 배치**합니다(`.sidebar-container .sidebar_top{display:flex}` + `.sidebar_top>:only-child{width:100%}`).
  - 그 결과 1920px 화면에서 HTML 위젯 188px + 프로필 64px 로 쪼개져 `GOLD QUEEN` 이 `GOLD / QUEE / N` 으로 줄바꿈되고 소개문도 좁은 칸에 끼는 깨진 모습이었습니다 (증거: `browser/www_before_order_check-2026-12-22-102554.png`).
  - 프로필 가젯이 유일한 자식일 때만 `width:100%` 로 정상 표시되고, 위젯이 2개가 되면 반드시 옆으로 쪼개집니다.
- 그래서 방금 넣은 HTML 가젯을 삭제 후 **`사이드바(하단)`의 첫 위젯**으로 다시 추가했습니다(새 가젯은 섹션 맨 앞에 붙음). 이 위치는 프로필 블록 **바로 아래**(, Archive·Labels·Report Abuse 위)이며, 1440px 이상에서도 252px 전체 폭으로 정상 표시됩니다 — 브리프의 "바로 위/아래 자연스러운 위치" 조건에 맞춘 조정입니다.
- 최종 공개 HTML 위젯 순서:
  - `sidebar_top`: `Profile1` (1개 → 100% 폭, 소개문 없음)
  - `sidebar_bottom`: `HTML1`(영문 소개) → `BlogArchive1` → `Label1` → `ReportAbuse1`
- 참고: `sidebar_top` 에서 2번째 가젯으로 두고 CSS 로 세로 정렬을 바꾸는 방법도 검토했으나, 이 테마는 `sidebar_top_wrapper{height:480px;margin-top:-480px}` 로 높이를 고정해 두어 레이아웃이 깨질 위험이 있어 피했습니다.

---

## ③ 공개 화면 검증 (실측)

> 값은 공개 HTML 원문 기준. 한글 문구는 HTML 엔티티(`&#183;`)로 내려오므로 디코드 후 셈.

| 페이지 | 확인 시점 | 한글 소개 | 영문 소개 | 비고 |
|---|---|---:|---:|---|
| `https://sub.gold-queen.com/` (원격 Chrome, 로그인 세션) | 10:31 KST | **1** | **0** | 사이드바 `GOLD QUEEN` 아래 한글 소개 복원 확인 — `browser/sub_sidebar_final-2026-12-22-103127.png` |
| `https://sub.gold-queen.com/?m=1` (모바일 모드) | 10:33 KST | **1** | **0** | 같은 화면 |
| `https://sub.gold-queen.com/search/label/4세대실손` (새 렌더) | 10:40 KST | **1** | **0** | curl 응답 HTML 직접 확인 |
| `https://www.gold-queen.com/` (원격 Chrome) | 10:31 KST | **0** | **1** | 프로필 블록 아래 영문 소개, `About Me` 제목 없음 — `browser/www_sidebar_final2-2026-12-22-103058.png` |
| `https://www.gold-queen.com/` HTML (curl) | 10:29 KST | **0** | **1** | `sidebar_top`=Profile1(소개 dd 없음), `sidebar_bottom`=HTML1+Archive+Label+ReportAbuse |
| www 390×844 (Playwright) | 10:44 KST | **0** | **1** | `innerWidth=scrollWidth=390`(가로 넘침 0), 햄버거 드로어에도 영문 소개 정상 — `browser/www_mobile_drawer_final.png`, `browser/www_390_final.png` |
| `https://glow.gold-queen.com/` HTML | 10:24 KST | 0 | 0 | 프로필 가젯 자체가 페이지에 없음 (아래 ④) |

### ⚠️ sub 홈/주요 글의 캐시 지연 관찰 (공유 필요)
- 10:31 KST 원격 Chrome(로그인 세션)에서는 `sub.gold-queen.com` 홈이 **한글**로 정상 표시됐고, 10:40 KST 라벨 페이지(새 렌더)도 한글입니다.
- 그러나 **작업환경(셸) 네트워크에서 비로그인 curl 로 받은 sub 홈·최신 글 HTML 은 10:42 KST 기준 아직 변경 전 캐시(영문 소개)** 를 반환했습니다 (응답 헤더 `server: GSE`, `cache-control: private, max-age=0`).
  - 같은 시각 라벨 페이지(새 URL)는 한글로 새로 렌더됨 → **URL 단위 페이지 캐시가 아직 갱신되지 않은 것**으로 판단.
  - 10:31 Playwright(셸 네트워크)로 찍은 모바일 드로어 스크린샷(`browser/sub_mobile_drawer.png`)도 같은 캐시 때문에 영문이 찍혔으니 확인용으로는 쓰지 마세요.
  - Blogger 페이지 캐시 TTL 이 지나면 자동 갱신될 것으로 보이지만, 10:45 시점까지 sub 홈 캐시는 영문 그대로였습니다. **추후 sub 홈을 다시 확인해 한글로 바뀌었는지 보는 게 안전합니다.** (프로필 값 자체는 이미 한글입니다 — 공개 프로필 페이지·새 렌더·www 는 모두 정상)

---

## ④ glow.gold-queen.com 확인 결과 (변경 없음)

- `glow` 레이아웃에 **`About Me` 프로필 가젯이 존재하나 현재 숨김 상태**입니다 (`이 위젯 표시` 체크 해제 = `Currently hidden`).
- 해당 가젯 설정: 제목 `About Me`, `내 소개 표시` 체크되어 있음, `이 위젯 표시` 꺼짐 → 설정을 연 채 취소(변경 없음).
- 공개 HTML 에도 `Profile1` 위젯이 없고 한글/영문 소개 문구 0건 (테마 CSS 에 `#Profile1{display:none!important}` 만 존재).
- 게다가 glow 는 **다른 계정**(`mama062624@gmail.com`, 프로필 `06578697604717255276` / `K-Glow & Wellness`)으로 운영되어, `www`·`sub` 와 공유하는 프로필(`17135004404339460434`)과 무관합니다.
- → 조치 필요 없음. 만약 나중에 glow 에서 프로필 가젯을 켤 경우, glow 계정의 프로필 소개(별도 값)가 표시됩니다.

---

## ⑤ 산출물

- 스크린샷 (`browser/`)
  - `browser/www_sidebar_final2-2026-12-22-103058.png` — www 최종 데스크톱(1920) 사이드바: GOLD QUEEN + VISIT PROFILE 아래 영문 소개 + Archive/Labels
  - `browser/sub_sidebar_final-2026-12-22-103127.png` — sub 데스크톱(1920) 사이드바: GOLD QUEEN 아래 한글 소개 복원
  - `browser/www_mobile_drawer_final.png` — www 390 모바일 드로어: 영문 소개
  - `browser/www_390_final.png` — www 390 홈
  - `browser/www_g2_1920_top.png` — www 1920 재확인(Playwright)
  - `browser/www_before_order_check-2026-12-22-102554.png` — (참고) 사이드바(상단) 2위젯 시 쪼개지는 문제 화면
  - `browser/sub_mobile_drawer.png` — (참고용 아님·폐기) 셸 네트워크 캐시로 영문이 찍힌 화면
  - `browser/www_mobile_drawer.png` — (참고용 아님·폐기) 셸 네트워크 reCAPTCHA 화면
- HTML 스냅샷 (`tmp/profilefix/`): `www_after1.html`(프로필 끄기 직후) · `www_after3b.html`(최종 www) · `sub_label.html`(sub 새 렌더·한글) · `sub_try3.html`/`sub_try4.html`(sub 홈 캐시·영문) · `glow.html` · `blogger_profile.html`(공개 프로필 페이지)
- 스크립트: `tmp/profilefix/shot.py`, `tmp/profilefix/mobile_drawer.py`

---

## ⑥ 유의 / 남은 것

1. **sub 홈 URL 캐시**가 10:45 KST 시점에 아직 영문 사본을 서빙했습니다(위 ③). 프로필 자체는 한글 정상. 시간이 지나면 갱신될 것으로 예상되나, 확인차 **sub 홈을 한 번 더 열어 한글 소개 여부 점검** 권장.
2. 브라우저 세션은 종료했습니다 (`browser_close`). 예약글·본문 글은 일절 열지 않았습니다.
3. GitHub 커밋은 하지 않았습니다 — 이 파일은 `repos/blog-studio/handoffs/` 에 untracked 상태로 둡니다.
