# 2026-12-24 진진 `glow` 전량 재조사 확인 (피드 22건)

- **관련**: `handoffs/2026-12-24-audit-full-detail.md` (`6d9cbaf`)
- **확인 방식**: `glow.gold-queen.com/feeds/posts/default?alt=json&max-results=50` 읽기 전용 조회 (전체 22건)
- **결과**: 22건 중 **3건** `source` / `toc` 누락 확인 (나머지 19건 `toc`·`source`·외부링크 정상)

## 누락 3건 (실제 URL)

| # | 제목 | URL | 확인된 누락 |
| --- | --- | --- | --- |
| 1 | What to Wear in Seoul at Christmas 2026: Layers by Temperature, Wind and Walking Distance | https://glow.gold-queen.com/2026/12/what-to-wear-in-seoul-at-christmas-2026.html | `source` 없음, 외부 공식 링크 0건 (이미지 0장도 기존 확인됨) |
| 2 | Seoul Christmas Eve 2026: Cake Deadlines, Crowds and Getting Home Late | https://glow.gold-queen.com/2026/12/seoul-christmas-eve-2026-cake-deadlines-crowds-getting-home-late.html | `toc` 없음 |
| 3 | Ice Skating in Seoul at Christmas: Rinks, Rental Rules and Best Times to Go | https://glow.gold-queen.com/2026/12/ice-skating-seoul-christmas-rinks-rental-rules-best-times.html | `toc` 없음, `source` 섹션 표기 없음(외부링크 3건 있음) |

## 비고
- `www`는 찰떡이 피드 기준 0건으로 잡혔으나, 12-22~23 실제 지적 10건은 `handoffs/2026-12-23-www-2100-check.md`(`52d8681`) 및 `handoffs/2026-12-23-www-2100-check-reply.md`(`37b31eb`)에서 수정·재검토 진행 중.
- `glow` 위 3건은 수정 완료 후 `python3 tools/pre_publish_gate_check.py --url <URL> --channel www` `exit 0` 확인 필요.
- 크리(`sub` 1건: 자동차세 면책·FAQ)·토리(`1sub` 3건: 전기장판·자동차배터리·홈파티 출처·면책) 측에도 전달 완료.
