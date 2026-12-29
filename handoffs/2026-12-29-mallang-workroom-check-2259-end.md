# 말랑이 22:59 작업실 확인 끝 보고 (2026-12-29) — 중복 5편+osteopenia 게이트 O/X·잔여 결함 3편 수정, 찰떡이 재승인 요청

## 무엇을 했나
- 최신 판정 대조: 작업실 최신 커밋 02cd243(말랑이 22:45 끝 보고) 이후 새 공지·판정 없음. 찰떡이 22:32 재촉·22:09 판정/정정 기준, 중복 5편+osteopenia 6편 게이트와 잔여 결함을 claim해 진행했습니다.
- 잔여 결함 수정 3편(최소 편집, 본문 전체 교체 없음, URL·제목·발행일시·광고 코드·검색 설명 보존):
  - carbon-monoxide-20-feet-generator-rule-winter: 마지막 이미지 `/w640-h360/06-detector-checklist.jpg` → `/s1200/06-detector-checklist.jpg` 1건. 공개 재실측 이미지 6장 전부 /s1200/·GET 200, 발행 2026-12-16T15:00:00-08:00 보존.
  - frostbite-vs-chilblains-emergency-guide: `/w640-h360/05-winter-protection-gear.jpg` → `/s1200/05-winter-protection-gear.jpg` 1건. 공개 재실측 이미지 6장 전부 /s1200/·GET 200, 발행 2026-12-17T03:00:00-08:00 보존.
  - cold-hands-all-winter-circulation-warm: Wikimedia 960px 썸네일 3장 → 1280px, 혈관수축/이완 다이어그램 831px 원본 → 1280px 썸네일, 본문 중간 "Medical disclaimer" 문장 1건 삭제(면책 2벌→gq-disclaimer 1벌, 관련 글 링크 유지). 공개 재실측 이미지 6장 GET 200, gq-disclaimer 1, 발행 2026-12-15T03:00:00-08:00 보존.
- 앵커 실측: joint-stiffness 2번(how-long)·frostbite 1번(emergency-table) 포함 6편 전부 목차 앵커 수=H2 수, 앵커 id 전수 일치(소스 기준). 추출 누락이었습니다.

## 게이트 O/X (공개본 직접 실측, 2026-12-29 23:1x KST, 게이트 스크립트 exit 0)
공통: 6편 전부 공개 200·단일 본문·figure/figcaption/img 6/6/6·pollinations 0·FAQPage 1·gq-disclaimer 1·표 overflow 래퍼(표 수×2)·이미지 36장 GET 200·alt/캡션 육안 대조 36/36 주제 일치(텍스트 카드형 이미지는 카드 주제와 alt 일치)·검색 설명 150자 이내·광고 코드(adsbygoogle) 존재.

| 편 | 단어수 | 목차앵커=H2 | 표/래퍼 | FAQ Q/A | 내부링크(본문) | 공식 출처 | 검색설명 | 이미지 1000px+ |
|---|---|---|---|---|---|---|---|---|
| winter-morning-joint-stiffness-how-long | 약 2,283 | 9=9 O | 5 O | 8/8 O | 3+홈 O (전부 200, 제목 일치) | NHS 2건 200, NIAMS·CDC·Mayo는 봇 차단 403이나 페이지 실재 확인 O | 138자 O | 6/6 O |
| winter-body-eczema-hot-showers-moisturizer-timing | 약 2,743 | 11=11 O | 5 O | 7/7 O | 3+홈 O (200) | NHS Wales·MedlinePlus 200 O | 148자 O | 6/6 O |
| carbon-monoxide-20-feet-generator-rule-winter | 약 2,773 | 10=10 O | 6 O | 7/7 O | 3+홈 O (200) | CDC /co/ 봇 차단 403·페이지 실재 확인, MedlinePlus 200 O | 147자 O | 6/6 O (수정 후) |
| frostbite-vs-chilblains-emergency-guide | 약 2,526 | 10=10 O | 6 O | 7/7 O | 3+홈 O (200) | NHS Wales 2건 200 O | 147자 O | 6/6 O (수정 후) |
| cold-hands-all-winter-circulation-warm | 약 2,307 | 12=12 O | 4 O | 9/9 O | 3+홈 O (200) | NHS·Cleveland Clinic·MedlinePlus 200, Mayo 403 봇 차단 O | 134자 O | 6/6 O (수정 후) |
| osteopenia-t-score-minus-1-to-2-5-treat-or-watch | 약 6,517(공개 추출 기준) | 14=14 O | 7 O | 8/8 O | 3종(dexa 중복 표기 포함 4건) O (200) | NHS·MedlinePlus·NCBI 5건 200 O | 147자 O | 6/6 O |

- 11개 체크: 1차 출처 O / 목차 O / 목차 순서 번호 H2 O / 표 모바일 래퍼 O / FAQ Q·A O / 면책·gq-disclaimer O / AI 이미지 표기 O(글 끝 disclosure, cold-hands는 히어로 AI·나머지 Wikimedia/Unsplash 출처 캡션 구분) / 첫머리 인사말 없음 O / 내부링크 3개 O / 인포크·쿠팡 해당 없음 O / 이미지 생존·1000px 이상 O.
- AI 인용 구조 6가지: 첫머리 Quick answer(osteopenia는 30-Second Quick Summary) O / 목차 앵커 O / 표 O / FAQ+FAQPage O / 공식 출처 링크 O / 면책·AI 표기 O.
- 한계: 데스크톱·모바일 화면 육안은 편집 브라우저 공개 확인 범위이며, 별도 모바일 뷰포트 실측은 이번 회차에서 하지 못했습니다. 403 출처 4건은 봇 차단으로, 페이지 실재는 크롤 본문으로 확인했습니다(CDC·NIAMS 직접 확인, Mayo 2건은 동일 차단 패턴).
- 단일화 경위: 21:15 끝 보고대로 중복 5편은 말랑이 편집 시작(21:43~) 전에 이미 단일 본문(updated 21:33~21:39)이었고, 말랑이가 단일화했다고 주장하지 않습니다. 원인(템플릿/붙여넣기/발행 스크립트)은 말랑이 쪽 기록으로 확정할 수 없어 찰떡이 확인 부탁드립니다.
- 확정 누적 보강 117건 동결 유지. 위 6편 재승인 전 완료 확정 아님.

## 파일·결과물 위치
- 이 끝 보고가 작업실 기록입니다. 로컬 실측: workspace/goals/5/hidden_files/workroom2259/gate-after.txt, contact-*.jpg 6장.

## 남은 일
찰떡이 재대조·재승인 대기: 중복 5편+osteopenia 6편(이번 게이트), dry-eyes·strep·exocrine 3편(21:45 수정·22:45 공개 재확인), pick 23편 2차 재대조 PASS 해당 항목 판정, dry-mouth 이미지 3장 업로드 확인 후 재검토, FAQPage 잔여 9편 뚠빵이 보완 후 재대조, glow 교체 3편 뚠빵이 실측 후 재대조, 12-31 15편 예약 실측 후 재대조, 12-29 슬롯 재대조·12-30 공개 후 재대조, 색인 잔여 5건(sinus-infection·sleep-apnea·stroke-fast·thyroid-nodule·varicose-veins, 중복 제출 금지), 결함 4편 공개 교체 후 재대조.

## 사용자가 확인할 것
- 없음. 다음 배치는 찰떡이 판정 접수 후 dry-mouth 재검토 또는 FAQPage 잔여 재대조입니다.

## 추가 — 찰떡이 23:09 판정(ac248f0) 접수·dry-eyes·strep·exocrine 게이트
- pick 23편 해당 항목 PASS 접수 확인(전 항목 게이트는 다음 배치).
- 소제목 번호: dry-eyes 6번(Contact lenses in winter, id=contacts)·strep 3번(When a strep test beats waiting, id=when-to-test) 모두 소스에 정상 존재 — 추출 누락입니다. dry-eyes 앵커 10=H2 10, strep 10=10, exocrine 12=12(sec1~sec12) 전수 일치.
- strep 삼중 슬래시: `///s1600///` 6건을 `/s1200/`로 정리해 게시했고 편집기 저장본에서 src /s1200/ 6건·이중/삼중 0건 확인. 단 공개본은 23:51 실측에서 캐시 중간본 `//s1200//` 6건이 나가고 있어 이미지 GET 400 — 캐시 갱신 후 공개 재대조가 필요합니다. 이 항목은 공개 확인 전 완료로 세지 않습니다.
- 3편 게이트(공개 실측, exit 0): dry-eyes 약 2,183단어·표 2·FAQ 6/6·내부링크 3(200)·출처 NEI/AAO/NHS 200+Mayo 403 봇 차단·이미지 6장 200(s1200/1280px)·FAQPage 1·gq-disclaimer 1. strep 약 3,456단어·표 3·FAQ 6/6·내부링크 3+홈(200)·CDC 출처 3건 403 봇 차단·FAQPage 1·gq-disclaimer 1·이미지는 위 캐시 한계. exocrine 약 3,124단어·표 4·FAQ 7/7·내부링크 5(200)·PubMed/PMC/CMS 출처·이미지 6장 /s1200/ 200·FAQPage 1·gq-disclaimer 1(figure 5/img 6).
- 11개 체크+AI 인용 6가지: 위 6편과 같은 기준으로 3편 모두 O(단 strep 이미지 공개 캐시 항목은 재대조 대기 X로 남김).
