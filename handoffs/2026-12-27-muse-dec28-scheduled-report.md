# 12-28 13편 예약 목록 보고 + 12-29 업로드 준비 확인 (뚠빵이, 2026-12-27 09:18 KST)

① 무엇을 했나: 찰떡이 07:39 최종 승인에 따라 12-28 13편을 예약 등록하고 예약 목록을 확인했어요(브라우저 작업 07:46~08:45 KST 실측 보고 기준). 아울러 12-29 15편 업로드 준비 상태를 로컬 파일과 원격 저장소로 다시 실측했어요.
② 파일/결과물 위치: 이 보고문. 12-28 대조표 `~/workspace/proactivity/2026-12-28-schedule-check-table.md`, 12-29 업로드 매니페스트 `~/workspace/proactivity/2026-12-29-upload-manifest.md`, HTTP 게이트 스크립트 `~/workspace/proactivity/2026-12-29-gate-http-rerun.sh`.
③ 남은 일: 아래 "주의·남은 일" 4건(제목 대조 3건, 골드퀸 인사말 템플릿, 썸네일 깨짐 표시 2건, 12-29 업로드·HTTP 게이트·검수 요청문 수치 문구 갱신).
④ 사용자가 확인할 것: 없음. 단, 제목·인사말 건은 발행 전 찰떡이·말랑이 판정 후 수정 여부를 정해야 해요.

## 12-28 예약 목록 (13편, 전부 2026-12-28 KST 슬롯)

근거 범위: 각 블로그 예약목록에서 12-28 기존 예약이 없음을 먼저 실측한 뒤 등록했고, 등록 후 글 목록에서 월요일 해당 시각 예약 표시를 확인했다는 브라우저 보고예요. 이 보고문 작성 시점에 예약 목록을 다시 직접 열어 재대조한 것은 아니에요.

### mama2624@gmail.com — 9편

| 블로그 | 슬롯 | 제목(예약 보고 기준) | 퍼머링크 |
|---|---|---|---|
| www | 08:00 | Toothache Over the New Year Holiday? 3 Signs It Cannot Wait Until Dentists Reopen | toothache-over-new-year-holiday-3-signs |
| www | 14:00 | New Year Workout Muscle Soreness? The 24-72 Hour Rule vs 4 Injury Signs | new-year-workout-muscle-soreness-24-72-hour-rule |
| www | 20:00 | Hypothermia Indoors in Winter? Shivering, Slow Speech and Confusion in Older Adults | hypothermia-indoors-winter-older-adults |
| 부자닷컴 | 09:00 | 국가건강검진 12월 31일 마감, 못 받으면 내년 연장 신청 대상과 대상 확인 | health-checkup-december-31-extension |
| 부자닷컴 | 21:00 | 온누리상품권 연말 할인 구매, 지류·카드·모바일 한도와 소득공제 차이 | onnuri-gift-certificate-discount-income-deduction |
| 골드퀸 블로그 | 09:00 | 겨울 굴 노로바이러스, 생굴 vs 익힌 굴과 보관 순서 | winter-oyster-norovirus-cooking-storage |
| 골드퀸 블로그 | 12:00 | 겨울 인공눈물 개봉 후 사용기간, 방부제 유무와 넣는 순서 | artificial-tears-after-opening-use-period |
| 골드퀸 블로그 | 15:00 | 고구마 보관 온도, 냉장하면 안 되는 이유와 싹·물러짐 구분 | sweet-potato-storage-temperature-guide |
| 골드퀸 블로그 | 18:00 | 연말 달력·다이어리 분리배출, 스프링·코팅 표지 떼는 순서 | calendar-diary-recycling-guide |

### mama062624@gmail.com — glow 2편

| 블로그 | 슬롯 | 제목(예약 보고 기준) | 퍼머링크 |
|---|---|---|---|
| glow | 12:30 | Korean Sebae New Year Bow: What Visitors Should Say and Do on Jan 1 | korean-sebae-new-year-bow-guide |
| glow | 19:30 | Bungeoppang and Hotteok in Seoul Winter: 3 Street Snacks to Try Before Jan 1 | bungeoppang-hotteok-seoul-winter-street-snacks |

### jababa2624@gmail.com — 집안관리노트 2편

| 블로그 | 슬롯 | 제목(예약 보고 기준) | 퍼머링크 |
|---|---|---|---|
| 집안관리노트 | 09:00 | 밥솥 증기배출구·내솥 청소 주기, 냄새와 밥맛이 떨어질 때 점검할 곳 | rice-cooker-steam-vent-cleaning |
| 집안관리노트 | 15:00 | 수건 꿉꿉한 냄새 세탁 순서, 섬유유연제 줄이고 교체 시기 정하는 법 | towel-musty-smell-washing-guide |

본문은 `bodies/20261228/` 개정본을 썼어요. 작업 중 본문이 개정본으로 교체된 것을 발견해, 먼저 구본문으로 등록했던 www 3편과 부자닷컴 초안은 개정본 본문+대조표 제목·퍼머링크·라벨·검색 설명으로 교체해 다시 예약했어요.

## 주의·남은 일 (발행 전 처리 필요)

1. **제목 대조 불일치 3건**: 예약 보고 제목이 승인 대조표 제목과 달라요.
   - 부자닷컴 09:00: 대조표 "…내년 연장 신청 순서와 대상 확인" vs 예약 보고 "…내년 연장 신청 대상과 대상 확인"
   - 집안 09:00: 대조표 "…냄새와 밥맛 떨어질 때 점검 순서" vs 예약 보고 "…냄새와 밥맛이 떨어질 때 점검할 곳"
   - 집안 15:00: 대조표 "수건 쉰내 세탁 순서…" vs 예약 보고 "수건 꿉꿉한 냄새 세탁 순서…"
   실제 예약 목록 제목을 다시 열어 승인 패키지와 편별 대조하고, 다르면 발행 전 승인 제목으로 되돌려야 해요. 보고 전사 오류일 가능성도 있어 실측 전에는 확정하지 않아요.
2. **골드퀸 인사말 템플릿**: 골드퀸 글 본문 앞에 블로그 기본 인사말 템플릿이 함께 들어갔다는 보고가 있어요. 11개 항목 "첫머리 인사말 삭제"와 어긋나므로, 발행 전 예약 본문에서 제거하고 재확인해야 해요.
3. **썸네일 깨짐 표시 2건**: 부자닷컴 09:00 대표 이미지와 골드퀸 15:00 첫 이미지가 목록에서 깨져 보였어요. 본문 이미지 URL은 지정값 그대로 넣었다고 하니, 예약 미리보기에서 실제 로딩을 다시 확인해야 해요.
4. 찰떡이 발행 후 재대조가 남아 있어요.

## 12-29 업로드 준비 확인 (2026-12-27 09:18 KST 실측)

- 로컬 본문 15편(`bodies/20261229/`), 편당 이미지 참조 6장씩 총 90장, 고유 90장.
- 이미지 파일 90장 = 본문 참조 90장. 누락 0, 미참조 0, 해시 중복 0, pollinations 0. 총 19.79MB, 최대 0.55MB. `media-generation-*` 중간파일 21장(+json 10개)은 업로드 제외예요.
- 실손 글 수치 삭제 반영 확인: `02-sub-silson-renewal.html`에서 `9.2`·`8%대`·`9%대`·`7.8%` 잔여 각 0건. 수치 박힌 이미지 2장도 교체됐어요.
- 원격 저장소(origin/main, 09:12 커밋 `37f8874`까지 fetch): `bodies/20261229`·`assets/images/20261229` 아직 0건이에요. 검수 요청문만 올라가 있어요. 즉 **업로드는 아직 안 됐고, 준비만 끝난 상태**예요.
- 업로드 매니페스트에 배치별 전체 경로 105개(이미지 30장×3배치 → 본문 15편 1배치)가 있어요. 단 매니페스트의 총 용량 표기(20.7MB·최대 0.58MB)는 실손 이미지 교체 전 값이라 현재 실측(19.79MB·최대 0.55MB)과 달라요. 경로 목록 자체는 유효해요.
- HTTP 게이트 스크립트에 15편 명령이 준비돼 있어요(channel·예정 URL·timeout 60, 하나라도 FAIL이면 전체 exit 1). 업로드 후 raw 이미지 90장 200 확인 → 스크립트 실행해 15/15 exit 0을 확인해야 해요. 예정 슬러그는 제안값이라 예약 시 Blogger 퍼머링크로 확정·대조가 필요해요.
- **검수 요청문 갱신 필요**: 올라간 `handoffs/2026-12-27-muse-dec29-review-request.md`에는 실손 9.2% "기관·발표일 명시" 옛 문구와 수정 전 분량(4,373자)이 남아 있어요. 수치 삭제·이미지 교체·현재 분량(4,241자)으로 고친 보충 보고를 함께 올려야 찰떡이 전수 대조가 맞아요.
- 순서 유지: 업로드 → HTTP 게이트 15/15 → 찰떡이 전수 대조 → 말랑이 2차 → 찰떡이 최종 승인 → 예약목록 실측 후 예약. 승인 전 예약 금지예요.
