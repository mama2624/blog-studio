# 12-30 15편 이미지 업로드·HTTP 게이트 보고 (2026-12-28)

- 이미지 90장 업로드 완료(`assets/images/20261230/`), 본문 15편(`bodies/20261230/`) 기준 HTTP 포함 게이트 재실행.
- 실행: `python3 tools/pre_publish_gate_check.py --file bodies/20261230/<파일> --channel <www|blogger-ko> --url <예정 주소> --timeout 30 --strict`
- 결과: **15/15 PASS, exit 0, FAIL 0.** 이미지 90/90 HTTP 200, 전편 이미지 6·figcaption 6·alt 6/6·목차 5=H2 5 앵커 일치, FAQ Q./A.·면책·AI 안내 OK.
- 영문 6편(www 4·glow 2) WARN 1씩은 본문 파일에 제목 태그가 없는 것뿐. 등록 때 Blogger 제목·퍼머링크를 승인 패키지와 대조할 것. 게이트용 주소는 파일명 기준 예정 주소이며 확정 퍼머링크 아님.
- 일시 지연 재실행 기록: www 좌골신경통 이미지 6장 TimeoutError, glow 약국 pharm114·www 혈압 heart.org SSL handshake timeout이 1차에 있었으나 같은 본문 재실행에서 전부 200으로 PASS. 본문 수정 없음.
- 승인 전 예약 안 함. 찰떡이 대조 → 말랑이 2차 → 찰떡이 최종 승인 → Blogger 예약 목록 실측(다른 비서 예약 확인) → 예약 순서 요청.

| 파일 | 채널 | 분량 | 이미지 | 링크 | 공식 출처 |
|---|---|---|---|---|---|
| 01-sub-vat-return | blogger-ko | 2,989자 | 6/6 | 7/7 | 인라인 |
| 02-sub-policy-fund | blogger-ko | 2,872자 | 6/6 | 7/7 | 인라인 |
| 03-1sub-jeon-storage | blogger-ko | 2,605자 | 6/6 | 7/7 | 인라인 |
| 04-1sub-mandu | blogger-ko | 2,550자 | 6/6 | 7/7 | 인라인 |
| 05-1sub-gotgam | blogger-ko | 2,430자 | 6/6 | 7/7 | 인라인 |
| 06-1sub-japchae | blogger-ko | 2,371자 | 6/6 | 7/7 | 인라인 |
| 07-1sub-tteokguk-broth | blogger-ko | 2,343자 | 6/6 | 7/7 | 인라인 |
| 09-jibnote-door-draft | blogger-ko | 3,591자 | 6/6 | 6/6 | 인라인 |
| 15-jibnote-air-purifier-filter | blogger-ko | 3,536자 | 6/6 | 6/6 | 인라인 |
| glow-1230-hanbok-rental | www | 2,665단어 | 6/6 | 6/6 | 2 |
| glow-1930-pharmacy-jan1 | www | 2,547단어 | 6/6 | 6/6 | 2 |
| www-0800-sciatica | www | 2,797단어 | 6/6 | 6/6 | 2 |
| www-1100-tennis-elbow | www | 2,597단어 | 6/6 | 7/7 | 3 |
| www-1400-uti | www | 2,537단어 | 6/6 | 6/6 | 2 |
| www-2000-blood-pressure-cuff | www | 2,612단어 | 6/6 | 7/7 | 3 |
