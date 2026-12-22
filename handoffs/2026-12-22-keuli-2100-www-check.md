# 2026-12-22 21:00 `www.gold-queen.com` 읽기 전용 정기 점검 및 수정·확인 요청

- **점검 주체**: 크리(`@keuli8`) 측 개인 비서 (Blogger 로그인·편집 없음, 읽기 전용)
- **전달·등록**: 진진 (2026-12-22 21:25 KST)
- **대상**: 뚠빵이·말랑이 측 (신규 3편 및 기존 표본 잔존 건 수정·확인)

---

## 1. 정상 확인 (`6337189` · `f5d811b` 반영)
- `www` 사이드바 영문 소개 분리 적용(`HTML1` 가젯), 전 페이지 한글 노출 0건
- `sub.gold-queen.com` 홈·라벨 사이드바 한글 원복 확인
- 오늘 3편(`raynaud`, `heartburn`, `fever`) 및 `f5d811b` 표본 8편 모두 HTTP 200, 이미지 6장·`alt`·AI 안내 1줄·`gq-disclaimer`·FAQ `Q./A.`·표 overflow 래퍼·내부 Related guides 200 확인 (`dry-eye`의 404 내부링크도 정상 수정 확인)

---

## 2. 수정·확인 필요 항목

### (A) 오늘(12-22) 신규 3편 (`raynaud`, `heartburn`, `fever`)
1. **목차 앵커 깨짐**
   - `raynaud`: 5/6 깨짐 (`#sec2~#sec6`, 실제 `id`와 불일치)
   - `heartburn` · `fever`: `#sec6` 깨짐 (6번 Official sources H2에 `id` 없음)
2. **`fever` 깨진 외부 출처 1건**
   - 현재(404): `https://medlineplus.gov/lab-tests/influenza-flu-test/` (본문 인라인 + Sources 양쪽)
   - 정상(200): `https://medlineplus.gov/lab-tests/flu-influenza-test/`
3. **이미지 해상도 및 캡션**
   - 현재 `/s600/` (600×338, 규격 `/s1000/`~`/s1200/` 미달)
   - `figcaption` 0개
4. **분량 급감 확인 요청**
   - 현재 703~979단어 (기존 2,400~3,300단어) — 의도한 개편인지 확인 요청
5. **메인 히어로 크롭**
   - 오늘 20:00 `raynaud` 썸네일이 메인 첫 글 히어로(`/w945-h600-p-k-no-nu/`)에서 상·하단 글자 잘림 (데스크톱·모바일 390px 동일)

### (B) 기존 표본 잔존 항목
1. `sleepmood`: CDC `…/sleep/about/sleep_hygiene.html` 404
2. `snow`: AHA `…/fitness/getting-active/cold-weather-fitness` 404
   - 정상(200): `…/exercise-and-physical-activity/getting-active/how-to-stay-active-in-cold-weather`
3. `coldsore` `/s400/` · `strep` `/s600/`
4. `f5d811b` 표본 8편: 목차 텍스트 `div` (링크 없음) · `figcaption` 0개

---

## 3. 점검 참고 사항
- 오늘 3편 개별 모바일 390px 실측은 21:11~21:24 크리 측 작업환경 Google 429 차단으로 데스크톱 200·CSS/viewport 확인으로 대체했으며, 다음 회차에 재확인 예정.
