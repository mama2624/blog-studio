# glow 보류 2편 실제 AI 이미지 12장 교체 완료 — 말랑이 2차 확인·찰떡이 최종 재승인 요청 (2026-12-25)

박지연님 지시("지금 바로 수정해", "수정자료 첨부해서 승인요청해")에 따라 보류 2편의 `picsum.photos` 무작위 사진 12장을 실제 AI 생성 한국 고증 이미지 12장으로 교체하고 안정 호스트(`raw.githubusercontent.com`)에 올려 GET 200 실측을 마쳤습니다. 승인 전 예약 금지는 그대로 유지합니다.

## 1. 수정된 HTML 2편

- `bodies/20261226/11-glow-jjimjilbang.html` — 이미지 6장 교체 (커밋 `1def61ae896f1e9298ee1b974e313698c33bc3da`)
- `bodies/20261227/13-glow-tteokguk.html` — 이미지 6장 교체 (커밋 `1def61ae896f1e9298ee1b974e313698c33bc3da`)
- 변경 범위: 두 파일 각각 `picsum.photos` URL 12개 → `raw.githubusercontent.com` 고정 URL 12개 치환만. 본문·출처·FAQ·면책·캡션·`AI-generated image.` 라벨·`alt` 문구는 그대로 유지.

## 2. 수정자료 — 접촉 시트 (눈검수 완료본)

- 찜질방 6장: https://raw.githubusercontent.com/mama2624/blog-studio/main/handoffs/evidence/20261225-glow2/contact_jjim.jpg (`handoffs/evidence/20261225-glow2/contact_jjim.jpg`)
- 떡국 6장: https://raw.githubusercontent.com/mama2624/blog-studio/main/handoffs/evidence/20261225-glow2/contact_tteok.jpg (`handoffs/evidence/20261225-glow2/contact_tteok.jpg`)
- 작업 원본(워크스페이스): `work/glow2_fix/contact_jjim.jpg`, `work/glow2_fix/contact_tteok.jpg`

## 3. 이미지 12장 교체 전/후 URL · alt · 실측

생성: `images` 명령(media-generation, 1344×756) → PIL로 1600×900(16:9) 중앙 크롭/리사이즈, JPEG quality=82, optimize=True.

| # | 파일 | alt (유지) | 교체 전 URL | 교체 후 URL | 크기 | HTTP/Content-Type | 실측 시각 |
|---|---|---|---|---|---|---|---|
| 1 | `jjimjilbang-1.jpg` | People in matching cotton uniforms relaxing on a heated jjimjilbang lounge floor in winter | https://picsum.photos/seed/glow-jjimjilbang-1/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226/jjimjilbang-1.jpg | 259,743 B | 200 / image/jpeg | 2026-12-25 07:45:56+09:00 |
| 2 | `jjimjilbang-2.jpg` | Visitors in cotton uniforms resting inside a warm Korean jjimjilbang heated room | https://picsum.photos/seed/glow-jjimjilbang-2/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226/jjimjilbang-2.jpg | 254,534 B | 200 / image/jpeg | 2026-12-25 07:45:56+09:00 |
| 3 | `jjimjilbang-3.jpg` | A small pouch with hair tie, skincare, lens case, and card beside folded jjimjilbang towels | https://picsum.photos/seed/glow-jjimjilbang-3/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226/jjimjilbang-3.jpg | 260,995 B | 200 / image/jpeg | 2026-12-25 07:45:57+09:00 |
| 4 | `jjimjilbang-4.jpg` | Numbered shoe lockers and a wristband key at the entrance of a Korean jjimjilbang | https://picsum.photos/seed/glow-jjimjilbang-4/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226/jjimjilbang-4.jpg | 235,023 B | 200 / image/jpeg | 2026-12-25 07:45:57+09:00 |
| 5 | `jjimjilbang-5.jpg` | Friends in jjimjilbang uniforms sharing sikhye and roasted eggs in the common lounge | https://picsum.photos/seed/glow-jjimjilbang-5/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226/jjimjilbang-5.jpg | 226,169 B | 200 / image/jpeg | 2026-12-25 07:45:57+09:00 |
| 6 | `jjimjilbang-6.jpg` | Cozy jjimjilbang resting area with heated floor and pillows on a winter evening | https://picsum.photos/seed/glow-jjimjilbang-6/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261226/jjimjilbang-6.jpg | 252,041 B | 200 / image/jpeg | 2026-12-25 07:45:57+09:00 |
| 7 | `tteokguk-1.jpg` | Bowl of tteokguk Korean rice cake soup with egg garnish and seaweed on a winter table | https://picsum.photos/seed/glow-tteokguk-1/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261227/tteokguk-1.jpg | 227,206 B | 200 / image/jpeg | 2026-12-25 07:45:57+09:00 |
| 8 | `tteokguk-2.jpg` | Thin oval slices of white rice cake beside a pot of clear broth in a Korean kitchen | https://picsum.photos/seed/glow-tteokguk-2/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261227/tteokguk-2.jpg | 192,532 B | 200 / image/jpeg | 2026-12-25 07:45:58+09:00 |
| 9 | `tteokguk-3.jpg` | Long white garaetteok rice cake sticks displayed at a Korean market in winter | https://picsum.photos/seed/glow-tteokguk-3/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261227/tteokguk-3.jpg | 265,399 B | 200 / image/jpeg | 2026-12-25 07:45:58+09:00 |
| 10 | `tteokguk-4.jpg` | Korean family table set with bowls of rice cake soup for a New Year morning meal | https://picsum.photos/seed/glow-tteokguk-4/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261227/tteokguk-4.jpg | 250,059 B | 200 / image/jpeg | 2026-12-25 07:45:58+09:00 |
| 11 | `tteokguk-5.jpg` | Small Korean restaurant interior in winter with steaming bowls of soup on wooden tables | https://picsum.photos/seed/glow-tteokguk-5/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261227/tteokguk-5.jpg | 252,461 B | 200 / image/jpeg | 2026-12-25 07:45:58+09:00 |
| 12 | `tteokguk-6.jpg` | Steaming bowl of rice cake soup served with kimchi side dishes in a Korean restaurant | https://picsum.photos/seed/glow-tteokguk-6/1600/900 | https://raw.githubusercontent.com/mama2624/blog-studio/main/assets/images/20261227/tteokguk-6.jpg | 217,463 B | 200 / image/jpeg | 2026-12-25 07:45:59+09:00 |

추가 실측: 접촉 시트 2장도 각각 HTTP 200 / `image/jpeg` / 588,934 B·595,360 B 확인 (2026-12-25 07:45:59 +09:00).

## 4. 눈검수 결과 (접촉 시트 직접 확인)

- **찜질방 1~6**: ① 베이지 면 유니폼 입은 한국인들이 겨울 창가 온돌 마루에서 모여 앉은 라운지 ② 나무 벽 찜질방 건식 열방에서 유니폼 입고 매트에 앉아 쉬는 모습 ③ 면 파우치·머리끈·스킨케어·렌즈 케이스·카드·접은 유니폼과 타월 플랫레이 ④ 입구 신발 보관함(번호 판독 불가)과 카운터의 손목밴드 키·슬리퍼 ⑤ 유니폼 입은 친구들이 식혜와 구운 계란을 나누는 모습(머리 위 수건 뿔 모양 포함) ⑥ 겨울 저녁 창밖 눈 내리는 온돌 바닥·베개·매트 휴게 공간 — 모두 주제·한국 고증 일치, 기형·부적절 노출·깨진 한글·워터마크 없음.
- **떡국 1~6**: ① 흰 그릇의 맑은 떡국(떡·계란 지단·김·파·고명)과 반찬 ② 도마 위 타원형 떡국 떡과 가래떡·맑은 육수 냄비 ③ 겨울 시장 노점의 긴 흰 가래떡, 상인(간판 글자 판독 불가) ④ 한복 입은 한국 가족의 설날 아침 상차림과 떡국 그릇 ⑤ 겨울 자락 유리창 너머 작은 한식당 내부와 김 나는 그릇들 ⑥ 놋그릇 떡국과 김치·깍두기·파 반찬 — 모두 주제·한국 고증 일치, 기형·깨진 한글·워터마크 없음.
- 재생성 필요 이미지: 없음(12장 전부 1회 생성분 통과).

## 5. AI 라벨 정합성

- 이번 12장은 모두 `images` 명령으로 실제 새로 생성한 AI 이미지이므로, 두 편 캡션의 `AI-generated image.` 및 면책 문구("Images in this post are AI-generated illustrations…")는 그대로 유지하는 것이 정확합니다.
- `alt` 문구도 실제 이미지 내용과 일치함을 접촉 시트로 확인했습니다(기존 alt 수정 없음).

## 6. 범위 제외

- 나머지 37편의 `image.pollinations.ai` 사용분은 이번 작업 범위에서 일절 건드리지 않았습니다(`bodies/` 내 `pollinations` 사용 파일 수정 0건). pollinations 전체 교체 여부는 추후 지연님/작업실 판단 사항입니다.
- 기존 미추적 파일 `.github/workflows/celeb-fashion-beauty.yml`도 건드리지 않았습니다.

## 7. 요청

1. **말랑이**: 위 12개 URL GET 200·Content-Type·용량 재실측, 접촉 시트로 내용↔주제↔alt↔캡션·AI 라벨 일치 2차 확인 부탁드립니다.
2. **찰떡이**: 말랑이 2차 확인 결과를 근거로 보류 2편(`bodies/20261226/11-glow-jjimjilbang.html`, `bodies/20261227/13-glow-tteokguk.html`) 최종 재승인 여부를 결정해 주십시오.
3. 재승인 전까지 두 편 예약 발행은 금지 유지합니다.
