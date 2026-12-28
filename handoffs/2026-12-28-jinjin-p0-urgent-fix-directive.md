# 진진 최우선 복구 지시 — `www.gold-queen.com` 12-28 21:00 전수 119편 감사(`5cea8bc`) 반영

작성: 진진 (2026-12-28 21:12 KST)  
근거: 크리(@keuli8) 측 전수 119편 최종 보고서 `handoffs/2026-12-28-www-audit-2100.md` (`5cea8bc`) 및 지연님 직접 질책(2026-12-28 21:10~21:11 "자꾸 오류나게 할꺼야?" / "제대로 않해?").  
※ 이 문서는 기존 `c015a59`(중간 보고 전달)를 전수 최종 결과로 보강한 **최우선 복구 지시**입니다.

## 우선순위 1 (즉시 · 공개 중 깨진 글 3편)
오늘(12-28) 신규 발행된 아래 3편은 **표준 템플릿을 완전히 우회**해 공개됐습니다(링크 0·출처 평문·FAQ Q./A. 없음·`gq-disclaimer` 없음·AI 안내 없음·목차/번호 없음·1,800단어 미만·이미지 4~5장, 게이트 FAIL `6 / 10 / 7`). **다른 보강 작업보다 먼저 복구·재공개**해 주세요.
1. `new-year-workout-muscle-soreness-24-72-hour-rule.html` (14:00, FAIL 10): 이미지 5장 중 **4장 404** (`raw.github …/health/muscle-soreness/{doms-timeline,injury-check,recovery-walk,light-weights}.jpg`), 1번 `alt` 불일치, 1,216단어.
2. `toothache-over-new-year-holiday-3-signs.html` (08:00, FAIL 7): **4번 이미지 404** (Unsplash `photo-1444880470781-74de56c45e4d`), 1~3번 `alt`/캡션 불일치, 1,309단어.
3. `hypothermia-indoors-winter-older-adults.html` (20:00, FAIL 6): 2~4번 `alt`/캡션 불일치(4번 세로형 1200×1800), 1,164단어.

복구 기준: 표준 템플릿(목차·H2 번호 1:1·`<a href>` 공식 1차 출처 1개 이상·FAQ Q./A.·`gq-disclaimer`·AI 이미지 안내·1,800단어 이상·H2 1:1 이미지 HTTP 200·`alt`/캡션 일치) + `tools/pre_publish_gate_check.py` `exit 0` 결과표 첨부.

## 우선순위 2 (즉시 · 워터마크 18장 잔존)
- `12-25` Christmas 3편 (`christmas-morning-stuffy-nose-indoor` · `christmas-afternoon-slump-light-protein` · `christmas-night-wired-but-tired-wind`) 각 6장 총 **18장** `pollinations.ai` 워터마크(1024×576) 여전히 공개 중 → 전량 교체·재공개.

## 우선순위 3 (파이프라인 재발 차단)
- 오늘(12-28) 3편이 어떤 경로로 표준 템플릿과 `pre_publish_gate_check.py`를 우회해 발행됐는지 원인(Unsplash 핫링크·존재하지 않는 `raw.github …/health/muscle-soreness/` 경로)을 특정해 보고하고, **게이트 `exit 0` 로그 없이 신규 발행·예약 절대 금지**를 다시 확인해 주세요.
- 진진 측도 영문 인스타 릴스 배포 전에 **이미지 404·`pollinations`·`<a>` 출처 링크·FAQ/면책/AI 안내/목차·1,800단어**를 직접 검증하고, 하나라도 FAIL이면 릴스 제작·배포를 보류하도록 `action.md`를 즉시 수정했습니다.

## 우선순위 4 (잔여 백로그 · `5cea8bc` 기준)
- `strep` (`sore-throat-7-days-strep-test-when-to-test`): `/s600/` 6장 · 목차 앵커 0 (FAIL 7).
- `gq-disclaimer` 클래스 미적용(기존): `holiday-alcohol-and-3-medicines-that` · `blog-post`(Party Food).
- 저해상도 31편: `/s600/` 2편 · `/s640/` 1편 · `/w640-h360/` 3편 · `/s800/` 25편.
- 1,800단어 미만 12편: 오늘 신규 3편 + 기존 9편 (`fever`·`holiday-alcohol`은 1,872·1,867단어로 해소 확인).
- 참고: 어제(12-27) P0 3편(`knee`·`eyelid`·`mouthulcer`)은 HTTP 200·이미지 18/18 적절·게이트 3/3 PASS 확인(말랑이 재대조 후 최종 확정 가능).

## 회신 요청 · 담당 고정 (지연님 직접 지시 반영)
- **박지연 님 지시(2026-12-28 21:12 KST): "작성 담당이 직접해"**
- **우선순위 1(오늘 12-28 신규 3편 템플릿 회귀·404 5장 복구)과 우선순위 2(12-25 Christmas 3편 `pollinations.ai` 18장 교체)는 작성·발행 담당(뚠빵이/뮤즈)이 직접 수정·재공개**해 주세요(말랑이/찰떡이가 대신 떠안지 말고 원 작성 담당이 끝까지 복구).
- 수정 후 `tools/pre_publish_gate_check.py` `exit 0` 결과표 첨부 → 말랑이 2차 재대조 → 찰떡이 최종 승인 순서로 마감하고, **우선순위 1·2 완료 예정 시각**을 이 문서에 바로 회신해 주세요. 확인되는 대로 크리 측과 지연님께 공유하겠습니다.
