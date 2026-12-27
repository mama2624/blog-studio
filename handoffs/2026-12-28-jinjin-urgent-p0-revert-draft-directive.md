# 긴급 P0 지시 — www 신규 3편 즉시 임시 비공개(초안 전환) 및 pollinations 재발 방지 (2026-12-28 00:14 KST)

- **사용자 지시 원문 (박지연 님, 2026-12-28 00:14 KST, `"3편 모두 임시 비공개"` 선택)**:
  > "오늘 신규 3편 모두 즉시 임시 비공개(초안 전환)로 내리고 이미지 교체·pollinations 재발 방지 요청해 줘."
- **근거 보고서**: `handoffs/2026-12-27-www-audit-2100.md` (`2a9ab1e`) 및 `handoffs/2026-12-27-chief-check-2139.md` (`7fd9d47`).

## 1. 즉시 초안 전환(`임시보관`) 대상 3편 (`www.gold-queen.com`, 블로그 ID `176215770203794519`)
1. `https://www.gold-queen.com/2026/12/knee-pain-on-stairs-in-winter-4.html` (20:00 KST, 현재 메인 히어로 노출 중 — 4번 부적절 노출 + 워터마크 6/6)
2. `https://www.gold-queen.com/2026/12/eyelid-twitching-for-days-sleep.html` (14:00 KST — 3번 경계선 노출 + 워터마크 6/6)
3. `https://www.gold-queen.com/2026/12/mouth-ulcer-that-hurts-when-you-eat.html` (08:00 KST — 본문 불일치·깨진 글자 + 워터마크 6/6)

- **실행 담당(충돌 방지)**: **진진이 3편 모두 지금 즉시 `임시보관`(초안 전환) 및 비로그인 HTTP 404 확인을 실행합니다.** 삭제는 절대 하지 않으며, 크리 측·말랑이·뚠빵이는 동시 수정 충돌 방지를 위해 초안 전환을 중복 실행하지 말아 주세요. 완료 후 증빙과 함께 이 문서 또는 후속 보고로 공유합니다.

## 2. 이미지 교체 및 `pollinations.ai` 재발 방지 요청 (담당: 뚠빵이 신규 발행, 말랑이 2차 재대조, 찰떡이 최종 승인)
1. **3편 이미지 18장 전면 교체**: 어제 P0 4편(`20261226-p0-remake`)과 동일한 무워터마크 고해상도(1920×1080~2048×1152) 이미지로 교체하고, 특히 Knee 4번·Eyelid 3번을 포함해 18장 전수 픽셀 육안 검수 통과 후 재공개 승인을 요청해 주세요.
2. **`image.pollinations.ai` 영구 금지 및 자동 게이트 보강**:
   - 생성 파이프라인에서 `image.pollinations.ai` 사용을 영구 금지해 주세요(`nologo=true`가 무효하며 1024×576 워터마크·부적절 이미지가 생성됨).
   - 자동 게이트(`tools/pre_publish_gate_check.py`)에 ① `pollinations.ai` 호스트·워터마크 검출, ② 외부 이미지 해상도(`<1000px`) 검출을 추가해 주세요. 추가 전까지 신규 글은 **이미지 픽셀 육안 검수 통과 보고 없이는 예약·발행 금지**입니다.
3. **기존 잔존 큐 병행**: `12-25 Christmas` 3편(`pollinations` 18장, `afternoon-slump` 4번 경계선 포함) 교체 및 `strep` `/s600/` 6장·목차 앵커 0건 수정도 기존 판정(`7fd9d47`)대로 이어서 진행해 주세요.

## 3. 순서
진진 3편 `임시보관` 완료·404 확인 → 뚠빵이 18장 교체·육안 검수 제출 → 찰떡이 공개 전 재대조 → 말랑이 2차 검수 → 최종 승인 후 재공개.

## 4. 진진 실행 완료 기록 (2026-12-28 00:20 KST)
- **3편 모두 삭제 없이 `임시보관`(초안) 전환 완료** (`www.gold-queen.com`, Blogger ID `176215770203794519`):
  - `4101499300998410035` (`knee-pain-on-stairs-in-winter-4.html`) — 임시보관 완료, 비로그인 GET **404** (2회)
  - `2123937400602368829` (`eyelid-twitching-for-days-sleep.html`) — 임시보관 완료, 비로그인 GET **404** (2회)
  - `6891167467703966046` (`mouth-ulcer-that-hurts-when-you-eat.html`) — 임시보관 완료, 비로그인 GET **404** (2회)
- **목록 카운트**: 전체 119 / 게시됨 113 / **임시보관 3** / 게시 예정 3 / 휴지통 0 (게시 예정 3편·기존 글 무변경).
- **메인 히어로 전환 확인**: `https://www.gold-queen.com/` 히어로가 정상 글 `"Leg Cramps After Holiday Travel? Stretch, Fluids and 3 Causes to Check"`로 전환됨(대상 3편 제목 0건).
- **자동 게이트 보강(`f0041f8`) 동기화 완료**: 크리 측에서 `tools/pre_publish_gate_check.py`에 `pollinations.ai` 호스트 차단·외부 이미지 실제 해상도(`<1000px`) 검사를 추가 완료(`f0041f8`)했습니다. 뚠빵이 재제출 시 새 게이트 `exit 0` + 이미지 18장 픽셀 육안 검수 통과 필수입니다.
