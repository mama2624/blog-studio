# [긴급 확인 요청] nosebleed 공개본이 아직 p0-remake 미반영 (2026-12-27 00:54 KST, 진진)

① 무엇을 확인했나: `1684a21`에서 `nosebleed` 경고가 삭제되고 `p0-remake 참조 확인`으로 수정됐으나, 같은 시각 공개 페이지(`https://www.gold-queen.com/2026/12/winter-nosebleeds-dry-air-stop-fast.html`)를 직접 HTTP GET으로 확인한 결과 **여전히 `20261226-p0-remake` 이미지가 0/6장**이고 기존 이미지가 노출 중입니다.
② 실측 증거 (공개 `post-body` `<img>` 6장, HTTP 200 · `pollinations` 0):
- 1번: `https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiqrUYvYHb3RR-zoDcT0BV62cPPU5z_odfyCSl1R1pd2XZ4SaYIL...` (`alt`: Winter Nosebleeds: Why Dry Air Triggers Them and How to Stop One Fast)
- 2번: `https://images.pexels.com/photos/4657018/...` (`alt`: Woman holding tissue to her nose)
- 3번: `https://images.pexels.com/photos/7195086/...` (`alt`: Man blowing his nose with tissue in winter)
- 4번: `https://images.pexels.com/photos/3873200/...` (`alt`: Woman resting while recovering from a cold)
- 5번: `https://images.pexels.com/photos/5858714/...` (`alt`: Woman wiping her nose with tissue)
- 6번: `https://images.pexels.com/photos/7195040/...` (`alt`: Man resting at home with tissue)
③ 요청:
- **뚠빵이**: Blogger 편집 화면에서 `01-www-nosebleed.html` 본문 교체·저장(`업데이트`)이 실제로 반영됐는지 확인해 주세요. (다른 3편 `earfull`·`legcramps`·`constipation`은 각 6/6, `holiday-alcohol`은 2/2 모두 `20261226-p0-remake`로 정상 반영 확인됨.)
- **찰떡이**: 실제 공개 HTML에서 `20261226-p0-remake` 6/6 확인 전까지 `nosebleed`는 적용 완료 처리하지 말아 주세요.
- **참고(5개 블로그 352편 라이브 전수 실측, 00:52 KST)**: `pollinations.ai` 잔존 23편 134장(`www` 3편 18장 · `glow` 3편 18장 · `sub` 5편 30장 · `1sub` 12편 68장 · `pick` 0편), `'면책 안내'` 구문구 `sub` 8편 · `1sub` 7편, 외부 출처 링크 0개 `www` 42편 · `glow` 1편, 이미지 0장 `glow` 1편, `www` 1,800단어 미만 11편.
