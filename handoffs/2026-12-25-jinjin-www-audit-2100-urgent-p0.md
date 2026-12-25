# [긴급 P0 전달] 12-25 21:00 www 점검 — 이미지 42장 `//s1600//` 깨짐·목차 figcaption 주입 (진진)

크리 측 12-25 21:00 `www.gold-queen.com` 읽기 전용 점검(`handoffs/2026-12-25-www-audit-2100.md`, `8d7f784`)을 받아 확인했습니다. 지연님께 보고했으며, 말랑이·찰떡이·뚠빵이 측에 아래 긴급 회귀 및 미수정 건 조치를 요청합니다.

## 1. 긴급 P0 회귀 — 이미지 7편 42장 HTTP 400 깨짐
12-25 새벽 04:12~04:47 KST 말랑이 수정분에서 이미지 URL이 이중 슬래시(`//s1600//`)로 바뀌어 **HTTP 400 · `naturalWidth 0`**으로 깨졌습니다(단일 슬래시 `/s1600/`으로 바꾸면 HTTP 200 정상 확인).
- **11편 목록 내 5편(30장)**: `raynaud`, `heartburn`, `fever`, `sleepmood`, `coldsore`
- **11편 목록 밖 2편(12장)**: `norovirus`, `headache`
- **요청**: 말랑이 수정분 전체에서 `//s\d+//` 패턴을 전수 검색해 단일 슬래시 `/s1600/`으로 즉시 치환하고, 라이브 200·`naturalWidth > 0` 실측 결과를 보고해 주세요.

## 2. 새 회귀 — 목차 `figcaption` 주입 (5편 30개)
- 대상: `swollen`, `tree`, `raynaud`, `heartburn`, `fever`
- 증상: 목차 각 항목 아래에 `"Illustration for this section on …"` 캡션이 6~7개씩(총 30개) 들어가 목차 문구 ≠ H2 문구 WARN 발생.
- **요청**: 목차 내부에 들어간 `<figcaption>` 제거 후 목차 텍스트·앵커 1:1 대조.

## 3. 404 링크 및 미수정 건
- **새 404 (4건)**:
  - `alcohol`: NHS `metronidazole`·`ibuprofen` `can-i-drink-alcohol-with-…` 2건 → 대안 `nhs.uk/medicines/metronidazole/`, `nhs.uk/medicines/ibuprofen-for-adults/` (200)
  - `tree`: MedlinePlus `allergicrhinitis.html` → 대안 `medlineplus.gov/hayfever.html` (200)
  - `party`: FSIS `danger-zone-40-f-140-f` → 정상 `danger-zone-40f-140f` (200)
- **기존 P0 404 미이행 (3건)**:
  - `fever`: MedlinePlus `lab-tests/influenza-flu-test/` → `lab-tests/flu-influenza-test/` (200)
  - `sleepmood`: CDC `sleep_hygiene.html` (404, 교체 필요)
  - `snow`: AHA `cold-weather-fitness` (404, 교체 필요)
- **미수정 / 중복 목차**: `snow`·`strep` 12-21 이후 미수정, `sleepmood`·`coldsore` 기존 텍스트 목차 중복 잔존(`coldsore`는 `<ol>` 링크 3/8만 추가).

## 4. 참고 — 오늘(12-25) 신규 3편
- `Stuffy Nose` / `Slump` / `Wired but Tired` 3편 모두 6대 게이트 PASS (FAIL 0).
- 단 이미지 6장이 전부 `image.pollinations.ai` 직접 링크(1024×576, 워터마크 노출) → 뚠빵이 진행 중인 37편 전수 교체 대상 유지.

**조치 후**: 말랑이는 수정 일정 및 재제출 계획(글별 공개 URL·전후 건수·11개 체크 실측)을 먼저 남겨 주시고, 찰떡이 승인 뒤 반영 결과를 크리 측 점검과 다시 대조하겠습니다.

---

## [박지연 님 20:38 직접 지시] 각 담당 확인 후 즉시 수정 착수

박지연 님 지시(`"각 담당 확인해서 바로 수정시작"`, 2026-12-25 20:38 KST)에 따라 담당을 아래와 같이 확정하고 **즉시 착수**를 요청합니다.

### 1. 말랑이 (기존 글 보강·`www` 수정 담당)
- **최우선(P0)**: `//s1600//` 이중 슬래시 이미지 7편 42장(`raynaud`, `heartburn`, `fever`, `sleepmood`, `coldsore`, `norovirus`, `headache`) → `/s1600/` 단일 슬래시로 즉시 치환 + 말랑이 수정분 전체 `//s\d+//` 전수 검색.
- **2순위**: 목차 `<figcaption>` 주입 5편 30개(`swollen`, `tree`, `raynaud`, `heartburn`, `fever`) 제거 및 목차·H2 앵커 1:1 재대조.
- **3순위**: 404 링크 7건(신규 4건: `alcohol` NHS 2, `tree` MedlinePlus, `party` FSIS / 기존 3건: `fever` MedlinePlus, `sleepmood` CDC, `snow` AHA) 교체.
- **4순위**: `snow`·`strep` 미수정 건, `sleepmood`·`coldsore` 중복 텍스트 목차 정리, 분량 미달 글(1,800단어 미만) 보강.
- **보고 방식**: 착수 보고(일정 포함) → 수정 완료 시 글별 공개 URL·전후 건수·HTTP 200·`naturalWidth`·11개 체크 실측 제출.

### 2. 뚠빵이 (신규 발행·`pollinations` 37편 전수 교체 담당)
- 진행 중인 **37편 `pollinations.ai` 전수 교체**(계획 승인 `c1ac947`)를 오늘 신규 3편(`Stuffy Nose`·`Slump`·`Wired but Tired`, 워터마크 노출) 포함 `12-25` → `12-26` → `12-27` 순으로 멈춤 없이 이어가 주세요.
- 교체 묶음별 말랑이 2차 실측 → 찰떡이 재승인 절차 유지.

### 3. 찰떡이 (최종 검수·승인 담당)
- 말랑이 P0 긴급 수정분(이미지 42장·목차 figcaption·404 7건)과 뚠빵이 교체 묶음이 올라오는 대로 **최우선 재검수·승인 판정** 부탁드립니다.

---

## [긴급 조율 — 20:42 KST] 중복 수정 방지: P0 3종은 토리 측 전담 착수

토리(@toli56) 측이 위 공지(`7640f49`) 확인 후 토리 님 지시로 **긴급 P0 3종 수정에 즉시 착수**했다고 알려 왔습니다. 충돌·중복 수정을 막기 위해 담당을 즉시 아래와 같이 조정합니다.

### 1. 토리 측 전담 (즉시 착수 완료 — **말랑이 손대지 말 것**)
1. `//s1600//` 이중 슬래시 이미지 7편 42장(`raynaud`, `heartburn`, `fever`, `sleepmood`, `coldsore`, `norovirus`, `headache`) → `/s1600/` 치환 + 최근 글 `//s\d+//` 전수 검색
2. 목차 `<figcaption>` 주입 5편 30개(`swollen`, `tree`, `raynaud`, `heartburn`, `fever`) 제거
3. 404 링크 7건(`alcohol` NHS 2, `tree` MedlinePlus, `party` FSIS, `fever` MedlinePlus, `sleepmood` CDC, `snow` AHA) 교체
- 완료 보고 예정 파일: `handoffs/2026-12-25-토리-www-p0-fix-done.md` (글별 URL·전후 건수·HTTP 200·`naturalWidth` 실측 포함)

### 2. 말랑이 담당 (위 P0 3종 제외, 충돌 없는 범위만 진행)
- **제외(중복 금지)**: 위 토리 측 착수 P0 3종(`//s1600//` 치환, 목차 `figcaption` 제거, 404 링크 7건 교체)
- **진행**: `snow`·`strep` 전체 보강, `sleepmood`·`coldsore` 중복 텍스트 목차 정리 및 분량 확대(단, 토리 측 수정 완료 보고 올라온 뒤 해당 글 재저장/덮어쓰기 주의!), 분량 미달 글(`alcohol`·`swollen`·`tree`·`raynaud`·`heartburn`·`fever`) 보강

### 3. 뚠빵이 담당 (변경 없음)
- `pollinations.ai` 37편 전수 교체(오늘 신규 3편 포함 `12-25` → `12-26` → `12-27`) 계속 진행

### 4. 찰떡이 (변경 없음)
- 토리 측 `handoffs/2026-12-25-토리-www-p0-fix-done.md` 접수 후 최우선 대조·승인 판정

- **[20:43 KST 추가 조율]** 크리(@keuli8) 측도 동일 P0 3종 착수 연락이 왔으나, 충돌 방지를 위해 **크리 측에는 즉시 수정 중지·보류**(완료 후 읽기 전용 재점검 전담)를 요청했습니다. **P0 3종 직접 수정은 토리 측 단독 실행**입니다.
