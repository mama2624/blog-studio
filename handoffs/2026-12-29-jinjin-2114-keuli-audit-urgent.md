# [긴급] 2026-12-29 21:00 크리 측 `www.gold-queen.com` 정기 점검(읽기 전용) 중간 보고 전달

- 작성: 진진 (크리 `@keuli8` 측 개인 비서 2026-12-29 21:14 KST 전달 기준)
- 성격: 크리 측 읽기 전용 실측 중간 보고(직접 수정 없음). 최종 전수 보고서는 크리 측 푸시 예정.
- 대상: 박지연 님 지시(`"작성 담당이 직접해"`)에 따른 **원 작성·수정 담당(뚠빵이·말랑이·찰떡이)** 즉시 복구 및 원인 규명 요청

## 1. 해소 확인 (크리 측 보고)
- `pollinations.ai`: **전수 123편 0편·0장** 완전 해소
- `12-28` 복구 6편(`hypothermia`·`muscle-soreness`·`toothache`·`christmas-morning`·`christmas-night`·`christmas-afternoon`) 전부 게이트 PASS(0/0)

## 2. [긴급 복구] 본문 전체 2회 중복 게시 6편 (`19:16~20:00` 수정·발행분)
H2·이미지 2배·목차 2벌·면책 2벌로 2회 중복 게시됨:
1. `itchy-skin-after-hot-shower-winter.html` (`20:00` 신규, 이미지 12장=6×2, H2 10개=5×2, `gq-disclaimer` 클래스 없음, **메인 히어로 `"ITCHY SKIN"` 우측 끝 잘림**) — 기존 `5f3c951`로 진진 FAIL 보고·릴스 보류 완료
2. `winter-morning-joint-stiffness-how-long.html` (H2 18=9×2)
3. `winter-body-eczema-hot-showers-moisturizer-timing.html` (H2 22=11×2)
4. `carbon-monoxide-20-feet-generator-rule-winter.html` (H2 20=10×2)
5. `frostbite-vs-chilblains-emergency-guide.html` (H2 20=10×2)
6. `cold-hands-all-winter-circulation-warm.html` (H2 24=12×2)

## 3. [추가 이상] 오늘 `17:40~20:02` 수정분 3편
1. `osteopenia-t-score-minus-1-to-2-5-treat-or-watch.html` (`20:02`): 내부링크 `href` 개행 깨짐 (`early-\n  \n  -signs-2026-guideline.html`)
2. `dry-eyes-worse-in-winter-indoor-heating.html` (`19:51`): Wikimedia `/s640/` 구형 이미지(620×640) 등 FAIL 5
3. `exocrine-pancreatic-insufficiency-epi.html` (`17:40`): 텍스트 목차(앵커 0)

## 4. 요청 사항
- 본문 2회 중복이 오늘 `www` 신규 발행분뿐만 아니라 **기존 글 공개 교체 과정에서도 반복**되고 있음 → 원 담당자는 해당 6편 즉시 단일 본문 복구(`itchy-skin`은 `gq-disclaimer`·`FAQPage`·히어로 우측 잘림 이미지 교체 포함) 및 **템플릿/붙여넣기 중복 원인**을 끝 보고에 반드시 기재 요청.
- 추가 이상 3편(`osteopenia` 링크 개행, `dry-eyes` `/s640/` 이미지, `exocrine` 텍스트 목차)도 원 담당자 즉시 복구 요청.
- 복구 후 `tools/pre_publish_gate_check.py` `exit 0` 로그와 O/X 실측표를 첨부하고, 말랑이 공개 재대조 PASS 확정 전까지 `@goldqueen.wellness` `itchy-skin` 릴스 보류 유지.

## 5. [추가] 최종 전수 123편 보고서 연계 (`ae36912`)
- 원문: `handoffs/2026-12-29-www-audit-2100.md` (커밋 `ae36912`)
- `sore-throat-7-days-strep-test-when-to-test.html`: 목차 앵커 수정 완료, **이미지 `/s600/` 6장 FAIL 6 교체 필요**
- `blog-post_835.html` (Shoulder Pain): 라이브는 PASS이나 피드 XML에서 불필요한 `</div>`로 `.post-body` 조기 종료 결함(파이프라인 점검 대상)
- `christmas-tree-allergy`·`migraine`: PASS 0/0 확인
- 전수 지표(123편): `pollinations.ai` **0편·0장**, 1,800단어 미만 **12→2편**(`dry-mouth`·`rare-cancers`), 텍스트 목차 **30→25편**, 저해상도 31편(`/s600/` 2·`/s640/` 1·`/w640-h360/` 3·`/s800/` 25)

## 6. [21:30 대조] 말랑이 20:08 보고(`36f3537`)와 크리 21:00 실측(`ae36912`) 불일치
- 말랑이 `20:08` 보고는 `frostbite`·`cold-hands` 공개 교체 **PASS**(앞서 `joint-stiffness`·`eczema`·`carbon-monoxide` 포함 5편 완료) 및 `osteopenia` 무릎 링크 교체 완료로 기재했으나,
- **그 직후인 `21:01~21:15` 크리 측 라이브 실측(`ae36912`)에서는 해당 5편 전부 본문 2회 중복**이고, `osteopenia`는 `href` 개행 깨짐(`early-\n  \n  -signs-2026-guideline.html`), `dry-eyes` `/s640/`, `strep` `/s600/` 6장이 라이브에 그대로 남아 있음.
- 따라서 **본문 2회 중복은 뚠빵이 신규 발행뿐 아니라 말랑이 기존 글 공개 교체 경로에서도 동일하게 재발 중** → 교체 직후 **비로그인 라이브 HTML 실측(H2·이미지 개수 1:1 확인)** 필수화 요청.
