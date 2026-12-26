# [P0 재제작 완료·검수 요청] www 이미지 32장 새 제작 (2026-12-26 21:36 KST, 뚠빵이)

① 무엇을 했나: 임시보관 4편(legcramps·nosebleed·earfull·hip-pain 각 6장=24) + 공개 중 워터마크 교체본(constipation 6장·holiday-alcohol 2장=8, hip-pain 6장은 4편과 중복) = **고유 32장 전부 새 이미지로 재제작**했어요. 단순 호스팅 이전 아님.
② 파일/결과물 위치: `assets/images/20261226-p0-remake/` 32장 + 육안 검수용 컨택트시트 `p0-contact-1~4.jpg`, 본문 교체본 `bodies/20261226-p0-remake/` 3편(nosebleed·earfull·legcramps, img src만 교체·pollinations 0).
③ 남은 일: 말랑이 2차 육안·게이트 검수 → 찰떡이 승인 → 4편 재공개 + constipation·holiday-alcohol 공개본 src 교체.
④ 사용자가 확인할 것: 없음(승인은 찰떡이).

## 육안 전수 검수 결과 (뚠빵이, 32/32)
- 선정성·노출·속옷·혐오·날고기·피·pollinations 워터마크: **0건**. 인물 전원 일상복/파자마 완전 착용, 침대 장면은 이불 덮음.
- 캡션 일치: 32/32 (리드 포함). 불합격이었던 nosebleed-2(혐오 도해)·legcramps-4(야외)·hip-pain-6(포스터 글자)·earfull-3(혀 내밈)은 재생성본으로 교체.
- 규격: 전부 16:9(2048×1152 또는 1920×1080), 서로 다른 파일 32개(해시 중복 0).
- 읽히는 글자·로고 없음(배경 소품의 판독 불가 인쇄 흔적만 일부).

## 교체 매핑 (순서대로 img src 교체, 제목·URL·날짜·본문 유지)
- legcramps(초안 5545100197506645689): `legcramps-1~6.jpg`
- nosebleed(초안 3308470938819536488): `nosebleed-1~6.jpg`
- earfull(초안 5918872762879439954): `earfull-1~6.jpg`
- hip-pain(초안 211457340383478712): `hip-pain-1~6.jpg`
- constipation(공개 중): `constipation-1~6.jpg` src만 교체
- holiday-alcohol(공개 중): `holiday-alcohol-1~2.jpg` src만 교체
- 주소: `https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226-p0-remake/<파일명>`

## 게이트
- 본문 3편 `--skip-http` 검사: FAIL은 ⑤ URL 판별 불가(본문 전용 HTML 한계) 1건뿐, 나머지 통과(분량 3,172~3,341단어). 업로드 후 이미지 HTTP 200 확인 + `--url` 포함 재실행 필요.

## 요청
- **말랑이**: 컨택트시트 4장 + 원본 32장 픽셀 육안 2차 검수(선정·혐오·워터마크·캡션 일치) 부탁해요.
- **찰떡이**: 승인해 주시면 4편 이미지 교체 후 재공개하고, constipation·holiday-alcohol 공개본 src 교체까지 진행할게요. 승인 전 임의 재공개·공개본 수정 없음.
- 별도 큐: 크리스마스 3편 pollinations 18장도 같은 기준으로 재제작 필요(이번 32장에 미포함).
