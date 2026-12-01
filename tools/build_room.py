#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""비서실(크리·진진) 화면 빌더 — data/today.json 하나로 잠긴 비서실 HTML을 만든다.

  python3 tools/build_room.py                        # today.json → .src/secretary-index.html → secretary/index.html(잠금)
  BS_LOCK_PASSWORD=****** python3 tools/build_room.py  # 비밀번호를 환경변수로(자동화·크론용, 저장소에 남기지 말 것)
  python3 tools/build_room.py --dry-run              # 잠그지 않고 평문만 .src/ 에 렌더(눈으로 확인용)
  python3 tools/build_room.py --data 다른.json --out 다른.html

일하는 방식
  1) secretary/data/today.json 을 읽는다 — 이 저장소는 PUBLIC 이므로 이메일·전화번호·비밀번호 원문은 넣지 않는다.
  2) 오늘 화면 HTML 을 .src/secretary-index.html 에 쓴다(.src/ 는 .gitignore).
  3) tools/seal_page.py 로 본문 전체를 AES-256-GCM(PBKDF2-SHA256 600,000회)으로 잠가 secretary/index.html 을 만든다.
     → 저장소에는 salt·IV·암호문만 올라간다.

매일 아침 브리핑(my-day-preparation)에서 부르는 한 줄:
  cd <blog-studio> && python3 tools/build_room.py && git add secretary && git commit -m "chore(secretary): 비서실 갱신 $(date +%F)" && git push
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DEFAULT = os.path.join(ROOT, "secretary", "data", "today.json")
OUT_DEFAULT = os.path.join(ROOT, "secretary", "index.html")
PLAIN_DEFAULT = os.path.join(ROOT, ".src", "secretary-index.html")

STATE_CLASS = {"done": "done", "now": "now", "todo": ""}

# ── 담당·지시 복사 기본값 (today.json 에 해당 필드가 없어도 이 값으로 동작 = 하위 호환) ──
ASSIGNEE_DEFAULT = "크리"
COPY_PREFIX = "[비서실 지시]"
COPY_HINT_DEFAULT = "여력 있는 비서 우선 처리"
COPY_VERB_DEFAULT = "진행해 주세요"
COPY_VERB_FREEBIE = "응모·설문 진행해 주세요"
TEAM_TONES = ("ok", "wait", "busy", "off")
TEAM_DEFAULT = {
    "members": [
        {"name": "크리", "state": "정상 가동", "tone": "ok"},
        {"name": "진진", "state": "협업 대기", "tone": "wait"},
    ],
    "note": "한도 소진 시 상호 자동 백업",
}


def esc(v) -> str:
    return html.escape("" if v is None else str(v), quote=False)


def attr(v) -> str:
    return html.escape("" if v is None else str(v), quote=True)


def raw(v) -> str:
    """이미 HTML 조각을 담고 있는 필드(굵게·강조 표시)는 그대로 둔다 — today.json 은 우리가 쓴 파일이다."""
    return "" if v is None else str(v)


def gen_clock(value: str) -> str:
    """_meta.generated_at("2026-12-01 22:20 KST") → "22:20". 못 읽으면 빈 문자열."""
    m = re.search(r"(\d{1,2}):(\d{2})", value or "")
    return "%02d:%02d" % (int(m.group(1)), int(m.group(2))) if m else ""


def hero_top_line(hero: dict, meta: dict) -> str:
    """방 상단 바 — '지금 몇 시'가 아니라 '언제 만든 자료인지'를 보여 준다(맨 위 실시간 시계와 구분)."""
    base = (hero.get("top") or "크리 비서실").strip()
    stamp = gen_clock(meta.get("generated_at"))
    if not stamp or "방금 갱신" in base:
        return base
    return "%s (방금 갱신: %s)" % (base, stamp)


# ─────────────────────────────────────────────────────────── CSS
CSS = """
  :root{
    --cream:#FBF3E4; --card:#FFFDF8; --line:#EADFCB; --ink:#4A3F35; --dim:#8C7D6B;
    --peach:#FFB4A2; --mint:#B8E0D2; --butter:#FFE08A; --sky:#A8D8EA; --rose:#F2A0A8;
    --shadow:0 10px 26px rgba(122,100,74,.13);
    --r:22px;
  }
  *{box-sizing:border-box}
  html,body{margin:0}
  body{
    background:
      radial-gradient(120% 60% at 50% 0%, #FFF9EE 0%, var(--cream) 55%, #F6EAD6 100%);
    color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif;
    -webkit-text-size-adjust:100%;
    padding:0 0 40px;
  }
  .wrap{max-width:520px;margin:0 auto;padding:0 16px}

  /* ── 인사 ── */
  .greet{padding:22px 4px 12px;text-align:center}
  .date{font-size:12.5px;color:var(--dim);letter-spacing:.02em}
  .date .live{display:inline-block;width:6px;height:6px;border-radius:50%;background:#7EC8A9;
    margin-right:6px;vertical-align:1px;box-shadow:0 0 0 3px rgba(126,200,169,.22);animation:beat 2.6s ease-in-out infinite}
  @keyframes beat{0%,100%{opacity:1}50%{opacity:.4}}
  @media (prefers-reduced-motion:reduce){ .date .live{animation:none} }
  .greet h1{margin:8px 0 6px;font-size:22px;line-height:1.35;letter-spacing:-.03em;font-weight:800}
  .greet h1 em{font-style:normal;background:linear-gradient(transparent 62%, var(--butter) 62%);padding:0 2px}
  .greet p{margin:0;font-size:12.5px;color:var(--dim);line-height:1.5}
  .chips{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;margin-top:12px}
  .chip{display:inline-flex;align-items:center;gap:5px;background:#fff;border:1px solid var(--line);
    border-radius:999px;padding:6px 11px;font-size:12px;font-weight:600;box-shadow:0 3px 10px rgba(122,100,74,.07);white-space:nowrap}
  .chip.warn{background:#FFF1EC;border-color:#FFD9CD;color:#B4553D}
  .chip.mint{background:#EFFAF4;border-color:#CDEBDF;color:#3C7A66}

  /* ── 크리·진진 협업 상태 바 ── */
  .team{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:4px 10px;margin-top:9px;
    padding:8px 12px;border-radius:14px;background:rgba(255,253,248,.86);border:1px solid var(--line);
    box-shadow:0 3px 10px rgba(122,100,74,.06)}
  .team-row{display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:6px 12px}
  .tm{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;font-weight:700;color:#6E5F4D;white-space:nowrap}
  .tm .dt{width:6px;height:6px;border-radius:50%;background:#C0B7AA;flex:0 0 auto}
  .tm.ok .dt{background:#5FBF97;box-shadow:0 0 0 3px rgba(95,191,151,.18)}
  .tm.wait .dt{background:#E9B44C;box-shadow:0 0 0 3px rgba(233,180,76,.18)}
  .tm.busy .dt{background:#E88A7D;box-shadow:0 0 0 3px rgba(232,138,125,.18)}
  .tm b{font-weight:800;color:#4A3F35}
  .team-note{font-size:10.8px;color:var(--dim);font-weight:600;line-height:1.4}
  @media (max-width:420px){ .team{flex-direction:column;gap:4px} }

  /* ── 방 ── */
  .room{position:relative;border-radius:26px;overflow:hidden;box-shadow:var(--shadow);
    border:1px solid #E6D8C0;background:#F7ECDA;margin-top:6px}
  .room svg{display:block;width:100%;height:auto}
  .room .veil{position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,250,240,.75) 0%,rgba(255,250,240,.28) 12%,rgba(255,250,240,0) 26%)}
  .room .top{position:absolute;left:0;right:0;top:0;padding:14px 16px 0}
  .who{display:flex;align-items:center;gap:8px;font-size:12px;color:#7A6A56;font-weight:700}
  .dot{width:7px;height:7px;border-radius:50%;background:#7EC8A9;box-shadow:0 0 0 3px rgba(126,200,169,.25)}
  .bubble{position:absolute;left:13px;right:58px;bottom:12px;background:rgba(255,253,248,.97);
    border:1px solid #F0E3CE;border-radius:16px;padding:9px 12px 10px;box-shadow:0 8px 22px rgba(122,100,74,.16)}
  .bubble .nm{display:block;font-size:11px;color:#A08A6B;font-weight:700;margin-bottom:2px}
  .bubble .tx{font-size:12.5px;line-height:1.5;letter-spacing:-.01em}
  .bubble:after{content:"";position:absolute;left:28px;bottom:-7px;width:13px;height:13px;background:rgba(255,253,248,.97);
    border-right:1px solid #F0E3CE;border-bottom:1px solid #F0E3CE;transform:rotate(45deg)}

  /* ── 카드 ── */
  section.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);
    box-shadow:var(--shadow);margin-top:14px;overflow:hidden}
  .hd{display:flex;align-items:center;gap:8px;padding:14px 16px 0}
  .hd h2{margin:0;font-size:15px;font-weight:800;letter-spacing:-.02em}
  .hd .tag{margin-left:auto;font-size:10.5px;font-weight:800;letter-spacing:.02em;padding:3px 8px;border-radius:999px}
  .tag.k{background:#FFF0EA;color:#C4653F}
  .tag.j{background:#FDEFF3;color:#B4577A}
  .hd .sub{font-size:11.5px;color:var(--dim);font-weight:600}
  .bd{padding:10px 16px 16px}

  ul.list{list-style:none;margin:0;padding:0}
  ul.list li{display:flex;gap:9px;padding:9px 0;border-top:1px dashed #F0E6D6;font-size:13px;line-height:1.5}
  ul.list li:first-child{border-top:0}
  ul.list .ic{flex:0 0 auto;font-size:14px;line-height:1.4}
  ul.list b{font-weight:800}
  ul.list small{display:block;color:var(--dim);font-size:11.5px;margin-top:2px;line-height:1.45}
  .hl{background:linear-gradient(transparent 60%, #FFF0B8 60%);font-weight:800;padding:0 1px}

  .dday{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:14px;background:#FFF7E8;
    border:1px solid #F3E3C2;margin-top:8px}
  .dday:first-child{margin-top:0}
  .dday .n{flex:0 0 46px;text-align:center;font-weight:900;font-size:13px;color:#B37A1F}
  .dday .t{font-size:12.5px;line-height:1.45}
  .dday .t small{display:block;color:var(--dim);font-size:11px}
  .dday.hot{background:#FFF0EC;border-color:#FFD6CB}
  .dday.hot .n{color:#C0503A}

  /* 타임라인 */
  .tl{margin:4px 0 0;padding:0;list-style:none}
  .tl li{position:relative;padding:0 0 13px 60px;font-size:12.2px;line-height:1.45}
  .tl li:last-child{padding-bottom:0}
  .tl li:before{content:"";position:absolute;left:52px;top:6px;bottom:-2px;width:2px;background:#F0E6D6}
  .tl li:last-child:before{display:none}
  .tl .tm{position:absolute;left:0;top:0;width:44px;text-align:right;font-size:11.5px;font-weight:800;color:#9A876F;font-variant-numeric:tabular-nums}
  .tl .pt{position:absolute;left:48px;top:4px;width:10px;height:10px;border-radius:50%;background:#fff;border:2px solid #D9C9B0}
  .tl .own{display:inline-block;font-size:9.5px;font-weight:800;padding:1px 5px;border-radius:999px;margin-left:4px;vertical-align:1px;white-space:nowrap}
  .own.k{background:#FFF0EA;color:#C4653F}
  .own.j{background:#FDEFF3;color:#B4577A}
  .tl .done{color:#9A9A9A}
  .tl .done .tm{color:#BDB2A3}
  .tl .done .pt{background:#DDEFE5;border-color:#9FD3BC}
  .tl .now .pt{background:var(--peach);border-color:#F08A72;box-shadow:0 0 0 4px rgba(255,180,162,.25)}
  .tl .now{font-weight:800}
  .tl .memo{display:block;color:var(--dim);font-size:11px;margin-top:2px;line-height:1.4}

  .grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:2px}
  .mini{background:#FFF9EE;border:1px solid var(--line);border-radius:14px;padding:10px 11px}
  .mini b{display:block;font-size:11.5px;color:var(--dim);font-weight:700}
  .mini span{font-size:13.5px;font-weight:800}

  details{margin-top:10px;border-top:1px dashed #F0E6D6;padding-top:8px}
  details summary{cursor:pointer;font-size:12.5px;font-weight:800;color:#7A6A56;list-style:none}
  details summary::-webkit-details-marker{display:none}
  details summary:after{content:" ＋";font-weight:800;color:#B9A88F}
  details[open] summary:after{content:" －"}
  details .inner{font-size:12.5px;line-height:1.6;color:#5C4F41;padding:8px 0 2px}
  details .inner p{margin:0 0 8px}
  details .inner p:last-child{margin:0}

  /* 무료응모·설문 */
  .sect-note{font-size:11.5px;color:var(--dim);line-height:1.5;margin:0 0 8px}
  .free{display:flex;gap:9px;padding:10px 0;border-top:1px dashed #F0E6D6}
  .free:first-of-type{border-top:0;padding-top:2px}
  .free .dd{flex:0 0 44px;height:fit-content;text-align:center;font-weight:900;font-size:11.5px;color:#B37A1F;
    background:#FFF7E8;border:1px solid #F3E3C2;border-radius:10px;padding:6px 0;font-variant-numeric:tabular-nums}
  .free .bb{flex:1;min-width:0}
  .free .tt{font-size:12.8px;font-weight:800;line-height:1.4}
  .free .og{display:block;font-size:11px;color:var(--dim);font-weight:600;margin-top:1px}
  .free .mt{font-size:11.5px;color:#5C4F41;line-height:1.45;margin-top:3px}
  .free .go{display:inline-flex;align-items:center;gap:4px;margin-top:6px;text-decoration:none;
    font-size:11.5px;font-weight:800;color:#8A5A2B;background:#FFF9EE;border:1px solid var(--line);
    border-radius:10px;padding:5px 9px}
  .free .row{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:6px}
  .free .row .go,.free .row .copy,.free .row .del{margin-top:0}
  .auth{display:inline-block;font-size:9.5px;font-weight:800;padding:1px 6px;border-radius:999px;vertical-align:1px;white-space:nowrap}
  .auth.ok{background:#EFFAF4;color:#3C7A66;border:1px solid #CDEBDF}
  .auth.warn{background:#FFF1EC;color:#B4553D;border:1px solid #FFD9CD}

  /* 담당 뱃지 (크리 / 진진 / 여력 있는 쪽) */
  .asg{display:inline-block;font-size:9.5px;font-weight:800;padding:1px 6px;border-radius:999px;
    margin-left:3px;vertical-align:1.5px;white-space:nowrap;border:1px solid transparent}
  .asg.k{background:#FFF0EA;color:#C4653F;border-color:#FFD9CD}
  .asg.j{background:#FDEFF3;color:#B4577A;border-color:#F8D5E0}
  .asg.a{background:#EFF6FA;color:#3D7590;border-color:#CFE6F2}

  /* ⚡ 바로 지시 / 🚫 제외 */
  .copy,.del{display:inline-flex;align-items:center;gap:4px;margin-top:7px;padding:5px 9px;border-radius:10px;
    font-family:inherit;font-size:11px;font-weight:800;line-height:1.2;cursor:pointer;
    transition:background .15s,border-color .15s,color .15s}
  .copy{border:1px solid #E6D8C0;background:#FFFDF8;color:#8A6A45}
  .copy:hover{background:#FFF4DC;border-color:#E3CA9E;color:#7A5A34}
  .copy:active{transform:translateY(1px)}
  .copy:focus-visible{outline:2px solid #E3A857;outline-offset:2px}
  .copy.ok{background:#EFFAF4;border-color:#9FD3BC;color:#2F7A5E}
  .copy[disabled]{opacity:1;cursor:default}
  .del{border:1px solid #E6DCCE;background:#FFFCF7;color:#8A7561}
  .del:hover{background:#F6EDDF;border-color:#DFCDB2;color:#6B563F}
  .del:active{transform:translateY(1px)}
  .del:focus-visible{outline:2px solid #E3A857;outline-offset:2px}
  [data-hide-key].is-hidden{display:none !important}
  .restore{margin:10px 0 0;padding:0;border:0;background:none;font-family:inherit;font-size:11px;font-weight:800;
    color:#A08A72;text-decoration:underline;text-underline-offset:2px;cursor:pointer}
  .restore:hover{color:#7A5A34}
  .restore:focus-visible{outline:2px solid #E3A857;outline-offset:2px}
  .restore[hidden]{display:none}

  /* 🚫 제외 안내 토스트 — 화면 아래에서 잠깐 떠 있다 사라진다 */
  .toast{position:fixed;left:50%;bottom:calc(18px + env(safe-area-inset-bottom,0px));
    transform:translateX(-50%) translateY(6px);max-width:min(440px,calc(100vw - 32px));
    background:rgba(74,63,53,.96);color:#FFF8EC;font-size:12.5px;font-weight:700;line-height:1.45;
    padding:10px 14px;border-radius:14px;box-shadow:0 10px 26px rgba(80,62,44,.28);
    z-index:60;text-align:center;pointer-events:none;opacity:0;transition:opacity .18s ease,transform .18s ease}
  .toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
  .toast[hidden]{display:none}

  .links{display:flex;flex-wrap:wrap;gap:8px}
  .links a{display:inline-flex;align-items:center;gap:6px;text-decoration:none;color:#5C4F41;
    background:#FFF9EE;border:1px solid var(--line);border-radius:12px;padding:9px 12px;font-size:12.5px;font-weight:700}
  .foot{display:none}
  @media (max-width:380px){ .greet h1{font-size:20px} .tl li{padding-left:58px} }
"""

# ─────────────────────────────────────────────────────────── 방 그림(오리지널 크림 마스코트 · SVG)
ROOM_SVG = """<svg viewBox="0 0 480 540" role="img" aria-label="햇살 드는 방에서 노트북을 보는 크림색 마스코트">
  <defs>
    <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FDF5E6"/><stop offset="1" stop-color="#F4E5CD"/></linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCB07C"/><stop offset="1" stop-color="#C08F5D"/></linearGradient>
    <linearGradient id="sun" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF8DE"/><stop offset="1" stop-color="#FFE6A2"/></linearGradient>
    <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8E9"/><stop offset="1" stop-color="#F6E3C4"/></linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFF3C9" stop-opacity=".9"/><stop offset="1" stop-color="#FFF3C9" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="480" height="540" fill="url(#wall)"/>
  <g stroke="#EBDCC3" stroke-width="1" opacity=".65"><path d="M0 74h480M0 148h480M0 222h480M0 296h480"/></g>
  <g>
    <rect x="28" y="58" width="140" height="158" rx="8" fill="#CFE9F2" stroke="#E3CBA9" stroke-width="7"/>
    <rect x="28" y="58" width="140" height="158" rx="8" fill="none" stroke="#D9BE99" stroke-width="2"/>
    <path d="M98 58v158M28 137h140" stroke="#E3CBA9" stroke-width="6"/>
    <circle cx="128" cy="96" r="17" fill="url(#sun)"/>
    <ellipse cx="64" cy="112" rx="19" ry="8" fill="#fff" opacity=".85"/>
    <ellipse cx="112" cy="172" rx="22" ry="7" fill="#fff" opacity=".6"/>
    <rect x="20" y="48" width="156" height="9" rx="4" fill="#D8B98F"/>
  </g>
  <path d="M14 50h30c-6 62-4 124 3 182H14z" fill="#F7D6C6" opacity=".92"/>
  <path d="M152 50h32v182h-36c6-58 8-120 4-182z" fill="#F7D6C6" opacity=".92"/>
  <g stroke="#EFC4B1" stroke-width="1.6" opacity=".8"><path d="M24 70c4 50 4 100 6 150M164 70c-3 50-4 100-3 150"/></g>
  <path d="M168 112 L392 330 L268 372 Z" fill="url(#glow)" opacity=".75"/>
  <g>
    <rect x="308" y="96" width="150" height="10" rx="4" fill="#D8B98F"/>
    <rect x="308" y="182" width="150" height="10" rx="4" fill="#D8B98F"/>
    <rect x="318" y="80" width="12" height="16" fill="#B9D9C6"/>
    <rect x="332" y="72" width="13" height="24" fill="#F3C9A6"/>
    <rect x="347" y="78" width="12" height="18" fill="#D9C3E6"/>
    <rect x="361" y="68" width="15" height="28" fill="#A8D8EA"/>
    <rect x="379" y="82" width="11" height="14" fill="#F6C7C0"/>
    <path d="M414 166h28l-4 16h-20z" fill="#D89A6A"/>
    <path d="M428 166c-11-6-13-19-7-25 9 2 11 13 7 25z" fill="#8FC7A4"/>
    <path d="M428 166c10-8 9-21 3-26-8 4-8 16-3 26z" fill="#A9D8B6"/>
    <rect x="322" y="170" width="24" height="12" rx="3" fill="#E9D3B4"/>
    <rect x="350" y="172" width="10" height="10" rx="2" fill="#F2CBB6"/>
  </g>
  <rect y="352" width="480" height="188" fill="url(#floor)"/>
  <g stroke="#B5824F" stroke-width="1" opacity=".4"><path d="M0 380h480M0 412h480M0 448h480M0 486h480"/></g>
  <ellipse cx="240" cy="486" rx="196" ry="42" fill="#F6E6C9"/>
  <ellipse cx="240" cy="486" rx="196" ry="42" fill="none" stroke="#E7CEAB" stroke-width="2"/>
  <ellipse cx="240" cy="486" rx="150" ry="30" fill="none" stroke="#EED9BB" stroke-width="2"/>
  <g>
    <ellipse cx="212" cy="316" rx="74" ry="66" fill="url(#fur)" stroke="#C9A87E" stroke-width="2.6"/>
    <ellipse cx="152" cy="258" rx="19" ry="17" fill="#FBEFD8" stroke="#C9A87E" stroke-width="2.6"/>
    <ellipse cx="272" cy="258" rx="19" ry="17" fill="#FBEFD8" stroke="#C9A87E" stroke-width="2.6"/>
    <ellipse cx="152" cy="259" rx="9" ry="8" fill="#F3C7B8"/>
    <ellipse cx="272" cy="259" rx="9" ry="8" fill="#F3C7B8"/>
    <ellipse cx="212" cy="306" rx="58" ry="50" fill="#FFFCF4" opacity=".96"/>
    <ellipse cx="188" cy="302" rx="6.5" ry="7.5" fill="#4A3A2C"/>
    <ellipse cx="236" cy="302" rx="6.5" ry="7.5" fill="#4A3A2C"/>
    <circle cx="190" cy="299" r="2.2" fill="#fff"/>
    <circle cx="238" cy="299" r="2.2" fill="#fff"/>
    <ellipse cx="168" cy="318" rx="10" ry="6.5" fill="#F8BFB0" opacity=".75"/>
    <ellipse cx="256" cy="318" rx="10" ry="6.5" fill="#F8BFB0" opacity=".75"/>
    <path d="M206 316q6 6 12 0" stroke="#B08A5E" stroke-width="2.1" fill="none" stroke-linecap="round"/>
    <path d="M212 253c-9-9-7-19 2-24 7 7 6 16-2 24z" fill="#9CCBB0" stroke="#7FB292" stroke-width="1.6"/>
  </g>
  <g>
    <rect x="58" y="372" width="368" height="15" rx="6" fill="#C99A66"/>
    <rect x="58" y="387" width="368" height="7" rx="3" fill="#B07D4B"/>
    <rect x="84" y="394" width="15" height="76" rx="4" fill="#B07D4B"/>
    <rect x="386" y="394" width="15" height="76" rx="4" fill="#B07D4B"/>
    <ellipse cx="180" cy="374" rx="17" ry="9" fill="#FCF1DC" stroke="#C9A87E" stroke-width="2.2"/>
    <ellipse cx="244" cy="374" rx="17" ry="9" fill="#FCF1DC" stroke="#C9A87E" stroke-width="2.2"/>
    <g stroke="#DCC6A6" stroke-width="1.6"><path d="M174 371v5M180 370v6M186 371v5M238 371v5M244 370v6M250 371v5"/></g>
  </g>
  <g>
    <rect x="286" y="300" width="106" height="66" rx="9" fill="#9AA3AC"/>
    <rect x="294" y="308" width="90" height="50" rx="6" fill="#B4BCC4"/>
    <circle cx="339" cy="333" r="9" fill="#CBD2D8"/>
    <rect x="278" y="364" width="122" height="9" rx="4" fill="#8A9299"/>
  </g>
  <g>
    <path d="M104 344h32v22a11 11 0 0 1-11 11h-10a11 11 0 0 1-11-11z" fill="#FFFDF7" stroke="#D9C3A2" stroke-width="2.4"/>
    <path d="M136 350h8a7 7 0 0 1 0 14h-8" fill="none" stroke="#D9C3A2" stroke-width="2.4"/>
    <ellipse cx="120" cy="345" rx="16" ry="4.6" fill="#B07A45"/>
    <path d="M114 336c-5-8 5-10 0-18M124 336c-5-8 5-10 0-18" stroke="#D7C4A8" stroke-width="2" fill="none" stroke-linecap="round" opacity=".9"/>
  </g>
  <g>
    <rect x="70" y="352" width="11" height="20" fill="#B9D9C6"/>
    <rect x="83" y="347" width="10" height="25" fill="#F3C9A6"/>
    <rect x="95" y="354" width="9" height="18" fill="#D9C3E6"/>
  </g>
  <g>
    <rect x="418" y="330" width="7" height="42" rx="3" fill="#C9A87E"/>
    <ellipse cx="421" cy="372" rx="17" ry="5" fill="#C9A87E"/>
    <path d="M400 332c0-11 10-19 21-19s19 8 19 19z" fill="#F7D6C6" stroke="#D9AE97" stroke-width="2"/>
    <ellipse cx="421" cy="334" rx="13" ry="4" fill="#FFF0C9"/>
  </g>
  <g>
    <path d="M42 452h30l-5 22h-20z" fill="#D89A6A"/>
    <path d="M57 452c-12-7-14-21-7-28 10 3 12 15 7 28z" fill="#8FC7A4"/>
    <path d="M57 452c11-9 10-23 3-29-9 5-9 18-3 29z" fill="#A9D8B6"/>
  </g>
</svg>"""


# ─────────────────────────────────────────────────────────── 조각들
def owner_name(item) -> str:
    """항목 담당 — 없으면 기본값(크리). today.json 은 값을, 렌더는 기본값을 책임진다."""
    name = (item.get("assignee") or "").strip() if isinstance(item, dict) else ""
    return name or ASSIGNEE_DEFAULT


def owner_class(name: str) -> str:
    if name == "진진":
        return "j"
    if name == "크리":
        return "k"
    return "a"


def owner_badge(item) -> str:
    name = owner_name(item)
    return '<span class="asg %s" title="담당">%s</span>' % (owner_class(name), esc(name))


def copy_text(item, verb: str, hint: str) -> str:
    """클립보드로 나가는 지시문 — 제목·담당만 담는다(이메일·전화·성함 같은 개인정보는 절대 넣지 않는다)."""
    explicit = (item.get("copy") or "").strip() if isinstance(item, dict) else ""
    if explicit:
        return explicit
    title = (item.get("title") or "").strip()
    return '%s "%s" %s. (담당: %s / %s)' % (COPY_PREFIX, title, verb, owner_name(item),
                                           hint or COPY_HINT_DEFAULT)


def copy_button(text: str) -> str:
    return ('<button type="button" class="copy" data-copy="%s" aria-label="이 항목 지시문을 복사하고 피클 앱을 엽니다">'
            '⚡ 바로 지시</button>' % attr(text))


# ── 🚫 제외 (2026-12-02 지시) — 화면에서만 숨기고(2026-12-01), 제외 요청 문구를 클립보드로 넘긴다.
#    today.json 은 건드리지 않는다. 문구에는 제목만 담는다(이메일·전화·성함 같은 개인정보 금지). ──
EXCLUDE_PREFIX = "[비서실 제외 요청]"
EXCLUDE_SUFFIX = "— 이 항목은 앞으로 제외해 줘."
EXCLUDE_TOAST = "제외 문구를 복사했어요. 피클에 붙여넣어 보내주세요!"
EXCLUDE_TOAST_FAIL = "제외 문구 복사에 실패했어요 — 오늘 화면에서만 숨겼어요."


def hide_key(sec: str, item) -> str:
    """항목 키 = 섹션 + 제목 해시. 날짜는 localStorage 키 쪽에 붙으므로 같은 항목은 날마다 새로 산다."""
    title = (item.get("title") or "").strip() if isinstance(item, dict) else ""
    return "%s-%s" % (sec, hashlib.sha1(title.encode("utf-8")).hexdigest()[:10])


def hide_attrs(sec: str, item) -> str:
    return ' data-hide-key="%s" data-sec="%s"' % (attr(hide_key(sec, item)), attr(sec))


def exclude_text(item) -> str:
    """피클로 붙여넣을 제외 요청 문구 — 제목만 담는다(HTML 굵게 표시는 걷어 낸다)."""
    explicit = (item.get("exclude") or "").strip() if isinstance(item, dict) else ""
    if explicit:
        return explicit
    title = (item.get("title") or "") if isinstance(item, dict) else ""
    title = re.sub(r"<[^>]+>", "", str(title))
    title = re.sub(r"\s+", " ", title).strip()
    return "%s %s %s" % (EXCLUDE_PREFIX, title, EXCLUDE_SUFFIX)


def delete_button(item) -> str:
    return ('<button type="button" class="del" data-exclude="%s" '
            'aria-label="이 항목을 오늘 화면에서 숨기고 제외 요청 문구를 복사한 뒤 피클을 엽니다">'
            '🚫 제외</button>' % attr(exclude_text(item)))


def render_team(data) -> str:
    team = data.get("team") or {}
    members = team.get("members") or TEAM_DEFAULT["members"]
    note = team.get("note", TEAM_DEFAULT["note"])
    pills = []
    for m in members:
        if not isinstance(m, dict):
            continue
        tone = (m.get("tone") or "ok").strip()
        cls = "tm" + (" " + tone if tone in TEAM_TONES else "")
        pills.append('      <span class="%s"><i class="dt"></i>%s <b>%s</b></span>'
                     % (cls, esc(m.get("name")), esc(m.get("state"))))
    out = ['    <div class="team" aria-label="크리·진진 협업 상태">',
           '      <div class="team-row">']
    out.extend(pills)
    out.append('      </div>')
    if note:
        out.append('      <span class="team-note">%s</span>' % esc(note))
    out.append('    </div>')
    return "\n".join(out)


def render_chips(chips) -> str:
    out = []
    for c in chips or []:
        tone = (c.get("tone") or "").strip()
        cls = "chip" + (" " + tone if tone else "")
        out.append('      <span class="%s">%s %s</span>' % (cls, esc(c.get("icon", "")), esc(c.get("text", ""))))
    return "\n".join(out)


def render_urgent(items, hint: str = COPY_HINT_DEFAULT) -> str:
    out = []
    for it in items or []:
        cls = "dday hot" if it.get("hot") else "dday"
        note = '<small>%s</small>' % esc(it.get("note")) if it.get("note") else ""
        out.append(
            '      <div class="%s"%s>\n'
            '        <div class="n">%s</div>\n'
            '        <div class="t"><b>%s</b>%s%s%s %s</div>\n'
            '      </div>' % (cls, hide_attrs("urgent", it), esc(it.get("badge")), esc(it.get("title")),
                             owner_badge(it), note, copy_button(copy_text(it, COPY_VERB_DEFAULT, hint)),
                             delete_button(it)))
    return "\n".join(out)


def render_minis(cards) -> str:
    return "\n".join(
        '        <div class="mini"><b>%s</b><span>%s</span></div>' % (esc(c.get("label")), raw(c.get("value")))
        for c in cards or [])


def render_news(items) -> str:
    out = []
    for it in items or []:
        note = '<small>%s</small>' % esc(it.get("note")) if it.get("note") else ""
        out.append('        <li><span class="ic">%s</span><div><b>%s</b> — %s%s</div></li>'
                   % (esc(it.get("icon", "")), esc(it.get("title")), raw(it.get("text")), note))
    return "\n".join(out)


def render_details(items) -> str:
    out = []
    for it in items or []:
        paras = "\n".join("          <p>%s</p>" % raw(p) for p in it.get("paras") or [])
        out.append(
            '      <details>\n'
            '        <summary>%s</summary>\n'
            '        <div class="inner">\n%s\n        </div>\n'
            '      </details>' % (esc(it.get("summary")), paras))
    return "\n".join(out)


def render_freebies(fb, hint: str = COPY_HINT_DEFAULT) -> str:
    out = []
    for it in fb.get("items") or []:
        tone = it.get("auth_tone") or "ok"
        note = '<div class="mt">%s</div>' % esc(it.get("note")) if it.get("note") else ""
        out.append(
            '      <div class="free"%s>\n'
            '        <div class="dd">%s</div>\n'
            '        <div class="bb">\n'
            '          <div class="tt">%s <span class="auth %s">%s</span>%s</div>\n'
            '          <span class="og">%s</span>\n'
            '          <div class="mt">%s</div>\n'
            '          %s\n'
            '          <div class="row">\n'
            '            <a class="go" href="%s" target="_blank" rel="noopener noreferrer">응모·설문 열기 ↗</a>\n'
            '            %s\n'
            '            %s\n'
            '          </div>\n'
            '        </div>\n'
            '      </div>' % (
                hide_attrs("free", it),
                esc(it.get("deadline")), esc(it.get("title")), tone, esc(it.get("auth")),
                owner_badge(it), esc(it.get("org")), esc(it.get("perk")), note,
                attr(it.get("url")), copy_button(copy_text(it, COPY_VERB_FREEBIE, hint)), delete_button(it)))
    return "\n".join(out)


def render_routine(items) -> str:
    out = []
    for it in items or []:
        state = it.get("state") or "todo"
        cls = STATE_CLASS.get(state, "")
        memo = '<span class="memo">%s</span>' % esc(it.get("note")) if it.get("note") else ""
        own = it.get("owner") or ""
        own_cls = "j" if own == "진진" else "k"
        out.append(
            '        <li%s><span class="tm">%s</span><span class="pt"></span>%s <span class="own %s">%s</span>%s</li>'
            % (' class="%s"' % cls if cls else "", esc(it.get("time")), esc(it.get("title")), own_cls, esc(own), memo))
    return "\n".join(out)


def render_list(items, hint: str = COPY_HINT_DEFAULT) -> str:
    out = []
    for it in items or []:
        note = '<small>%s</small>' % esc(it.get("note")) if it.get("note") else ""
        out.append(
            '        <li%s><span class="ic">%s</span><div><b>%s</b>%s%s%s %s</div></li>'
            % (hide_attrs("approvals", it), esc(it.get("icon", "")), esc(it.get("title")), owner_badge(it),
               note, copy_button(copy_text(it, COPY_VERB_DEFAULT, hint)), delete_button(it)))
    return "\n".join(out)


def render_links(items) -> str:
    return "\n".join(
        '        <a href="%s">%s %s</a>' % (attr(it.get("href")), esc(it.get("icon", "")), esc(it.get("label")))
        for it in items or [])


def render(data: dict) -> str:
    g = data.get("greet") or {}
    hero = data.get("hero") or {}
    br = data.get("briefing") or {}
    jj = data.get("jinjin") or {}
    fb = data.get("freebies") or {}
    inst = data.get("install") or {}

    meta = data.get("_meta") or {}
    title_txt = "비서실 · %s" % (meta.get("date") or "")
    top_txt = hero_top_line(hero, meta)
    hint = (data.get("copy_hint") or COPY_HINT_DEFAULT).strip() or COPY_HINT_DEFAULT

    titles_block = ""
    if br.get("titles"):
        t = br["titles"]
        titles_block = (
            '      <details>\n'
            '        <summary>%s</summary>\n'
            '        <div class="inner">\n%s\n        </div>\n'
            '      </details>' % (esc(t.get("summary")),
                                 "\n".join("          <p>%s</p>" % raw(p) for p in t.get("paras") or [])))

    free_block = ""
    if fb.get("items"):
        free_block = (
            '  <!-- ── 무인증 무료응모·설문 ── -->\n'
            '  <section class="card">\n'
            '    <div class="hd"><h2>🎁 무인증 무료응모·설문</h2><span class="sub">마감 유효 '
            '<span data-count-for="free">%d</span>건</span></div>\n'
            '    <div class="bd">\n'
            '      <p class="sect-note">%s</p>\n%s\n'
            '      <button type="button" class="restore" data-sec="free" hidden></button>\n'
            '    </div>\n'
            '  </section>\n' % (len(fb["items"]), esc(fb.get("note")), render_freebies(fb, hint)))

    install_block = ""
    if inst.get("paras"):
        install_block = (
            '  <!-- ── 홈 화면 추가 ── -->\n'
            '  <section class="card">\n'
            '    <div class="bd" style="padding-top:14px">\n'
            '      <details style="margin-top:0;border-top:0;padding-top:0">\n'
            '        <summary>%s</summary>\n'
            '        <div class="inner">\n%s\n        </div>\n'
            '      </details>\n'
            '    </div>\n'
            '  </section>\n' % (esc(inst.get("summary")),
                                 "\n".join("          <p>%s</p>" % raw(p) for p in inst["paras"])))

    foot_lines = None  # 푸터는 화면에서 제거(2026-12-01 지시) — today.json 의 foot 값은 쓰지 않는다

    return """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#FBF3E4">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="비서실">
<title>__TITLE__</title>
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/icon-192.png">
<style>__CSS__
</style>
</head>
<body>
<div class="wrap">

  <header class="greet">
    <div class="date"><i class="live" aria-hidden="true"></i><span id="nowClock" title="지금 시각 · 한국시간 · 1분마다 갱신">__DATE_LINE__</span></div>
    <h1>__TITLE_H1__</h1>
    <p>__SUB__</p>
    <div class="chips">
__CHIPS__
    </div>
__TEAM__
  </header>

  <!-- ── 방 ── -->
  <div class="room">
__ROOM__
    <div class="veil"></div>
    <div class="top"><div class="who"><span class="dot"></span> __HERO_TOP__</div></div>
    <div class="bubble">
      <span class="nm">__HERO_WHO__</span>
      <span class="tx">__HERO_BUBBLE__</span>
    </div>
  </div>

  <!-- ── 지금 먼저 ── -->
  <section class="card">
    <div class="hd"><h2>🔥 지금 먼저</h2><span class="sub">놓치면 손해</span></div>
    <div class="bd">
__URGENT__
      <button type="button" class="restore" data-sec="urgent" hidden></button>
    </div>
  </section>

  <!-- ── 크리 브리핑 ── -->
  <section class="card">
    <div class="hd"><h2>☀️ 크리 아침 브리핑</h2><span class="tag k">크리</span></div>
    <div class="bd">
      <div class="grid2">
__BRIEF_CARDS__
      </div>
      <ul class="list" style="margin-top:10px">
__BRIEF_NEWS__
      </ul>
__BRIEF_TITLES__
    </div>
  </section>

  <!-- ── 진진 80선 ── -->
  <section class="card">
    <div class="hd"><h2>🌸 진진 80선 리포트</h2><span class="tag j">진진</span></div>
    <div class="bd">
      <div class="grid2">
__JJ_CARDS1__
      </div>
      <div class="grid2" style="margin-top:8px">
__JJ_CARDS2__
      </div>
__JJ_DETAILS__
    </div>
  </section>

__FREE__

  <!-- ── 정기 작업 ── -->
  <section class="card">
    <div class="hd"><h2>📋 오늘 정기 작업</h2><span class="sub">겹침 없이 한 곳에</span></div>
    <div class="bd">
      <ul class="tl">
__ROUTINE__
      </ul>
    </div>
  </section>

  <!-- ── 승인 대기 ── -->
  <section class="card">
    <div class="hd"><h2>✋ 승인만 기다리는 일</h2><span class="sub"><span data-count-for="approvals">__APPROVAL_COUNT__</span>건</span></div>
    <div class="bd">
      <ul class="list">
__APPROVALS__
      </ul>
      <button type="button" class="restore" data-sec="approvals" hidden></button>
    </div>
  </section>

  <!-- ── 바로가기 ── -->
  <section class="card">
    <div class="hd"><h2>🔗 바로가기</h2></div>
    <div class="bd">
      <div class="links">
__LINKS__
      </div>
    </div>
  </section>

__INSTALL__
</div>
<div id="bsToast" class="toast" role="status" aria-live="polite" hidden></div>
<script>
/* ⚡ 바로 지시 — 지시문을 클립보드에 담고 1.5초 '✅ 복사됨 · 피클 열기' 로 바꾼 뒤 피클 앱을 연다. */
(function () {
  "use strict";
  var FLASH_MS = 1500, LABEL = "⚡ 바로 지시", DONE = "✅ 복사됨 · 피클 열기", OPEN_MS = 120;
  function flash(btn) {
    var label = btn.getAttribute("data-label") || LABEL;
    btn.setAttribute("data-label", label);
    btn.classList.add("ok");
    btn.textContent = DONE;
    btn.disabled = true;
    window.setTimeout(function () {
      btn.classList.remove("ok");
      btn.textContent = label;
      btn.disabled = false;
    }, FLASH_MS);
  }
  function openPickle() {
    /* 앱이 있으면 피클이 열리고, 없으면 브라우저가 아무 일도 하지 않는다 — 페이지는 그대로 남는다. */
    window.setTimeout(function () {
      try { window.location.href = "pickle://chat"; } catch (e) {}
    }, OPEN_MS);
  }
  function legacyCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.setAttribute("aria-hidden", "true");
    ta.style.cssText = "position:fixed;top:0;left:-9999px;opacity:0";
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    try { ta.setSelectionRange(0, text.length); } catch (e) {}
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  function copyText(text, btn) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        function () { flash(btn); openPickle(); },
        function () { if (legacyCopy(text)) { flash(btn); openPickle(); } });
      return;
    }
    if (legacyCopy(text)) { flash(btn); openPickle(); }
  }
  document.addEventListener("click", function (ev) {
    var el = ev.target;
    var btn = el && el.closest ? el.closest(".copy") : null;
    if (!btn) return;
    ev.preventDefault();
    copyText(btn.getAttribute("data-copy") || "", btn);
  }, false);
})();
</script>
<script>
/* 🚫 제외 — 오늘 화면에서 숨기고(localStorage·날짜별), 동시에 '제외 요청' 문구를 복사해 피클 앱을 연다.
   날짜가 바뀌면 목록이 새로 시작된다. */
(function () {
  "use strict";
  var DATE = "__HIDE_DATE__", PREFIX = "bs.secretary.hidden.v1.", KEY = PREFIX + DATE;
  var TOAST_TEXT = "__EXCLUDE_TOAST__", TOAST_FAIL = "__EXCLUDE_TOAST_FAIL__", TOAST_MS = 3400, OPEN_MS = 120;
  var toastTimer = 0, hideTimer = 0;
  function toast(msg) {
    var box = document.getElementById("bsToast");
    if (!box) return;
    box.textContent = msg;
    box.hidden = false;
    window.requestAnimationFrame(function () { box.classList.add("show"); });
    if (toastTimer) window.clearTimeout(toastTimer);
    if (hideTimer) window.clearTimeout(hideTimer);
    toastTimer = window.setTimeout(function () {
      box.classList.remove("show");
      hideTimer = window.setTimeout(function () { box.hidden = true; }, 220);
    }, TOAST_MS);
  }
  function legacyCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.setAttribute("aria-hidden", "true");
    ta.style.cssText = "position:fixed;top:0;left:-9999px;opacity:0";
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    try { ta.setSelectionRange(0, text.length); } catch (e) {}
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  function copyExclude(text) {
    function done(ok) { toast(ok ? TOAST_TEXT : TOAST_FAIL); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        function () { done(true); },
        function () { done(legacyCopy(text)); });
      return;
    }
    done(legacyCopy(text));
  }
  function openPickle() {
    /* 앱이 있으면 피클이 열리고, 없으면 브라우저가 아무 일도 하지 않는다 — 페이지는 그대로 남는다. */
    window.setTimeout(function () {
      try { window.location.href = "pickle://chat"; } catch (e) {}
    }, OPEN_MS);
  }
  function indexOf(list, key) {
    for (var i = 0; i < list.length; i++) { if (list[i] === key) return i; }
    return -1;
  }
  function load() {
    try {
      var v = JSON.parse(window.localStorage.getItem(KEY) || "[]");
      return Object.prototype.toString.call(v) === "[object Array]" ? v : [];
    } catch (e) { return []; }
  }
  function save(list) {
    try { window.localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {}
  }
  function prune() {
    try {
      for (var i = window.localStorage.length - 1; i >= 0; i--) {
        var k = window.localStorage.key(i);
        if (k && k.indexOf(PREFIX) === 0 && k !== KEY) window.localStorage.removeItem(k);
      }
    } catch (e) {}
  }
  function nodes(sec) {
    var q = sec ? '[data-hide-key][data-sec="' + sec + '"]' : "[data-hide-key]";
    return Array.prototype.slice.call(document.querySelectorAll(q));
  }
  function keyOf(el) { return el.getAttribute("data-hide-key") || ""; }
  function isHidden(el) { return el.classList.contains("is-hidden"); }
  function hiddenCount(sec) {
    return nodes(sec).filter(isHidden).length;
  }
  function syncRestores() {
    var slots = document.querySelectorAll(".restore[data-sec]");
    for (var i = 0; i < slots.length; i++) {
      var n = hiddenCount(slots[i].getAttribute("data-sec"));
      if (n > 0) {
        slots[i].textContent = "숨긴 " + n + "건 다시 보기";
        slots[i].hidden = false;
      } else {
        slots[i].textContent = "";
        slots[i].hidden = true;
      }
    }
  }
  function syncCounts() {
    var cells = document.querySelectorAll("[data-count-for]");
    for (var i = 0; i < cells.length; i++) {
      var sec = cells[i].getAttribute("data-count-for");
      var unit = cells[i].getAttribute("data-count-unit") || "";
      cells[i].textContent = String(nodes(sec).length - hiddenCount(sec)) + unit;
    }
  }
  function paint() {
    var list = load();
    var all = nodes("");
    for (var i = 0; i < all.length; i++) {
      var hide = indexOf(list, keyOf(all[i])) >= 0;
      if (hide !== isHidden(all[i])) all[i].classList.toggle("is-hidden", hide);
    }
    syncRestores();
    syncCounts();
  }
  document.addEventListener("click", function (ev) {
    var el = ev.target;
    if (!el || !el.closest) return;
    var del = el.closest(".del");
    if (del) {
      ev.preventDefault();
      var host = del.closest("[data-hide-key]");
      if (!host) return;
      var key = keyOf(host);
      var list = load();
      if (indexOf(list, key) < 0) list.push(key);
      save(list);
      host.classList.add("is-hidden");
      syncRestores();
      syncCounts();
      /* 화면 숨김과 동시에 제외 요청 문구를 복사하고 피클을 연다 — 붙여넣기 한 번으로 끝난다. */
      var text = del.getAttribute("data-exclude") || "";
      if (text) { copyExclude(text); openPickle(); }
      return;
    }
    var rs = el.closest(".restore[data-sec]");
    if (rs) {
      ev.preventDefault();
      var sec = rs.getAttribute("data-sec");
      var keys = nodes(sec).map(keyOf);
      var kept = load().filter(function (k) { return indexOf(keys, k) < 0; });
      save(kept);
      paint();
    }
  }, false);
  try { prune(); } catch (e) {}
  paint();
})();
</script>
<script>
/* 🕒 맨 위 시각 — 페이지를 열 때·새로고침할 때 브라우저의 '지금 한국시간'으로 다시 그린다(1분마다).
   방 상단 바의 '방금 갱신: HH:MM' 은 자료를 만든 시각이라 이 시계와 별개다. */
(function () {
  "use strict";
  var WD = ["일", "월", "화", "수", "목", "금", "토"];
  var EN = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  var el = document.getElementById("nowClock");
  if (!el) return;
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function kst() {
    var d = new Date();
    try {
      var o = {};
      new Intl.DateTimeFormat("en-US", {
        timeZone: "Asia/Seoul", year: "numeric", month: "2-digit", day: "2-digit",
        hour: "2-digit", minute: "2-digit", hour12: false, weekday: "short"
      }).formatToParts(d).forEach(function (p) { o[p.type] = p.value; });
      return { y: +o.year, m: +o.month, d: +o.day, wd: EN.indexOf(o.weekday), h: (+o.hour) % 24, mi: +o.minute };
    } catch (e) {
      var t = new Date(d.getTime() + 9 * 3600000); /* UTC+9 고정 */
      return { y: t.getUTCFullYear(), m: t.getUTCMonth() + 1, d: t.getUTCDate(), wd: t.getUTCDay(),
               h: t.getUTCHours(), mi: t.getUTCMinutes() };
    }
  }
  function draw() {
    var p = kst(), h12 = p.h % 12;
    if (h12 === 0) h12 = 12;
    el.textContent = p.y + "년 " + p.m + "월 " + p.d + "일 " + (WD[p.wd] || "") + "요일 · " +
                     (p.h < 12 ? "오전" : "오후") + " " + h12 + ":" + pad(p.mi);
  }
  function tick() {
    draw();
    var n = new Date();
    window.setTimeout(tick, 60000 - (n.getSeconds() * 1000 + n.getMilliseconds()) + 50);
  }
  tick();
  document.addEventListener("visibilitychange", function () { if (!document.hidden) draw(); }, false);
  window.addEventListener("pageshow", draw, false);
})();
</script>
<script>
(function () {
  if (!("serviceWorker" in navigator)) return;
  window.addEventListener("load", function () {
    navigator.serviceWorker.register("sw.js").catch(function () {});
  });
})();
</script>
</body>
</html>
""".replace("__CSS__", CSS) \
   .replace("__TITLE__", attr(title_txt)) \
   .replace("__DATE_LINE__", esc(g.get("date_line"))) \
   .replace("__TITLE_H1__", raw(g.get("title"))) \
   .replace("__SUB__", esc(g.get("sub"))) \
   .replace("__CHIPS__", render_chips(g.get("chips"))) \
   .replace("__TEAM__", render_team(data)) \
   .replace("__ROOM__", ROOM_SVG) \
   .replace("__HERO_TOP__", esc(top_txt)) \
   .replace("__HERO_WHO__", esc(hero.get("who"))) \
   .replace("__HERO_BUBBLE__", raw(hero.get("bubble"))) \
   .replace("__URGENT__", render_urgent(data.get("urgent"), hint)) \
   .replace("__BRIEF_CARDS__", render_minis(br.get("cards"))) \
   .replace("__BRIEF_NEWS__", render_news(br.get("news"))) \
   .replace("__BRIEF_TITLES__", titles_block) \
   .replace("__JJ_CARDS1__", render_minis((jj.get("cards") or [])[:2])) \
   .replace("__JJ_CARDS2__", render_minis((jj.get("cards") or [])[2:4])) \
   .replace("__JJ_DETAILS__", render_details(jj.get("details"))) \
   .replace("__FREE__\n", free_block + "\n") \
   .replace("__ROUTINE__", render_routine(data.get("routine"))) \
   .replace("__APPROVAL_COUNT__", str(len(data.get("approvals") or []))) \
   .replace("__APPROVALS__", render_list(data.get("approvals"), hint)) \
   .replace("__LINKS__", render_links(data.get("links"))) \
   .replace("__INSTALL__\n", install_block + "\n") \
   .replace("__HIDE_DATE__", attr(meta.get("date") or "")) \
   .replace("__EXCLUDE_TOAST__", attr(EXCLUDE_TOAST)) \
   .replace("__EXCLUDE_TOAST_FAIL__", attr(EXCLUDE_TOAST_FAIL))


# ─────────────────────────────────────────────────────────── 실행
def seal(plain_path: str, out_path: str, password: str) -> None:
    """tools/seal_page.py 로 본문 전체를 잠근다(AES-256-GCM · PBKDF2-SHA256 600,000회)."""
    env = dict(os.environ)
    env["BS_LOCK_PASSWORD"] = password
    cmd = [sys.executable, os.path.join(ROOT, "tools", "seal_page.py"), plain_path, out_path]
    res = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    sys.stdout.write(res.stdout)
    if res.returncode != 0:
        sys.stderr.write(res.stderr)
        raise SystemExit("잠금 실패(seal_page.py 종료코드 %d)" % res.returncode)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="비서실 HTML 빌더 (today.json → 잠긴 index.html)")
    ap.add_argument("--data", default=DATA_DEFAULT, help="입력 JSON (기본 secretary/data/today.json)")
    ap.add_argument("--out", default=OUT_DEFAULT, help="잠근 결과 HTML (기본 secretary/index.html)")
    ap.add_argument("--plain", default=PLAIN_DEFAULT, help="평문 HTML 경로 (기본 .src/secretary-index.html)")
    ap.add_argument("--dry-run", action="store_true", help="잠그지 않고 평문만 렌더")
    ap.add_argument("--password", default=None, help="잠금 비밀번호 (없으면 BS_LOCK_PASSWORD 환경변수)")
    args = ap.parse_args(argv)

    with open(args.data, encoding="utf-8") as f:
        data = json.load(f)

    page = render(data)
    os.makedirs(os.path.dirname(args.plain), exist_ok=True)
    with open(args.plain, "w", encoding="utf-8", newline="") as f:
        f.write(page)
    print("평문: %s (%s bytes)" % (args.plain, format(len(page.encode('utf-8')), ",")))

    if args.dry_run:
        print("--dry-run: 잠그지 않았습니다.")
        return 0

    pw = args.password or os.environ.get("BS_LOCK_PASSWORD")
    if not pw:
        raise SystemExit("잠금 비밀번호가 없습니다. BS_LOCK_PASSWORD=... 또는 --password 로 주세요.")
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    seal(args.plain, args.out, pw)
    print("배포본: %s (%s bytes)" % (args.out, format(os.path.getsize(args.out), ",")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
