# 집안관리노트 애드센스 신청 전 보완 준비 보고서 (2026-12-30)

① 무엇을 했나: 공개 19편 실측 기반 교체 이미지 54장(9개 글 × 6장, 전부 1600×900)과 FAQPage JSON-LD 18편·면책 스니펫 8편을 준비했다. 블로그 직접 수정은 하지 않았다.
② 파일/결과물 위치: `~/workspace/proactivity/2026-12-30-jibnote-fix/images/`, `snippets/`, 이 보고서.
③ 남은 일: 부모 브라우저 작업으로 글별 이미지 CDN 교체·FAQPage 삽입·면책 삽입 후 공개 게이트 실측. 세탁기 글(1.html)은 FAQ 자체가 없어 FAQ 섹션 추가 또는 제외 판단 필요. 최근 4편 raw 이미지는 CDN 교체만 필요(이미지 파일은 기존 자산 사용).
④ 사용자가 확인할 것: 없음.

## 교체 대상 표
| 글 | 문제 | 준비 이미지 | FAQPage | 면책 |
|---|---|---|---|---|
| 식기세척기 blog-post_757 | pollinations 6 | dishwasher-1~6 (신규 생성) | 4문항 | 있음 |
| 전자레인지 blog-post_27 | pollinations 6 | microwave-1~6 (신규) | 4 | 있음 |
| 에어프라이어 blog-post_26 | pollinations 6 | airfryer-1~6 (신규) | 4 | 있음 |
| 건조기 blog-post | pollinations 6 | dryer-1~6 (신규) | 4 | 있음 |
| 싱크대 sink-drain-odor-cleaning-guide | pollinations 2, 이미지 2 | sink-drain-1~6 (기존 자산 재사용) | 5 | 스니펫 준비 |
| 가습기 humidifier-tank-weekly-cleaning | pollinations 2, 이미지 2 | humidifier-1~6 (기존 재사용) | 5 | 스니펫 준비 |
| 창문 결로 window-condensation-morning-routine | 이미지 0 | window-condensation-1~6 (신규) | 2 | 스니펫 준비 |
| 밥솥 rice-cooker-steam-vent-cleaning | 이미지 3 | ricecooker-1~6 (기존 재사용) | 3 | 스니펫 준비 |
| 수건 towel-musty-smell-washing-guide | 이미지 5, 면책 없음 | towel-1~6 (기존 재사용) | 4 | 스니펫 준비 |
| 후드 kitchen-hood-filter-cleaning-cycle-grease | 면책 없음 | - | 3 | 스니펫 준비 |
| 욕실 곰팡이 bathroom-mold-prevention-fan-time-silicone-water | 면책 없음 | - | 4 | 스니펫 준비 |
| 냉장고 1-70 | 면책 없음 | - | 3 | 스니펫 준비 |
| 세탁기 1 | 면책·FAQ 없음 | - | 없음(FAQ 섹션 없음) | 스니펫 준비 |
| 보일러 boiler-winter-check-heating-not-working-5-steps | 면책 클래스 없음 | - | 3 | 스니펫 준비 |
| 동파 winter-freeze-prevention-meter-pipe-check | 면책 클래스 없음 | - | 5 | 스니펫 준비 |
| 공기청정기·현관문·침구·커튼 (최근 4편) | raw 이미지 6씩 | 기존 자산으로 CDN 교체 | 각 5 | 있음 |

## 캡션(alt/figcaption용)
- dishwasher: 열린 식기세척기와 깨끗한 그릇 / 필터 거름망 클로즈업 / 수도꼭지 아래 필터 헹굼 / 접시 넣는 모습 / 내부 배수구 점검 / 주방에서 청소 메모 확인. 각 캡션 끝에 "AI 생성 이미지입니다." 추가.
- microwave: 전자레인지 내부 / 물그릇 넣고 돌리기 / 내부 벽 닦기 / 회전판 분리 세척 / 문틈·패킹 닦기 / 깨끗해진 전자레인지.
- airfryer: 에어프라이어와 바스켓 / 바스켓 기름때 / 바스켓 세척 / 열선 주변 닦기 / 본체 외관 닦기 / 깨끗해진 에어프라이어 주방.
- dryer: 건조기와 세탁물 / 필터 꺼내기 / 필터 먼지 클로즈업 / 필터 먼지 제거 / 필터 물세척 / 건조기 내부 점검.
- window-condensation: 결로 맺힌 창문 / 마른 천으로 물기 닦기 / 창틀 물기 제거 / 창문 열어 환기 / 습도계 확인 / 맑아진 창문과 겨울 햇살.
- sink-drain·humidifier·ricecooker·towel: 기존 자산 파일 순서대로 본문 목차 순서에 맞춰 배치, 기존 alt·figcaption 유지.

## 스니펫
- `snippets/<slug>-faqpage.html`: 본문 끝 삽입용 FAQPage JSON-LD (18편, 세탁기 제외 전편).
- `snippets/<slug>-disclaimer.html`: 면책 없는 8편 삽입용 gq-disclaimer 문단.
