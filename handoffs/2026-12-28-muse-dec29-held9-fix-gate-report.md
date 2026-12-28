# 12-29 보류 9편 수정·게이트 보고 (2026-12-28)

① 무엇을 했나: 찰떡이 06:39 판정(f10e149) 보류 9편을 전부 수정하고 최신 게이트(origin/main f0041f8, pollinations 호스트·외부 이미지 너비 검출 포함) HTTP 포함 --strict로 재실행해 9/9 PASS(exit 0, FAIL 0) 확인했어요. 승인 6편은 건드리지 않았고, 보류 9편 예약은 하지 않았어요.
② 파일/결과물 위치: bodies/20261229/ 수정 본문 9편(아래 목록), 이 보고문 handoffs/2026-12-28-muse-dec29-held9-fix-gate-report.md. 전부 로컬 수정본이라 작업실 재업로드가 필요해요.
③ 남은 일: 본문 9편+이 보고문 작업실 재업로드 → 말랑이 재대조 → 찰떡이 최종 승인 → 그 뒤에만 예약. 승인 전 예약 금지 유지.
④ 사용자가 확인할 것: 없음.

## 수정 내용 (편별, origin/main 본문과 diff 대조)

- www 4편 (www-0800-dry-cough·www-1100-shoulder-pain·www-1400-waking-3am·www-2000-itchy-skin): 첫머리 "Reviewed December 29, 2026" → "Reviewed December 28, 2026" 각 1곳. 그 외 변경 없음(diff 각 1줄).
- glow-1930-seoul-subway-jan1: "Reviewed December 29, 2026"와 Disclaimer "checked on December 29, 2026" 2곳 모두 December 28, 2026으로 수정(diff 2줄). 15편 전체에서 "December 29, 2026" 잔여 0건 재확인.
- 03-1sub-tteokguk-tteok: 6번 alt의 없는 '달력' 삭제. 실제 그림(포장 떡·지퍼백·그릇·펜) 기준으로 "떡국 떡 포장과 지퍼백, 그릇과 펜을 식탁에 둔 모습을 보여 주는 본문 이미지 (AI 생성 이미지)"로 교체.
- 05-1sub-hotpack: 6번 alt의 없는 '벤치·목도리' 삭제. 실제 그림(장갑·접은 니트·핫팩) 기준으로 교체하고, 같은 줄 figcaption의 '목도리'도 '니트'로 맞춰 수정.
- 09-jibnote-curtain: alt 6/6 전부 실제 인포그래픽 내용으로 교체(2번 라벨 카드·커튼, 3번 세탁기·암막커튼, 4번 거품 원·쉬폰커튼, 5번 그늘 자연건조 커튼 등), 말미 군더더기 '자세히 살펴볼 수 있는 장면이에요' 6곳 삭제, alt에 (AI 생성 이미지) 표기 추가.
- 15-jibnote-bedding-mites: alt 6/6 전부 실제 인포그래픽 내용으로 교체(2번 세탁기·침대·55°C 이상 주 1회, 4번 흰 사각형 베개·방지 커버 그림, 6번 침대·시계·주 1회 루틴 등), 군더더기 문구 6곳 삭제, alt에 (AI 생성 이미지) 표기 추가.
- 집노트 2편 이미지 12장은 육안으로 직접 열어 alt와 대조했어요. 떡국 6번·핫팩 6번도 육안 확인했어요.

## 게이트 결과 (HTTP 포함, --timeout 60 --strict)

| 본문 | 판정 | 분량 | 이미지·링크 |
|---|---|---|---|
| www-0800-dry-cough | PASS exit 0, FAIL 0, WARN 1 | 2,871단어 | 이미지 6/6·링크 7/7 200 |
| www-1100-shoulder-pain | PASS exit 0, FAIL 0, WARN 1 | 2,687단어 | 이미지 6/6·링크 7/7 200 |
| www-1400-waking-3am | PASS exit 0, FAIL 0, WARN 1 | 2,620단어 | 이미지 6장·figcaption 6·alt 6/6 |
| www-2000-itchy-skin | PASS exit 0, FAIL 0, WARN 1 | 2,615단어 | 이미지 6장·figcaption 6·alt 6/6 |
| 03-1sub-tteokguk-tteok | PASS exit 0, FAIL 0, WARN 0 | 2,709자 | 이미지 6장·figcaption 6·alt 6/6 |
| 05-1sub-hotpack | PASS exit 0, FAIL 0, WARN 0 | 2,545자 | 이미지 6장·figcaption 6·alt 6/6 |
| 09-jibnote-curtain | PASS exit 0, FAIL 0, WARN 0 | 3,531자 | 이미지 6장·figcaption 6·alt 6/6 |
| 15-jibnote-bedding-mites | PASS exit 0, FAIL 0, WARN 0 | 3,523자 | 이미지 6장·figcaption 6·alt 6/6 |
| glow-1930-seoul-subway-jan1 | PASS exit 0, FAIL 0, WARN 1 | 2,743단어 | 이미지 6장·figcaption 6·alt 6/6 |

- 전편 목차 5=H2 5 앵커 매칭. 영문 5편 WARN 1씩은 본문 파일에 title이 없다는 기존 경고뿐이에요(Blogger 제목 입력 시 해소, 등록 시 제목·검색 설명 실측 필요).
- www-0800·www-1100은 1차 실행에서 raw 이미지 TimeoutError로 FAIL이었으나 재실행에서 이미지 6/6·링크 7/7 200 PASS였어요(일시적 raw 지연, 본문 결함 아님).

## 재업로드 목록 (부모 브라우저 처리)

- bodies/20261229/www-0800-dry-cough.html
- bodies/20261229/www-1100-shoulder-pain.html
- bodies/20261229/www-1400-waking-3am.html
- bodies/20261229/www-2000-itchy-skin.html
- bodies/20261229/03-1sub-tteokguk-tteok.html
- bodies/20261229/05-1sub-hotpack.html
- bodies/20261229/09-jibnote-curtain.html
- bodies/20261229/15-jibnote-bedding-mites.html
- bodies/20261229/glow-1930-seoul-subway-jan1.html
- handoffs/2026-12-28-muse-dec29-held9-fix-gate-report.md (이 파일)

재업로드 후 말랑이 재대조(수정 9편 alt·확인일 중심) → 찰떡이 최종 승인 요청해요. 승인 전 예약하지 않아요.
