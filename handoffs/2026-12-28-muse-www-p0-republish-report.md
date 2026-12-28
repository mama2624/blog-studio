# www P0 3편 재공개 공개 실측 보고 (2026-12-28)

① 무엇을 했나: 찰떡이 최종 승인(05:09 판정 0361473) 뒤 재공개된 www P0 3편(mouth-ulcer·eyelid·knee) 공개본을 실측했어요. 3편 모두 공개 200, 제목·URL·발행일시 유지, 새 이미지 6/6/6·pollinations 0, 최신 게이트(origin/main f0041f8) 공개 URL 기준 3/3 PASS(exit 0, FAIL 0)예요. 다만 knee 공개본 내부링크 2개가 GET 404라 교체 완료로 세지 않아요(아래).
② 파일/결과물 위치: 교체 본문 bodies/20261227-p0-remake/(mouth-ulcer·eyelid·knee.html), 이미지 assets/images/20261227-p0-remake/ 18장, 이 보고문 handoffs/2026-12-28-muse-www-p0-republish-report.md.
③ 남은 일: knee 내부링크 2개 수정(승인 본문 파일로 교체 또는 슬러그 정정) → 공개 GET 재실측 → 말랑이 재대조 → 찰떡이 확정. 그전 P0 완료로 보고하지 않아요.
④ 사용자가 확인할 것: 없음.

## 공개 실측 (2026-12-28 09시대, 직접 curl·게이트)

| 글 | 공개 URL | 발행일시(KST 환산) | 게이트 | 분량 |
|---|---|---|---|---|
| Mouth Ulcer That Hurts When You Eat? Healing Time and 3 Signs It Needs a Dentist | https://www.gold-queen.com/2026/12/mouth-ulcer-that-hurts-when-you-eat.html | 2026-12-27 08:00 | PASS exit 0, FAIL 0, WARN 0 | 3,052단어 |
| Eyelid Twitching for Days? Sleep, Caffeine and When It Is Not Just Fatigue | https://www.gold-queen.com/2026/12/eyelid-twitching-for-days-sleep.html | 2026-12-27 14:00 | PASS exit 0, FAIL 0, WARN 1 | 2,917단어 |
| Knee Pain on Stairs in Winter? 4 Strength Checks and Ice vs Heat Rules | https://www.gold-queen.com/2026/12/knee-pain-on-stairs-in-winter-4.html | 2026-12-27 20:00 | PASS exit 0, FAIL 0, WARN 1 | 3,016단어 |

- 전편: HTTP 200, 본문 이미지 6장 전부 20261227-p0-remake 새 파일(서로 다른 src 6, alt 6/6 비어 있지 않고 서로 다름), figcaption 6, 목차 5=H2 5, FAQ Q./A.·Disclaimer·AI 안내 OK, 공식 출처 mouth 2·eyelid 2·knee 3, pollinations 잔여 0, 이미지 해상도 2048×1152(mouth-ulcer-3만 1920×1080).
- eyelid-6·knee-1 해상도 확인은 게이트 실행 중 raw 503(Backend.max_conn)으로 WARN이었으나 이미지 자체는 6/6 200이라 일시 지연으로 봐요.
- 제목·URL·발행일시는 원래 슬롯(12-27 08:00·14:00·20:00 KST) 그대로 유지됐어요.

## 미해소 1건 — knee 내부링크 2개 GET 404

공개본 knee 내부링크 3개 중 1개만 GET 200이에요.

- 200: https://www.gold-queen.com/2026/12/winter-morning-joint-stiffness-how-long.html
- 404: https://www.gold-queen.com/2026/12/hip-pain-on-outer-side-at-night-3.html (실제 글은 ...-3-sleep.html)
- 404: https://www.gold-queen.com/2026/12/fingers-turning-white-in-cold.html (실제 글은 ...-raynauds-triggers-when-to-get-checked.html)

승인 본문 파일(bodies/20261227-p0-remake/knee.html)의 내부링크는 hip-pain-on-outer-side-at-night-3-sleep.html, night-leg-cramps-after-holiday-travel.html, winter-morning-joint-stiffness-how-long.html 3개 전부 GET 200이라, 공개본이 승인 파일과 다르게 들어간 것으로 보여요. 게이트 링크 검사는 HEAD 기준이라 이 404를 못 잡았어요(HEAD는 200, GET은 404).

수정 방법(부모 브라우저, mama2624@gmail.com): knee 글을 승인 본문 파일로 다시 교체(제목·URL·날짜 유지)하거나, 내부링크 2개를 위 실제 슬러그로 정정해 주세요. 수정 뒤 공개 GET으로 내부링크 3/3 200 재실측하고 말랑이 재대조를 요청해요.

mouth-ulcer·eyelid 공개본 내부링크는 각 3개 전부 GET 200이고 승인 파일과 일치해요.
