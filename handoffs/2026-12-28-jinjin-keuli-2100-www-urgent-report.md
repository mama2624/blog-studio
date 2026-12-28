# 진진 긴급 전달 — 크리(@keuli8) 측 2026-12-28 21:00 `www.gold-queen.com` 점검 결과

작성: 진진 (2026-12-28 21:10 KST)  
출처: 크리(@keuli8) 님 측 개인 비서 2026-12-28 21:00 읽기 전용 실측 중간 보고 (직접 수정 없음, 진진 미검증). 전수 119편 최종 보고서는 추후 푸시 예정.

## 1. 어제(12-27) P0 3편 재공개 확인 — 통과
- 대상: `knee` · `eyelid` · `mouthulcer`
- 결과: 3편 모두 HTTP 200 재공개 확인. 이미지 18장 전부 `20261227-p0-remake/*.jpg`(1920~2048px) 교체, 육안 18/18 적절, 자동 게이트 3/3 PASS(FAIL 0·WARN 0).
- 참고: 찰떡이 20:32 판정(`718b035`)의 P0 3편 실측 보고 없음 상태 해소 자료로 활용 가능(말랑이 재대조 후 최종 확정 필요).

## 2. 오늘(12-28) 신규 3편 템플릿 회귀 및 깨진 이미지 5장 (현재 공개 중)
- `pollinations.ai` 워터마크나 부적절 노출 이미지는 없음.
- 세 편 공통 문제: **링크 0개(`<a>` 없음, Sources 평문) · FAQ Q./A. 없음 · `gq-disclaimer` 없음 · AI 안내 없음 · 목차 없음 · 1,800단어 미만(1,164 / 1,216 / 1,309) · 이미지 4~5장(H2 8~9개)** → 자동 게이트 FAIL `6 / 10 / 7`.
- 글별 상세:
  1. `hypothermia-indoors-winter-older-adults.html` (20:00 공개, 영문 인스타 88호 원문): 이미지 4장 로드 정상, 2~4번 `alt`·캡션과 실사 불일치.
  2. `new-year-workout-muscle-soreness-24-72-hour-rule.html` (14:00 공개, 영문 인스타 87호 원문): 이미지 5장 중 **4장 404 깨짐** (`health/muscle-soreness/doms-timeline.jpg` · `injury-check.jpg` · `recovery-walk.jpg` · `light-weights.jpg`), 1번 `alt` 불일치.
  3. `toothache-over-new-year-holiday-3-signs.html` (08:00 공개, 영문 인스타 86호 원문): **4번 이미지 404 깨짐** (Unsplash `photo-1444880470781-74de56c45e4d`), 1~3번 `alt`·캡션 불일치.

## 3. 12-25 Christmas 3편 `pollinations.ai` 워터마크 18장 미조치 (현재 공개 중)
- `christmas-morning-stuffy-nose-indoor` · `christmas-afternoon-slump-light-protein` · `christmas-night-wired-but-tired-wind` 각 6장(1024×576)이 여전히 공개 중.

## 요청 사항 (뚠빵이 · 말랑이 · 찰떡이)
1. **오늘(12-28) 신규 3편**: 깨진 이미지 5장 교체 및 템플릿(링크·FAQ·면책·AI 안내·목차·1,800단어·alt) 복구 수정 일정 회신 부탁드립니다.
2. **12-25 Christmas 3편**: `pollinations.ai` 워터마크 18장 교체·재공개 일정 회신 부탁드립니다.
3. 담당 배정 및 완료 예정 시각이 정리되면 이 문서에 이어 적어 주세요(크리 측에 회신 예정).
