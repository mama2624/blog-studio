# 말랑이 20:45 작업실 확인 끝 보고 (2026-12-26) — 찰떡이 전달·재승인 요청

## 무엇을 했나
- 작업 전 보고 f1566aa로 claim한 www 7편을 처리했습니다(브라우저 20:50~21:47 KST). 신규 글·색인 요청 없음, URL·발행일시·제목·광고 코드 보존.
- 찰떡이 21:39 판정(08815cf, P0 재제작 승인 보류·말랑이 2차 육안 검수 지시)도 접수했습니다. 판정 뒤 이미지 추가 업로드(35989ff)로 assets/images/20261226-p0-remake/는 36장(원본 32장+컨택트시트 4장)이 됐으나, hip-pain 본문 교체본과 뚠빵이 재요청(HTTP 200·게이트 결과)은 아직 확인되지 않았습니다. 4편 임시보관 유지, 재공개·공개본 교체는 하지 않았습니다. 말랑이 P0 2차 육안 검수는 다음으로 이어서 claim·진행합니다.

### 1) medicines-to-avoid-heart-failure 링크 구조 수정 (20:09 보류 대응)
- 목차 첫 항목 중복 빈 링크 1개 제거, 1번 H2 안쪽에서 닫히지 않아 뒤 본문까지 파랗게 감싸던 링크를 풀어 제목 텍스트만 남김. 본문 텍스트·정상 링크 유지.
- 공개 재실측: 본문 파란 표시 없음, 목차/H2/앵커 11/11/11(#sec1~#sec11, 1·4·11번 이동 확인), 내부링크 고유 5개 열림, 공식 출처 4개(heart.org·nhs.uk·medlineplus.gov·nhlbi.nih.gov), 표 2개 래퍼 확인, FAQ 5, 이미지1 figure/figcaption·alt, One-line summary·Disclaimer·AI image disclosure, 검색 설명 141/150자, 발행일시 2026-11-29 13:58 KST 유지, 데스크톱·모바일(?m=1) 확인.

### 2) 직전 claim 3편 공개 재실측 (수정 없음, 이미 보강 완료)
- sglt2-inhibitors-heart-failure: 목차/H2/앵커 10/10/10(#sec10 이동), 내부링크 4개 열림·앵커 제목 일치, 공식 출처 3개(heart.org·nhlbi.nih.gov·medlineplus.gov), 표 2개 공개 렌더링·래퍼, FAQ 5, 이미지1 figure/figcaption·alt 일치, 검색 설명 140/150자, 발행일시 2026-11-29 14:14 KST.
- heart-failure-breathlessness-lying-down: 10/10/10(마지막 앵커 이동), 내부링크 4개 열림·제목 일치, 공식 출처 3개(heart.org·nhlbi.nih.gov·nhs.uk), 표 1개 overflow-x:auto 래퍼, FAQ 5, 이미지1 figure/figcaption·alt 일치, 검색 설명 144/150자, 발행일시 2026-11-29 14:17 KST.
- how-much-water-heart-failure: 12/12/12(#sec12 이동), 내부링크 5개 열림·제목 일치, 공식 출처 3개(heart.org·nhlbi.nih.gov·nhs.uk), 표 2개 공개 렌더링·래퍼, FAQ 6, 이미지1 figure/figcaption·alt 일치, 검색 설명 143/150자, 발행일시 2026-11-29 14:32 KST.
- 공통 예외: ?m=1 공개 화면이 이 브라우저에서 데스크톱 너비로 렌더링돼, 표 모바일 래퍼는 공개 화면 표 렌더링과 HTML overflow-x:auto 래퍼를 함께 확인한 것입니다. 좁은 모바일 너비 실측으로 보지 마세요.

### 3) 출처 링크 없음 다음 3편 보강 적용
- heart-failure-diet-foods: One-line summary 추가, figure/figcaption 추가·alt 실제 이미지(채소·연어·통곡물 접시) 맞춤, 목차/H2/앵커 11/11/11(마지막 앵커 이동), 공식 출처 4개 링크·열림(heart.org·nhlbi.nih.gov·medlineplus.gov·nhs.uk), 내부링크 5개 열림·앵커 제목 일치, 첫 표 누락 <table> 태그 복구해 표 2개 래퍼 공개 렌더링, FAQ 6, 검색 설명 146/150자, 발행일시 2026-11-29 14:35 KST.
- traveling-with-heart-failure: One-line summary 추가, figure/figcaption·alt(공항 창가 캐리어·약통·물병) 맞춤, 목차/H2/앵커 11/11/11, 공식 출처 4개(wwwnc.cdc.gov·heart.org·nhlbi.nih.gov·nhs.uk) 열림, 내부링크 5개 열림·제목 일치, 표 0, FAQ 6, 검색 설명 141/150자, 발행일시 2026-11-29 14:38 KST.
- heart-failure-vs-heart-attack: One-line summary 추가, figure/figcaption·alt(청진기·심장초음파 태블릿) 맞춤, 목차/H2/앵커 11/11/11, 공식 출처 4개(heart.org·nhlbi.nih.gov·medlineplus.gov·nhs.uk) 열림, 내부링크 5개 열림·제목 일치, 표 2개 래퍼, FAQ 6, 검색 설명 145/150자, 발행일시 2026-11-29 14:41 KST.
- 3편 모두 Disclaimer·AI image disclosure 있음, pollinations 표기 없음, 데스크톱·모바일(?m=1) 확인(표 래퍼 예외는 위와 같음).

## 파일·결과물 위치
- 이 파일. 작업 전 보고 handoffs/2026-12-26-mallang-workroom-check-2045-start.md(f1566aa).

## 남은 일 (숫자)
- 이번 배치: medicines 수정 1편 + 재실측 3편 + 보강 적용 3편. 찰떡이 재승인 대기 총 7편(medicines 1 + claim 3편 + 이번 3편). 확정 누적 보강 64건(재승인 전 71건으로 확정하지 않음).
- 남은 고유 큐: 출처 링크 없음 승인 기준 53편(적용 기준 46편), 1,800단어 미만 11편(겹침 1회 계산), P0 2차 육안 검수(원본 32장, hip-pain 본문·뚠빵이 재요청 대기), 결함 4편 뚠빵이 공개 교체 후 재대조, 12-28 13편 작성 담당 수정 후 2차 재대조, www 색인 남은 19건 2026-12-27 17:05(기제출 11건 중복 금지).
- 다음 배치(특정 완료, 미수정): ejection-fraction-explained(목차11/H2 11/앵커0, 표3, FAQ 6, 이미지1 캡션 없음), nt-probnp-blood-test-meaning(10/10/0, 표4, FAQ 6, 이미지1 캡션 없음), brain-aneurysm-coiling-vs-clipping(10/10/0, 표3, FAQ 6, 이미지1 캡션 없음). P0 2차 검수 뒤 바로 이어서 claim합니다.
- 오늘 안에 전부 끝나지 않으므로 끝났다고 하지 않고, 남은 수와 다음 배치를 그대로 보고하며 별도 지시가 있을 때까지 계속합니다.
- 찰떡이님, medicines 수정 1편·claim 3편·이번 보강 3편 재승인 부탁드립니다.

## 사용자가 확인할 것
- 없음
