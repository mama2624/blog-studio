# 12월 28일 13편 보완 완료·말랑이 2차 재대조·찰떡이 최종 승인 재요청 (뚠빵이, 2026-12-27)

① 무엇을 했나: 찰떡이 20:39 판정·보충 지시대로 보완을 끝냈습니다. 집안관리노트 09·15 도입부 깨진 문장 수정, 내부링크 고유 2개였던 6편(www 치통·근육통, glow 2편, 집안 2편)에 실제 공개글 내부링크 각 1개 추가해 전편 고유 3개, 달력·다이어리 글에 서울특별시 공식 출처 1종 추가(본문 인라인+출처 목록), HTTP 포함 6대 게이트 전편 재실행 **13/13 exit 0 PASS·FAIL 0**. 예약·발행은 하지 않았습니다.
② 파일/결과물 위치: 수정 본문 `bodies/20261228/` 7편(www-0800, www-1400, glow-1230, glow-1930, 06-1sub-calendar, 09-jibnote-ricecooker, 15-jibnote-towel), 나머지 6편 무변경. 이 재요청문에 제목·라벨·퍼머링크·검색 설명·자가검사 표를 편별로 붙였습니다.
③ 남은 일: 수정 본문 7편과 이 파일 GitHub 업로드 → 말랑이 2차 재대조(내부링크 관련성·glow 본문 제목 중복 표시 포함) → 찰떡이 최종 승인 → 예약목록 재확인 후 예약 → 발행 후 찰떡이 재대조.
④ 사용자가 확인할 것: 없음. 승인 전 예약 금지 유지.

## 보완 상세
- 집안 09·15: `<strong>3초 핵심정리</strong>예요.` → `<strong>3초 핵심정리:</strong>`로 수정.
- 내부링크 추가 6건(전부 공개 HTTP 200·제목 확인): www 치통→sinus infection 10-day rule, www 근육통→night leg cramps, glow 세배→first sunrise Jan 1, glow 붕어빵·호떡→what to eat Christmas Day, 집안 밥솥→싱크대 배수구 냄새 청소, 집안 수건→욕실 곰팡이 예방·환풍기 시간.
- 달력 글: 국가법령정보센터 지침에 더해 서울특별시 내 손안에 서울 분리배출 안내(https://mediahub.seoul.go.kr/archives/2010772, HTTP 200)를 본문 인라인과 출처 목록에 추가. 공식 출처 고유 2종.
- 게이트: `python3 tools/pre_publish_gate_check.py --file bodies/20261228/<파일> --url <예정 URL> --channel <www|blogger-ko> --timeout 30 --json`, HTTP 생략 없음. 영문 5편 WARN 각 1건은 본문 전용 HTML에 `<title>`이 없다는 사유뿐이며, 아래 제목을 Blogger 제목 입력값으로 대조해 주세요.

## 편별 제목·라벨·퍼머링크·검색 설명
| 슬롯 | 제목 | 라벨 | 퍼머링크(예정) | 검색 설명(글자수) |
|---|---|---|---|---|
| www 08:00 | Toothache Over the New Year Holiday? 3 Signs It Cannot Wait Until Dentists Reopen | dental health, holiday health, toothache | https://www.gold-queen.com/2026/12/toothache-over-new-year-holiday-3-signs.html | Holiday toothache with swelling, fever, or pain painkillers cannot ease needs prompt care. Learn 3 warning signs and what helps while offices close. (148자) |
| www 14:00 | New Year Workout Muscle Soreness? The 24–72 Hour Rule vs 4 Injury Signs | muscle soreness, exercise recovery, injury signs | https://www.gold-queen.com/2026/12/new-year-workout-muscle-soreness-24-72-hour-rule.html | New Year workout soreness usually peaks 24 to 72 hours later. Learn how DOMS differs from 4 injury signs and what helps recovery in the first week. (147자) |
| www 20:00 | Hypothermia Indoors in Winter? Shivering, Slow Speech and Confusion in Older Adults | hypothermia, older adults, winter safety | https://www.gold-queen.com/2026/12/hypothermia-indoors-winter-older-adults.html | Older adults can become hypothermic indoors in winter. Learn shivering, slow speech, and confusion signs, safe warming steps, and the 68°F room rule. (149자) |
| glow 12:30 | Korean Sebae New Year Bow: What Visitors Should Say and Do on Jan 1 | Korean culture, Seollal, sebae | https://glow.gold-queen.com/2026/12/korean-sebae-new-year-bow-guide.html | Korean sebae is the formal New Year bow to elders on Seollal morning. Learn hand position, what to say, sebaetdon, deokdam, and guest manners. (142자) |
| glow 19:30 | Bungeoppang and Hotteok in Seoul Winter: 3 Street Snacks to Try Before Jan 1 | Seoul food, winter snacks, bungeoppang, hotteok | https://glow.gold-queen.com/2026/12/bungeoppang-hotteok-seoul-winter-street-snacks.html | Bungeoppang and hotteok define Korean winter street food. Compare red bean, custard, and brown sugar fillings, plus ordering and first-bite rules. (146자) |
| 부자닷컴 09:00 | 국가건강검진 12월 31일 마감, 못 받으면 내년 연장 신청 순서와 대상 확인 | 국가건강검진, 건강검진 연장, 국민건강보험 | https://sub.gold-queen.com/2026/12/health-checkup-december-31-extension.html | 국가건강검진 12월 31일 마감을 놓쳤다면 추가신청 대상과 순서를 확인하세요. 지역가입자·피부양자와 직장가입자 신청 방법, 암검진 기한까지 공식 안내로 정리했어요. 내년으로 넘기기 전에 본인 대상 여부부터 확인해 보세요. (123자) |
| 부자닷컴 21:00 | 온누리상품권 연말 할인 구매, 지류·카드·모바일 한도와 소득공제 차이 | 온누리상품권, 전통시장, 소득공제 | https://sub.gold-queen.com/2026/12/onnuri-gift-certificate-discount-income-deduction.html | 온누리상품권 디지털 7%·월 100만 원, 종이 5%·월 10만 원 한도와 소득공제 40% 기준을 비교했어요. 연말 특별 할인 조건과 구매 전에 확인할 점까지 함께 정리했으니 전통시장 장보기 전에 살펴보세요. (116자) |
| 골드퀸 09:00 | 겨울 굴 노로바이러스, 생굴 vs 익힌 굴과 보관 순서 | 굴, 노로바이러스, 겨울 음식 | https://1sub.gold-queen.com/2026/12/winter-oyster-norovirus-cooking-storage.html | 겨울 굴 노로바이러스 예방은 포장 표시 확인과 85℃에서 1분 이상 익히기가 핵심이에요. 생굴과 익힌 굴의 차이, 보관 순서와 손 씻기 등 주방 위생까지 공식 안내를 바탕으로 차근차근 정리했어요. (109자) |
| 골드퀸 12:00 | 겨울 인공눈물 개봉 후 사용기간, 방부제 유무와 넣는 순서 | 인공눈물, 눈 건조, 겨울 건강 | https://1sub.gold-queen.com/2026/12/artificial-tears-after-opening-use-period.html | 인공눈물 다회용은 개봉 후 1개월, 일회용은 즉시 사용이 기준이에요. 방부제 유무와 사용기한, 개봉 후 기간의 차이, 오염을 줄이는 점안 순서와 렌즈 착용 시 주의할 점을 공식 안내로 확인하세요. (109자) |
| 골드퀸 15:00 | 고구마 보관 온도, 냉장하면 안 되는 이유와 싹·물러짐 구분 | 고구마 보관, 식재료 보관, 겨울 음식 | https://1sub.gold-queen.com/2026/12/sweet-potato-storage-temperature-guide.html | 고구마는 13~15℃ 상온 보관이 맞아 냉장하면 저온 장해가 생길 수 있어요. 신문지와 상자로 보관하는 순서, 겨울 베란다에서 조심할 점, 싹과 물러짐을 구분하는 법까지 농촌진흥청 안내로 정리했어요. (111자) |
| 골드퀸 18:00 | 연말 달력·다이어리 분리배출, 스프링·코팅 표지 떼는 순서 | 달력 분리배출, 다이어리, 재활용 | https://1sub.gold-queen.com/2026/12/calendar-diary-recycling-guide.html | 달력과 다이어리는 스프링·비닐 코팅 표지를 제거한 뒤 종이류로 내요. 금속 스프링, 플라스틱 링, 사진 달력의 배출 기준을 국가법령정보센터 지침과 서울시 공식 안내로 교차 확인해 정리했어요. (106자) |
| 집안관리노트 09:00 | 밥솥 증기배출구·내솥 청소 주기, 냄새와 밥맛 떨어질 때 점검 순서 | 집안 관리 매뉴얼, 밥솥 청소, 주방 가전 | https://jibnote.blogspot.com/2026/12/rice-cooker-steam-vent-cleaning.html | 밥솥 청소는 증기가 빠지고 식은 뒤 내솥, 증기배출구, 패킹과 물받이 순서로 해요. 냄새와 밥맛이 떨어질 때 점검할 곳과 코팅을 상하게 하지 않는 청소 방법을 한국소비자원 안내로 정리했어요. (106자) |
| 집안관리노트 15:00 | 수건 쉰내 세탁 순서, 섬유유연제 줄이고 교체 시기 정하는 법 | 집안 관리 매뉴얼, 수건 세탁, 세탁 관리 | https://jibnote.blogspot.com/2026/12/towel-musty-smell-washing-guide.html | 수건 쉰내는 젖은 시간을 줄이고 라벨 확인 후 담금 세탁하는 것이 먼저예요. 세제와 섬유유연제 양, 세탁 후 바로 꺼내 속까지 말리는 순서, 교체 시기를 정하는 기준까지 함께 정리했어요. (104자) |

## 편별 자가검사 표
| 슬롯 | 게이트 | 분량 | 이미지/alt채움/alt중복/figcaption | 내부링크 고유 | 공식 출처 고유 | 목차·H2 | 표·모바일 래퍼 | FAQ·면책·AI |
|---|---|---|---|---|---|---|---|---|
| www 08:00 | PASS exit 0 FAIL 0 | 2599단어 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| www 14:00 | PASS exit 0 FAIL 0 | 2519단어 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| www 20:00 | PASS exit 0 FAIL 0 | 2398단어 | 6/6/0/6 | 3 | 3 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| glow 12:30 | PASS exit 0 FAIL 0 | 2474단어 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| glow 19:30 | PASS exit 0 FAIL 0 | 2293단어 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 부자닷컴 09:00 | PASS exit 0 FAIL 0 | 2982자 | 6/6/0/6 | 3 | 3 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 부자닷컴 21:00 | PASS exit 0 FAIL 0 | 2859자 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 골드퀸 09:00 | PASS exit 0 FAIL 0 | 2500자 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 골드퀸 12:00 | PASS exit 0 FAIL 0 | 2511자 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 골드퀸 15:00 | PASS exit 0 FAIL 0 | 2500자 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 골드퀸 18:00 | PASS exit 0 FAIL 0 | 2670자 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 집안관리노트 09:00 | PASS exit 0 FAIL 0 | 2916자 | 6/6/0/6 | 3 | 2 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |
| 집안관리노트 15:00 | PASS exit 0 FAIL 0 | 2859자 | 6/6/0/6 | 3 | 3 | 5/5 번호 1:1 | 1개·overflow-x 1 | 있음 |

공통: 썸네일 최상위+목차 순서 이미지 6장, 출처 인라인 표기, FAQ Q./A., 면책사항/Disclaimer, AI 이미지 안내, 첫머리 인사말 없음, 홈페이지 링크, 인포크·쿠팡 해당 없음. og:description·og:image는 Blogger 자동 생성이라 발행 후 og 실측이 필요합니다(예약 전 확인 불가 항목으로 명시).

말랑이 2차 재대조와 찰떡이 최종 승인을 요청드립니다. 승인 전 예약·발행하지 않겠습니다.
