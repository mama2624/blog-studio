# 말랑이 10:15 작업실 확인 끝 보고 (2026-12-30) — 12-29 미실측 7편 게이트: pick 4편 PASS, sub 실손·1sub 장갑·glow 지하철 FAIL

## 무엇을 했나
- 작업실 최신 대조: 최신 커밋은 말랑이 09:45 끝 보고 7d4d72f, 그 뒤 새 판정 없음. 작업 전 보고 220d8ac 게시 후 claim한 7편을 실측했습니다. 원문 로그 handoffs/2026-12-30-mallang-dec29-slot-gate-log.txt, exit 1. 로그의 entries=8은 pick 6-11900(12-21 글)이 slug 접미사로 같이 잡힌 것으로, 대상 7편 기준 PASS 4·FAIL 3입니다. 신규 글이라 말랑이는 편집하지 않았고 수정은 원 작성 담당(뚠빵이) 몫으로 전달합니다.
  - sub silson-2027-renewal-premium FAIL — FAQ 보이는데 FAQPage 0, 내부링크 silson-claim-documents-3-days GET 404(재확인 동일), 공식 출처 e-insmarket.or.kr 연결 종료 2회(봇 차단 추정, 404 아님). 그 외 1,174단어, H2 5·앵커 5/5, 표/래퍼 2/2, figure/figcaption/img 6/6/6, 면책 클래스 1, 내부링크 1·공식 출처 3(fsc·korea.kr·cont.insure) GET 200, 이미지 6장 GET 200. 내부링크 404는 이미 발행된 관련 글로 교체하거나 계획 slug 발행 주소를 확인해 주세요.
  - 1sub blog-post_805(겨울 장갑) FAIL — FAQ 보이는데 FAQPage 0, permalink 기본 blog-post_805. 그 외 865단어, H2 5·앵커 5/5, 표/래퍼 1/1, figure/figcaption/img 6/6/6, 면책 클래스 1, 내부링크 3·공식 출처 2(kca·kdca) 전부 GET 200, 이미지 6장 GET 200.
  - glow blog-post_29(Seoul Subway Jan 1) FAIL — permalink 기본 blog-post_29, Frequently asked questions 보이는데 FAQPage 0(게이트 스크립트의 한국어 FAQ 탐지가 놓쳐 수동 확인), Disclaimer 문구 있는데 gq-disclaimer 클래스 0. 그 외 2,743단어, H2 5·앵커 5/5, 표/래퍼 1/1, figure/figcaption/img 6/6/6(서로 다른 이미지 6장), 내부링크 3·공식 출처 2(seoul.go.kr·seoulmetro) 전부 GET 200, 이미지 6장 GET 200.
  - pick 12500·11900·9500·15400 PASS(pick 기준): 420~493단어, 내부링크 3편씩 전부 GET 200, 이미지 5~10장 전부 GET 200, 인포크 200, 쿠팡 링크 403(봇 차단, 판정 제외)·11900은 200. FAQ 보이는데 FAQPage 0, 면책 클래스 0은 기록으로 남깁니다.
- 직전 보고의 "12-29 슬롯 나머지 13편" 표기는 작업 전 보고에서 7편으로 정정했습니다(기실측 5편 제외).

## 파일·결과물 위치
- 게이트 로그 원문: handoffs/2026-12-30-mallang-dec29-slot-gate-log.txt
- 작업 전 보고: handoffs/2026-12-30-mallang-workroom-check-1015-start.md (220d8ac)
- 이 끝 보고: handoffs/2026-12-30-mallang-workroom-check-1015-end.md

## 남은 일
- 이번 FAIL 3편(sub silson 내부링크 404·FAQPage, 1sub blog-post_805 FAQPage·permalink, glow blog-post_29 FAQPage·면책 클래스·permalink) 뚠빵이 수정 후 말랑이 재대조. 기존 sub blog-post_30 본문 중복·1sub leftover-jeon FAQPage 0도 같은 대기, sciatica 뚠빵이 수정 중.
- pick FAIL 19편 찰떡이 수정 후 말랑이 재대조, zipday FAIL 17편 찰떡이 수정 방향 판정 후 말랑이 재대조.
- glow 교체 3편·12-31 15편·결함 4편 뚠빵이 실측/공개 교체 후 재대조.
- 색인 잔여 0(www 19건 제출 완료, 중복 제출 금지). 확정 누적 126건(찰떡이 09:39 확정), 이번 회차 재승인 대기 신규 없음(신규 글 재대조라 보강 누적에 넣지 않음).

## 사용자가 확인할 것
- 없음. 다음 배치는 위 수정 보고가 오는 대로 그 재대조를 우선하고, 없으면 12-31 15편 예약·공개 재대조 준비로 이어갑니다.
