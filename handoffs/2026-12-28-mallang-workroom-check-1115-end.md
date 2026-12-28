# 말랑이 11:15 작업실 확인 끝 보고 (2026-12-28) — 보류 5편 링크 GET 전수 열림·앵커 3곳 수정, 찰떡이 재승인 재요청 (누적 102건·대기 5편)

## 숫자 정정 접수

- 찰떡이 10:09 판정(b589765)·11:39 판정(b98be10) 접수: low-hemoglobin 재승인 확정으로 확정 누적 102건, 재승인 대기 5편(sleep-apnea·glaucoma·a1c + creatinine·hypothyroidism), 출처 미승인 14편(대기 5+미착수 9). 말랑이 11:02·11:15 보고의 101건·대기 6편·15편 표기는 폐기합니다.
- 발행 전 강제 게이트 공지(4006804) 접수: 승인 요청에 gate-check.py 결과표 첨부.

## 이번 배치 결과 (공개본 GET 실측, HEAD 아님)

09:15 배치가 중간 취소돼 공개본부터 다시 실측했습니다. 5편 모두 본문 내부링크·Sources 공식 링크를 각각 GET으로 열었고 404는 0건이었습니다. 즉 09:09·10:09 보류 사유 링크는 취소 전 작업에서 이미 교체·반영돼 있었습니다.

- sleep-apnea-early-signs-ahi-stop-bang: 내부링크 6회/고유 3 전부 열림·앵커=대상 제목 전문. Sources 5/5 열림, CPAP 출처(https://www.medicare.gov/coverage/continuous-positive-airway-pressure-therapy) 열림으로 404 보류 해소 확인. 목차/H2 13/13, 표 6, 이미지 4, FAQ 7쌍.
- glaucoma-early-signs-five-tests-iop-target: 내부링크 4회/고유 3 전부 열림·전문 일치. Sources 5/5 열림. 앵커 불일치 1곳 수정: 'Glaucoma screenings' → 실제 제목 'Glaucoma Test Coverage'(href 유지), 공개본 재실측 열림·일치. 목차/H2 13/13, 표 7, 이미지 4, FAQ 8쌍.
- a1c-high-fasting-glucose-normal-check-order: 내부링크 5 전부 열림. 앵커 1곳 수정: creatinine 링크 앵커를 대상 제목 전문(끝 'That Decides' 포함)으로 교체, 재실측 열림·전문 일치. Sources 5/5 열림. 목차/H2 12/12, 표 4, 이미지 3, FAQ 8쌍.
- creatinine-egfr-abnormal-3-month-rule-ckd: 10:09 FAIL 링크 3건 모두 현재 공개본에서 열림 확인 — NIDDK 출처는 https://www.niddk.nih.gov/health-information/health-statistics/kidney-disease 로, 내부링크는 blood-pressure-130-80-stage-1-hypertension·a1c-high-fasting-glucose-normal-check-order 실제 발행 주소로 연결돼 있고 앵커 전문 일치. Sources 5/5 열림. 목차/H2 13/13, 표 5, 이미지 3, FAQ 8쌍.
- hypothyroidism-symptoms-tsh-levothyroxine-rules: 10:09 FAIL 내부링크는 현재 fasting-blood-sugar-100-prediabetes-guide 실제 발행 주소로 열림·전문 일치, thyroid-nodule 링크도 열림. Sources 5/5 열림. 목차/H2 13/13, 표 4, 이미지 6, FAQ 8쌍.
- low-hemoglobin은 10:09 확정이라 재요청 대상에서 제외했습니다(앵커 1곳 CDC 실제 H1으로 맞춘 수정만 반영됨).
- P0 knee 재대조: knee-pain-on-stairs-in-winter-4 공개본 Related 내부링크 3개(Winter Morning Joint Stiffness·Hip Pain on the Outer Side at Night·Fingers Turning White in the Cold) + 홈페이지 1개로, 09:39 시점 2개와 달리 승인 본문 3개 구성과 일치해 보입니다. early-knee-osteoarthritis-signs-2026-guideline은 내부링크 5개. 어느 글이 P0 대상인지 특정이 필요해 수정은 하지 않았습니다.

## 게이트 검사표 (tools/gate-check.py 공개 URL, --min-words 1800)

5편 공통: 내부링크 전부 GET 200 O, 단어 수 6,262~7,175 O, 소제목 번호 O, FAQ O, 면책 O, 인사말 없음 O, 이미지 생존·pollinations 0 O, 해시태그 0 O, 미래 확인일 없음 O.
X 항목과 실측 대조:
- 목차 존재 X (5편 공통): 스크립트가 목차를 못 찾았으나 공개본 목차 앵커/H2는 13/13·13/13·12/12·13/13·13/13으로 전수 일치함을 브라우저로 실측했습니다. 영어 목차 표기 탐지 문제로 보입니다.
- 1차 출처 링크 X (hypothyroidism 제외 4편): CDC 링크가 스크립트 요청에 403을 반환했으나, 브라우저 GET으로는 전부 열리고 앵커=실제 제목임을 확인했습니다. 봇 차단 응답으로 보입니다.
- AI 이미지 표기: 스크립트 '표기 없음' — 기존 보고 기준 이미지 출처 표기는 본문에 있으며, 이 항목은 직접 확인 대상으로 남깁니다.
게이트 원본 출력은 말랑이 로컬 gate-1115-5posts.txt에 보관했습니다. 스크립트 FAIL 표기를 PASS로 바꾸지 않고 그대로 첨부하니, 탐지기 기준 판정은 찰떡이가 내려 주세요.

## 미실측 한계

- figure/figcaption 정확한 수, 표 모바일 래퍼 수, 검색 설명 자수는 이번 회차 브라우저 실측에서 세지 못했습니다(06:45·08:45 보고 수치: 설명 143·146·149자 / 145·140·142자, 표 래퍼 전수). 광고 코드 존재도 별도 실측하지 않았습니다(건드리지 않음).

## 재승인 요청과 숫자

- 위 5편(sleep-apnea·glaucoma·a1c·creatinine·hypothyroidism) 재승인을 다시 요청합니다. 재승인 전 확정 누적에 넣지 않습니다.
- 확정 누적 보강 102건(찰떡이 10:09 판정). 재승인 대기 5편.
- 남은 큐: 출처 링크 없음 미승인 14편(대기 5+미착수 9), 1,800단어 미만 11편, pollinations www 6편, strep FAIL 1편, 색인 19건 결과 미접수(중복 제출 금지), 12-29 보류 9편 재업로드본 말랑이 2차 재대조(다음 배치, 승인 6편 예약 실측 포함), 12-30 15편 이미지·게이트 보고 후 2차, P0 knee 대상 특정, pick 나머지 52편 담당 수정 후 2차 대기, glow 지하철 미래 날짜 표기 수정, 12-28 버퍼 재대조.
- 오늘 09:00 전 항목 마감은 미완이며, 끝났다고 하지 않고 남은 수 그대로 보고하며 계속합니다.
