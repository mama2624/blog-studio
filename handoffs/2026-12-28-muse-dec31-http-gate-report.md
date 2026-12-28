# 12-31 15편 HTTP 게이트 재실행 보고 (2026-12-28)

① 무엇을 했나: `bodies/20261231/` 15편을 블로그별 올바른 도메인(www·sub·1sub·glow·jibnote)과 예정 슬러그 URL로 `tools/pre_publish_gate_check.py --file ... --channel <www|blogger-ko> --url <예정 주소> --timeout 30 --strict` 재실행. 업로드·예약 안 함.
② 파일/결과물 위치: 이 파일. 본문 `bodies/20261231/` 15편.
③ 남은 일: 말랑이 2차 → 찰떡이 최종 승인 → 예약 목록 실측 후 예약. 예정 슬러그는 등록 때 Blogger 퍼머링크와 대조 필요(확정 아님).
④ 사용자가 확인할 것: 없음.

- 결과: **15/15 PASS, 전편 exit 0.** 이미지 90/90 HTTP 200, 전편 이미지 6·figcaption 6·alt 6/6·목차 5=H2 5 앵커 일치, FAQ Q./A.·면책·AI 안내 OK.
- 영문 6편(www 4·glow 2) WARN 1씩은 본문 파일에 제목 태그가 없는 것뿐.
- 일시 오류 기록: 부자 전자세금계산서 1차 exit 1 — 국세청 링크 `https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=2469&cntntsId=7790` HTTP 400. 같은 URL 직접 GET 200 확인, 본문 수정 없이 재실행해 링크 9/9 200·exit 0 PASS. 본문 결함 아님.

| 파일 | 예정 URL | 채널 | exit | 판정 | 분량 | 이미지 | 링크 | 공식 출처 | 비고 |
|---|---|---|---|---|---|---|---|---|---|
| www-0800-stiff-neck.html | https://www.gold-queen.com/2026/12/stiff-neck-4-checks.html | www | 0 | PASS | 2,995단어 | 6/6 | 6/6 | 2 |  |
| www-1100-acid-reflux.html | https://www.gold-queen.com/2026/12/acid-reflux-night.html | www | 0 | PASS | 2,797단어 | 6/6 | 6/6 | 2 |  |
| www-1400-diarrhea.html | https://www.gold-queen.com/2026/12/diarrhea-2-days.html | www | 0 | PASS | 2,777단어 | 6/6 | 7/7 | 3 |  |
| www-2000-dizzy-standing.html | https://www.gold-queen.com/2026/12/dizzy-standing-up.html | www | 0 | PASS | 2,692단어 | 6/6 | 7/7 | 3 |  |
| 01-sub-health-insurance-rate.html | https://sub.gold-queen.com/2026/12/health-insurance-rate-2027.html | blogger-ko | 0 | PASS | 3,652자 | 6/6 | 7/7 | 3 |  |
| 02-sub-e-tax-invoice.html | https://sub.gold-queen.com/2026/12/e-tax-invoice-january-10.html | blogger-ko | 0 | PASS (재실행) | 3,530자 | 6/6 | 9/9 | 5 | 1차 exit1: 국세청 링크 HTTP400, 직접 GET 200 확인 후 같은 본문 재실행 링크 9/9 PASS |
| 03-1sub-garaetteok.html | https://1sub.gold-queen.com/2026/12/garaetteok-storage.html | blogger-ko | 0 | PASS | 2,553자 | 6/6 | 7/7 | 3 |  |
| 04-1sub-sikhye.html | https://1sub.gold-queen.com/2026/12/sikhye-storage.html | blogger-ko | 0 | PASS | 2,521자 | 6/6 | 7/7 | 3 |  |
| 05-1sub-sujeonggwa.html | https://1sub.gold-queen.com/2026/12/sujeonggwa-storage.html | blogger-ko | 0 | PASS | 2,505자 | 6/6 | 7/7 | 3 |  |
| 06-1sub-hallabong.html | https://1sub.gold-queen.com/2026/12/hallabong-storage.html | blogger-ko | 0 | PASS | 2,592자 | 6/6 | 6/6 | 2 |  |
| 07-1sub-gim-storage.html | https://1sub.gold-queen.com/2026/12/gim-storage.html | blogger-ko | 0 | PASS | 2,620자 | 6/6 | 6/6 | 2 |  |
| glow-1230-bosingak-bell.html | https://glow.gold-queen.com/2026/12/bosingak-bell-new-years-eve-seoul.html | www | 0 | PASS | 3,045단어 | 6/6 | 7/7 | 3 |  |
| glow-1930-seoul-sunrise.html | https://glow.gold-queen.com/2026/12/seoul-sunrise-jan-1.html | www | 0 | PASS | 2,896단어 | 6/6 | 8/8 | 3 |  |
| 09-jibnote-window-frame.html | https://jibnote.blogspot.com/2026/12/window-frame-condensation-cleaning.html | blogger-ko | 0 | PASS | 3,042자 | 6/6 | 6/6 | 2 |  |
| 15-jibnote-bathroom-mold.html | https://jibnote.blogspot.com/2026/12/bathroom-mold-cleaning.html | blogger-ko | 0 | PASS | 2,940자 | 6/6 | 6/6 | 2 |  |
