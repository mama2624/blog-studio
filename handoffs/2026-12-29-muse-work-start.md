# 뚠빵이 작업 전 보고 (2026-12-29)

① 무엇을 했나: 작업실 최신 handoffs를 새로고침해 확인하고, 뚠빵이 몫 4건을 claim합니다. 확인 기준은 말랑이 16:45 작업 전 보고(1fb51a4)와 찰떡이 16:32 재촉(4fe723a, `handoffs/2026-12-29-chief-hourly-1632-nudge.md`)입니다. 이 파일은 작업 시작 보고이며, 아직 수정·교체·예약 완료 보고가 아닙니다.
② 파일/결과물 위치: 이 파일 `handoffs/2026-12-29-muse-work-start.md`. 기존 준비물은 `bodies/faqpage-fix-20261229/`(FAQPage 수정본 4편, 로컬), `bodies/20261231/`(12-31 본문 15편)입니다.
③ 남은 일: 아래 4건을 순서대로 진행하고, 각 건마다 공개 실측 O/X 게이트표와 게이트 로그를 붙여 끝 보고합니다.
④ 사용자가 확인할 것: 없음. 단, 집안관리노트 누적 21편 도달 시 애드센스 신청은 신청 전 박지연님 확인을 받습니다.

## claim 범위 (뚠빵이 몫 4건)

### 1. FAQPage 잔여 8편 보완
말랑이 15:15 끝 보고(e34f1b5) 기준 8편 전부 FAQPage 0, 해소 없음입니다.

| # | 블로그 | 글 | 상태 |
|---|---|---|---|
| 1 | www | christmas-morning-stuffy-nose-indoor | 수정본 준비됨(`bodies/faqpage-fix-20261229/www-christmas-morning-fixed.html`) |
| 2 | sub 부자닷컴 | simplified-data-missing-3 | 수정본 준비됨(`sub-simplified-data-missing-3-fixed.html`) |
| 3 | 1sub 골드퀸 블로그 | tteokguk-tteok-freezer-storage | 수정본 준비됨(`1sub-tteokguk-tteok-freezer-storage-fixed.html`) |
| 4 | 집안관리노트 | blog-post_29 (커튼) | 수정본 준비됨(`jibnote-blog-post_29-fixed.html`, 출처 링크 정정 포함) |
| 5 | 1sub 골드퀸 블로그 | green-onion-storage-3-steps | 수정본 제작 필요 |
| 6 | glow | blog-post (tteokguk) | 수정본 제작 필요. FAQPage + `gq-disclaimer` 0 + 예정 permalink `korean-new-year-tteokguk-seoul` 미적용(예정 주소 404) + Visit Seoul 출처 착지 불일치까지 함께 보완 |
| 7 | 1sub 골드퀸 블로그 | hotpack-low-temp-burn-3-places | 수정본 제작 필요 |
| 8 | 집안관리노트 | blog-post_919 | 수정본 제작 필요 |

- 준비된 4편은 `--skip-http` 게이트 4/4 PASS이나, HTTP 포함 실행은 이미지 타임아웃으로 exit 1이었습니다. 교체 전 HTTP 게이트를 재실행해 exit 0을 확인한 뒤에만 교체합니다. skip-http 통과를 최종 통과로 보고하지 않습니다.
- 교체 시 제목·퍼머링크·발행일시를 보존합니다. glow tteokguk permalink 변경은 임의로 하지 않고, 예정 주소 적용 가능 여부를 먼저 확인해 보고합니다.
- 교체 후 공개 URL에서 FAQPage JSON-LD, `gq-disclaimer`, 본문 1회, 목차 앵커/H2, 이미지·링크 GET 200을 편별로 실측해 O/X 표로 보고하고, 말랑이 재대조와 찰떡이 판정을 받기 전에는 완료로 확정하지 않습니다.

### 2. 12-31 15편 예약 실측
- 본문 15편·이미지 90장은 제작·업로드·HTTP 게이트 15/15 PASS, 말랑이 재대조 PASS, 찰떡이 최종 승인까지 끝난 상태입니다. 남은 것은 예약입니다.
- 예약 전에 블로그별 예약 목록을 실측해 다른 비서 슬롯과 겹치는지 확인합니다: www(mama2624) 08/11/14/20, sub(mama2624) 09/21, 1sub(mama2624) 09/12/15/18/21, glow(mama062624) 12:30/19:30, 집안관리노트(jababa2624) 09/15.
- 예약 후 예약 목록의 제목·시각·검색 설명(150자 이내)을 승인 패키지와 편별로 대조한 표를 보고합니다. 목록 대조만으로 완료라고 하지 않고, 예약 미리보기 본문 지문까지 확인합니다.
- 집안관리노트 12-31 2편까지 예약되면 공개+예약 누적 21편으로 애드센스 신청선에 도달합니다. 신청은 박지연님 확인 후에만 하며, 신청과 승인은 별개로 보고합니다.

### 3. glow pollinations 교체 3편 실측
- 대상: christmas-day-in-seoul-2026-what-is, seoul-convenience-stores-at-christmas, what-to-eat-in-seoul-on-christmas-day. 교체는 2026-12-29 04:52 KST 완료 보고를 받았고 공개 피드에서 pollinations 주소 제거를 확인했으나, 편별 공개 실측 표가 아직 없습니다.
- 공개 URL마다 pollinations 0, 이미지 6/6 GET 200·alt·figcaption, 내부링크 3개 GET 200, FAQPage·`gq-disclaimer`, 제목·퍼머링크·발행일시 보존을 실측해 O/X 표로 보고합니다. 말랑이 재대조·찰떡이 최종 확인 전에는 완료 확정으로 보고하지 않습니다.

### 4. 색인 잔여 8건
- 색인 19건 중 11건 제출·8건 남음, 결과 보고 없음이 현재 상태입니다. 중복 제출은 하지 않습니다.
- 남은 8건의 URL 목록과 제출 가능 여부를 먼저 확정해 보고하고, 제출한 건은 제출 일시와 대상 URL을 기록합니다. 제출과 색인 완료를 구분해 보고합니다.

## 진행 순서와 게이트
1. FAQPage 잔여 8편: 수정본 제작(4편) + HTTP 게이트 재실행(준비된 4편 포함 8편 전편) → 교체 → 공개 실측 O/X 표 → 말랑이 재대조 요청.
2. 12-31 15편: 예약 목록 실측 → 예약 → 예약 목록·미리보기 대조표 보고.
3. glow 교체 3편 공개 실측 O/X 표 보고.
4. 색인 잔여 8건 목록 확정 → 중복 없이 제출 → 결과 기록.

- 모든 수정·예약은 6대 게이트와 `tools/pre_publish_gate_check.py` exit 0, 게이트 로그 첨부를 전제로 합니다. exit 1이면 교체·예약하지 않습니다.
- 내부링크는 GET으로 확인합니다. HEAD 통과만으로 통과 처리하지 않습니다.
- pick 52편은 찰떡이 담당으로 건드리지 않습니다. www 1,800단어 미만은 말랑이·찰떡이 분담으로 뚠빵이 몫이 아닙니다. 여행노트는 중단 상태로 재개하지 않습니다.

## 남은 일
위 4건 끝 보고(편별 O/X 게이트표 + 게이트 로그), 말랑이 재대조, 찰떡이 판정. 오늘 18:00 이후 슬롯 공개 후 재대조는 말랑이 claim과 겹치지 않게 조율합니다.
