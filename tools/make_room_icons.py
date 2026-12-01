#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""비서실 앱 아이콘(오리지널 크림색 마스코트) 생성 — 외부 저작물 0.

  python3 tools/make_room_icons.py

만드는 것
  secretary/icons/icon-192.png · icon-512.png   (안드로이드 크롬 '홈 화면에 추가'용)
  secretary/icons/icon-180.png                  (아이폰 홈 화면용)
  secretary/icons/mascot.svg                    (같은 그림의 벡터 원본 — 손보기용)

그림은 시안(projects/secretary-room/비서실-프로토타입.html)의 복슬이를 그대로 옮긴 것이다.
머작귀(치이카와) 원본 짤은 쓰지 않는다 — 감성만 차용한 우리 그림(0원·저작권 리스크 0).
"""
from __future__ import annotations

import os

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "secretary", "icons")

CREAM = (251, 243, 228)
CREAM_DEEP = (246, 234, 214)
FUR = (255, 248, 233)
FUR_EDGE = (201, 168, 126)
INNER_EAR = (243, 199, 184)
FACE = (255, 252, 244)
INK = (74, 58, 44)
BLUSH = (248, 191, 176)
LEAF = (156, 203, 176)
LEAF_EDGE = (127, 178, 146)
MOUTH = (176, 138, 94)

SS = 4  # 슈퍼샘플링 배율


def draw_mascot(size: int) -> Image.Image:
    S = size * SS
    img = Image.new("RGB", (S, S), CREAM)
    d = ImageDraw.Draw(img)

    # 배경 — 가운데가 밝은 크림
    for i in range(S // 2, 0, -1):
        t = i / (S / 2)
        c = tuple(int(CREAM[k] * t + CREAM_DEEP[k] * (1 - t)) for k in range(3))
        d.ellipse([S / 2 - i, S / 2 - i, S / 2 + i, S / 2 + i], fill=c)

    u = S / 100.0  # 100 단위 좌표 → 픽셀

    def e(cx, cy, rx, ry, fill, outline=None, w=2.6):
        box = [(cx - rx) * u, (cy - ry) * u, (cx + rx) * u, (cy + ry) * u]
        d.ellipse(box, fill=fill, outline=outline, width=max(1, int(w * u)))

    # 귀
    e(31, 33, 12.5, 11.5, FUR, FUR_EDGE, 2.8)
    e(69, 33, 12.5, 11.5, FUR, FUR_EDGE, 2.8)
    e(31, 34, 6, 5.4, INNER_EAR)
    e(69, 34, 6, 5.4, INNER_EAR)

    # 머리
    e(50, 61, 33, 30, FUR, FUR_EDGE, 2.9)
    # 얼굴(밝은 판)
    e(50, 64, 26, 23, FACE)

    # 눈
    e(42, 61, 3.1, 3.7, INK)
    e(58, 61, 3.1, 3.7, INK)
    e(43, 59.4, 1.05, 1.05, (255, 255, 255))
    e(59, 59.4, 1.05, 1.05, (255, 255, 255))

    # 볼
    e(32.5, 68, 4.6, 3.1, BLUSH)
    e(67.5, 68, 4.6, 3.1, BLUSH)

    # 입
    d.arc([(47) * u, (65.5) * u, (53) * u, (71) * u], start=20, end=160,
          fill=MOUTH, width=max(2, int(1.5 * u)))

    # 머리 위 잎(렌즈 모양)
    import math

    pts = []
    for i in range(41):
        s = i / 40.0
        pts.append((50 + 5.4 * math.sin(math.pi * s), 23 + 21 * s))
    for i in range(41):
        s = 1 - i / 40.0
        pts.append((50 - 5.4 * math.sin(math.pi * s), 23 + 21 * s))
    d.polygon([(x * u, y * u) for x, y in pts], fill=LEAF, outline=LEAF_EDGE,
              width=max(2, int(1.2 * u)))
    d.line([(50 * u, 25 * u), (50 * u, 42 * u)], fill=LEAF_EDGE, width=max(1, int(0.8 * u)))

    return img.resize((size, size), Image.LANCZOS)


SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="512" height="512">
  <rect width="100" height="100" rx="22" fill="#FBF3E4"/>
  <circle cx="50" cy="50" r="46" fill="#FFF9EE"/>
  <ellipse cx="31" cy="33" rx="12.5" ry="11.5" fill="#FFF8E9" stroke="#C9A87E" stroke-width="2.8"/>
  <ellipse cx="69" cy="33" rx="12.5" ry="11.5" fill="#FFF8E9" stroke="#C9A87E" stroke-width="2.8"/>
  <ellipse cx="31" cy="34" rx="6" ry="5.4" fill="#F3C7B8"/>
  <ellipse cx="69" cy="34" rx="6" ry="5.4" fill="#F3C7B8"/>
  <ellipse cx="50" cy="61" rx="33" ry="30" fill="#FFF8E9" stroke="#C9A87E" stroke-width="2.9"/>
  <ellipse cx="50" cy="64" rx="26" ry="23" fill="#FFFCF4"/>
  <ellipse cx="42" cy="61" rx="3.1" ry="3.7" fill="#4A3A2C"/>
  <ellipse cx="58" cy="61" rx="3.1" ry="3.7" fill="#4A3A2C"/>
  <circle cx="43" cy="59.4" r="1.05" fill="#FFFFFF"/>
  <circle cx="59" cy="59.4" r="1.05" fill="#FFFFFF"/>
  <ellipse cx="32.5" cy="68" rx="4.6" ry="3.1" fill="#F8BFB0"/>
  <ellipse cx="67.5" cy="68" rx="4.6" ry="3.1" fill="#F8BFB0"/>
  <path d="M47 68 q3 3.2 6 0" fill="none" stroke="#B08A5E" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M50 23 C56 30 56 36 50 44 C44 36 44 30 50 23 Z" fill="#9CCBB0" stroke="#7FB292" stroke-width="1.2"/>
  <path d="M50 25 V42" stroke="#7FB292" stroke-width="0.8"/>
</svg>
"""


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    for size in (192, 512, 180):
        img = draw_mascot(size)
        path = os.path.join(OUT, "icon-%d.png" % size if size != 180 else "icon-180.png")
        img.save(path, "PNG", optimize=True)
        print("저장: %s (%d bytes)" % (path, os.path.getsize(path)))
    with open(os.path.join(OUT, "mascot.svg"), "w", encoding="utf-8") as f:
        f.write(SVG)
    print("저장: %s" % os.path.join(OUT, "mascot.svg"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
