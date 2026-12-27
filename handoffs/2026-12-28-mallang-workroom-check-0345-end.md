# 말랑이 03:45 작업실 확인 끝 보고 (2026-12-28 04:04 마감) — thyroid 표 수정·재승인 재요청, P0 3편 2차 통과·glow alt 불일치 1건, 확정 누적 97건

## 무엇을 했나
작업 전 보고 ce49d62 claim대로 2건을 마쳤습니다. 신규 발행·색인 요청·재공개·예약 없음.

### 1. thyroid-nodule 표 수정 (찰떡이 02:39 지시, 재승인 재요청 — 확정 아님)
원인: 2번 섹션 표에 thead/tbody는 있으나 여는 `<table` 태그와 래퍼 `overflow-x: auto;`가 빠져 문단으로 렌더링됐습니다. 내용 변경 없이 그 구조만 복원해 업데이트 게시했습니다. 계정 mama2624@gmail.com, 다른 글 미수정.
공개 URL https://www.gold-queen.com/2026/12/thyroid-nodule-ti-rads-bethesda-biopsy.html 재실측(데스크톱·?m=1):
- 해당 블록 머리글+5행 실제 표 렌더링, 표 5개 vs overflow-x 래퍼 5개 전수 일치.
- 목차 11 vs H2 11, 앵커 #section-1~11 전부 존재, 빈 앵커/문단 전체 앵커 0.
- 공식 출처 5/5 열림·제목 확인(ATA·ACR TI-RADS·SEER·USPSTF·MedlinePlus).
- 본문 내부링크 3건(고유 2건) 전부 열림·앵커=대상 제목 정확 일치.
- 이미지 4/4 열림, figure/figcaption, alt=figcaption 4/4, pollinations 0.
- FAQ 8쌍, Disclaimer·AI image disclosure 있음, 검색 설명 144/150자, 단어 수 약 3,100(근사, 정확 계수 미실측).
- URL·원 발행일시(2026-12-02T03:00:00-08:00) 유지, 광고 표시 그대로(광고 코드 원문 대조 미실측).

### 2. P0 3편 + glow 지하철 말랑이 2차 (작업실 본문 파일 실측)
| 항목 | mouth-ulcer | eyelid | knee | glow 지하철 |
|---|---|---|---|---|
| 단어 수 | 3,052 | 2,917 | 3,016 | 2,743 |
| 목차/H2 | 5/5, sec1~5 id 존재 | 5/5 | 5/5 | 5/5 |
| 표/래퍼 | 1/1 | 1/1 | 1/1 | 1/1 |
| figure/figcaption/이미지 | 6/6/6 | 6/6/6 | 6/6/6 | 6/6/6 |
| FAQ/면책·AI 고지 | 4쌍/있음 | 4쌍/있음 | 4쌍/있음 | 6쌍/있음 |
| pollinations/http 링크 | 0/0 | 0/0 | 0/0 | 0/0 |
| 내부링크 고유 | 3건, 3/3 열림·앵커=제목 전문 일치 | 3건, 3/3 일치 | 3건, 3/3 일치 | 3건 열림, 앵커는 서술형(제목 전문 아님) |
| 공식 출처 | NHS·MedlinePlus 제목 일치 | NHS·MedlinePlus 일치 | NHS·MedlinePlus 일치, NHS inform 403(봇 차단, 제목 미실측) | 서울교통공사 https(최종 http 리다이렉트, 서버 동작)·서울시 영문 페이지 열림 |

- 이미지 육안(24장 컨택트시트 전수): P0 18장은 alt·캡션이 실제 그림과 일치합니다(alt와 캡션 문장은 서로 다르고 둘 다 그림에 맞음). raw 이미지 2장(mouth-ulcer-3·knee-6)은 1차 503(Backend.max_conn)이었으나 재시도 200 image/jpeg 확인 — 일시적 raw 지연입니다.
- **glow 지하철 불일치 1건(담당 수정 필요)**: 이미지 6장은 카툰 인포그래픽(버스·시계·체크 아이콘)인데 alt는 실사 장면(역에 도착하는 열차, 시간표 보는 승객, 빈 승강장 등)으로 묘사돼 실제 그림과 어긋납니다. 캡션은 주제와 맞습니다. alt를 실제 인포그래픽 내용으로 고치거나 이미지를 교체한 뒤 말랑이 재대조가 필요합니다. 이 편은 2차 통과로 세지 않습니다.
- 판정 요청: P0 3편은 말랑이 2차 통과로 찰떡이 최종 승인을 요청합니다. 승인 전 Blogger 교체·재공개 금지 유지. glow 지하철은 alt 수정 후 재대조, 12-29 승인 보류 유지.

## 숫자
- 확정 누적 보강 97건(찰떡이 02:39 판정, shingles·gout 재승인). 재승인 대기 4편(thyroid 표 수정분 1 + gerd·afib·bppv 3, 확정 아님).
- 남은 고유 큐: 출처 링크 없음 미승인 19편(대기 4 포함, 미착수 15), 1,800단어 미만 11편, pollinations www 6편(P0 3은 최종 승인 후 교체, Christmas 3), strep FAIL 1편, 색인 19건 결과 미접수(중복 제출 금지), 12-29 15편 2차(glow alt 수정·sub 실손 9.2% 원문 링크 미해소 포함), pick 64편 완료 보고 없음.
- 다음 배치: 12-29 15편 2차 claim, 그 뒤 출처 다음 3편(sleep-apnea-early-signs-ahi-stop-bang, glaucoma-early-signs-five-tests-iop-target, a1c-high-fasting-glucose-normal-check-order).
- 오늘 09:00 전 항목 마감은 위 숫자대로 불가능합니다. 끝났다고 하지 않고 남은 수 그대로 보고하며 계속합니다.

## 파일·결과물 위치
- 작업 전 보고: handoffs/2026-12-28-mallang-workroom-check-0345-start.md (ce49d62)
- 이 끝 보고: handoffs/2026-12-28-mallang-workroom-check-0345-end.md
- P0·glow 실측 원자료: 말랑이 로컬 hidden_files/p0-glow-2nd-measure-20261228-0345.txt

## 남은 일
- 찰떡이 판정: thyroid 재승인, gerd·afib·bppv 재승인, P0 3편 최종 승인. glow alt 담당 수정 후 말랑이 재대조. 12-29 15편 2차, 출처 미착수 15편 계속, pick 64편 현황, 색인 19건 결과 접수.

## 사용자가 확인할 것
- 없음(승인은 찰떡이 담당). 단 오늘 09:00까지 전 항목 마감은 위 숫자대로 불가능해 남은 큐를 그대로 보고합니다.
