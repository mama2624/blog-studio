#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""📺 홈쇼핑 채널·편성표 수집기 (2026-12-01 신설)

작업실 `📺 홈쇼핑 채널 & 편성표` 탭이 읽는 data/homeshopping.json 을 만든다.
키·계정·유료 API 없이 **공개 페이지만** 쓴다. 2026-12-01 실측으로 아래 10곳이 실제로 수집된다.

  1) CJ온스타일   GET  display.cjonstyle.com/c/rest/tv/tvSchedule?bdDt=YYYYMMDD&broadType=live  (JSON)
  2) 롯데홈쇼핑   GET  www.lotteimall.com/main/scheduleLive.lotte                              (JSON, 라이브TV)
  3) 홈앤쇼핑     GET  www.hnsmall.com/gen/areaCacheView/gca/{cat}/{area}                      (HTML 조각)
  4) 공영쇼핑     POST www.gongyoungshop.kr/tvshopping/selectScheduleSub.do (brcStdDate)       (XML)
  5) SK스토아     GET  www.skstoa.com/tv_schedule                                              (HTML)
  6) W쇼핑        GET  www.w-shopping.co.kr/broadcast/main                                     (HTML)
  7) NS홈쇼핑     GET  mapi.nsmall.com/md/api/v1/display/media/schedule/tv/YYYYMMDD            (JSON)
  8) 현대홈쇼핑   GET  www.hmall.com/api/hf/dp/v1/main-tv-new/tv-list?brodDt=&brodPrrgPage=N    (JSON, TV·TV+·쇼라)
  9) 신세계라이브쇼핑 GET m.shinsegaetvshopping.com/broadcast/allSchedule-ajax?&fromDate=YYYY/MM/DD (JSON)
 10) GS SHOP     GET  m.gsshop.com/main/broadSchedule?mseq=W00323                            (HTML, LIVE·MY SHOP·SHOPPY)

수집하지 못한 채널(공식 링크만 안내 — 억지 데이터를 만들지 않는다)
  KT알파 쇼핑   : www.kshop.co.kr·m.kshop.co.kr 모두 403 '차단안내'(Akamai 해외/데이터센터 IP 차단)
  쇼핑엔티     : www/m.shoppingntmall.com 접속 타임아웃(해외/데이터센터 IP 차단) — 국내 IP 브라우저에서는 정상

쓰기
  python3 tools/fetch_homeshopping.py              # data/homeshopping.json
  python3 tools/fetch_homeshopping.py --dry-run    # 저장 없이 채널별 요약만
  python3 tools/fetch_homeshopping.py --out /tmp/hs.json
"""
from __future__ import annotations

import argparse
import gzip
import html as html_lib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUT = os.path.join(ROOT, "data", "homeshopping.json")
KST = timezone(timedelta(hours=9))

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
UA_MOBILE = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
             "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")

# 채널 정본 (2026-12-01 실측). liveUrl·scheduleUrl 은 실제로 200 을 확인한 주소만 넣는다.
CHANNELS = [
    {
        "id": "cj", "name": "CJ온스타일", "kind": "TV홈쇼핑", "short": "CJ",
        "liveUrl": "https://display.cjonstyle.com/p/homeTab/main?hmtabMenuId=002409&broadType=live",
        "scheduleUrl": "https://display.cjonstyle.com/p/homeTab/main?hmtabMenuId=002409",
        "embed": True, "collect": True, "verified": True,
        "note": "TV LIVE·TV+ 편성 분리 · 편성표 13일치",
    },
    {
        "id": "lotte", "name": "롯데홈쇼핑", "kind": "TV홈쇼핑", "short": "롯데",
        "liveUrl": "https://www.lotteimall.com/main/scheduleLive.lotte",
        "scheduleUrl": "https://www.lotteimall.com/main/tvschedule.lotte",
        "embed": True, "collect": True, "verified": True,
        "note": "라이브TV 기준 · 원TV·엘라이브는 공식 편성표에서",
    },
    {
        "id": "hns", "name": "홈앤쇼핑", "kind": "TV홈쇼핑", "short": "홈앤",
        "liveUrl": "https://www.hnsmall.com/display/tvhome",
        "scheduleUrl": "https://www.hnsmall.com/display/tvschedule",
        "embed": True, "collect": True, "verified": True,
        "note": "공식 편성표·TV홈 모두 200 실측",
    },
    {
        "id": "gy", "name": "공영쇼핑", "kind": "TV홈쇼핑", "short": "공영",
        "liveUrl": "https://www.gongyoungshop.kr/tvshopping/tvShoppingMain.do",
        "scheduleUrl": "https://www.gongyoungshop.kr/tvshopping/tvSchedule.do",
        "embed": True, "collect": True, "verified": True,
        "note": "TV쇼핑·공영라방(MLC) 구분",
    },
    {
        "id": "sk", "name": "SK스토아", "kind": "T커머스", "short": "SK",
        "liveUrl": "https://www.skstoa.com/tv_shopping",
        "scheduleUrl": "https://www.skstoa.com/tv_schedule",
        "embed": True, "collect": True, "verified": True,
        "note": "T커머스 · 편성표에 카테고리 표기",
    },
    {
        "id": "wsh", "name": "W쇼핑", "kind": "T커머스", "short": "W",
        "liveUrl": "https://www.w-shopping.co.kr/broadcast/onair",
        "scheduleUrl": "https://www.w-shopping.co.kr/broadcast/main",
        "embed": True, "collect": True, "verified": True,
        "note": "TV ONAIR 편성표",
    },
    {
        "id": "ns", "name": "NS홈쇼핑", "kind": "TV홈쇼핑", "short": "NS",
        "liveUrl": "https://www.nsmall.com/",
        "scheduleUrl": "https://m.nsmall.com/store/fixed/schedule",
        "embed": False, "collect": True, "verified": True,
        "note": "모바일 편성표(TV LIVE 탭) — PC 편성표는 nsmall.com",
    },
    {
        "id": "hyundai", "name": "현대홈쇼핑", "kind": "TV홈쇼핑", "short": "현대",
        "liveUrl": "https://www.hmall.com/md/dpl/brodPordPbdv",
        "scheduleUrl": "https://www.hmall.com/md/dpl/index?mainDispSeq=2&brodType=all",
        "embed": True, "collect": True, "verified": True,
        "note": "TV·TV+·쇼라 3채널 편성 자동 수집 — 편성표 API(방송상품)",
    },
    {
        "id": "shinsegae", "name": "신세계라이브쇼핑", "kind": "TV홈쇼핑", "short": "신세계",
        "liveUrl": "https://m.shinsegaetvshopping.com/cp/broadcast/main",
        "scheduleUrl": "https://m.shinsegaetvshopping.com/cp/broadcast/tvschedule",
        "embed": True, "collect": True, "verified": True,
        "note": "TV 편성 자동 수집 — 모바일 라이브 편성은 공식 편성표에서",
    },
    {
        "id": "gs", "name": "GS SHOP", "kind": "TV홈쇼핑", "short": "GS",
        "liveUrl": "https://m.gsshop.com/main/tv/tvLiveMain",
        "scheduleUrl": "https://m.gsshop.com/main/broadSchedule?mseq=W00323",
        "embed": True, "collect": True, "verified": True,
        "note": "GS SHOP LIVE·GS MY SHOP·SHOPPY 편성 자동 수집(모바일 편성표)",
    },
    {
        "id": "ktalpha", "name": "KT알파 쇼핑", "kind": "T커머스", "short": "KTα",
        "liveUrl": "https://www.kshop.co.kr/",
        "scheduleUrl": "https://www.kshop.co.kr/?gnbMenuId=G000000002",
        "embed": False, "collect": False, "verified": False,
        "note": "해외/데이터센터 IP 차단(403 '차단안내') — 국내에서는 정상, 자동 수집 불가",
    },
    {
        "id": "ntmall", "name": "쇼핑엔티", "kind": "T커머스", "short": "엔티",
        "liveUrl": "https://www.shoppingntmall.com/",
        "scheduleUrl": "https://www.shoppingntmall.com/broadcast/tvBroadcastMain",
        "embed": False, "collect": False, "verified": False,
        "note": "해외/데이터센터 IP 접속 차단(타임아웃) — 국내에서는 정상, 자동 수집 불가",
    },
]

# 카테고리 분류 사전 (상품명 키워드 → 카테고리). 앞에서부터 먼저 맞는 것.
CATEGORY_RULES = [
    ("뷰티", ["크림", "앰플", "세럼", "로션", "토너", "에센스", "스킨", "기초", "메이크업", "쿠션", "립스",
              "파운데이션", "마스크팩", "팩", "샴푸", "린스", "트리트먼트", "헤어", "염색", "퍼퓸", "향수",
              "클렌징", "선크림", "자외선", "네일", "화장품", "미백", "주름", "패치", "아이크림", "비비"]),
    ("패션", ["니트", "가디건", "자켓", "재킷", "코트", "패딩", "점퍼", "셔츠", "티셔츠", "블라우스", "팬츠",
              "바지", "스커트", "원피스", "정장", "수트", "조끼", "베스트", "후드", "맨투맨", "셋업", "세트업",
              "속옷", "브라", "팬티", "런닝", "내의", "양말", "신발", "운동화", "부츠", "슬리퍼", "샌들",
              "가방", "핸드백", "지갑", "머플러", "스카프", "장갑", "모자", "벨트", "액세서리", "주얼리", "목걸이"]),
    ("식품", ["김치", "고등어", "갈치", "오징어", "새우", "전복", "굴", "홍합", "쭈꾸미", "낙지", "장어",
              "멸치", "황태", "건어물", "어묵", "젓갈", "액젓", "참치", "연어", "미더덕", "전병", "부침", "튀김",
              "소고기", "한우", "돼지", "삼겹", "닭", "오리", "곰탕", "탕", "찌개", "국", "스프", "만두", "함박",
              "불고기", "스테이크", "떡볶이", "라면", "국수", "파스타", "떡", "빵", "과자", "커피", "주스", "음료", "생수", "쌀", "현미", "귀리", "잡곡", "견과", "김", "미역",
              "다시마", "나물", "과일", "사과", "배", "귤", "감", "딸기", "포도", "수박", "참외", "복숭아",
              "올리브유", "참기름", "간장", "고추장", "된장", "소금", "설탕", "꿀", "식초", "양념", "소스",
              "누룽지", "시리얼", "요거트", "치즈", "우유", "계란", "달걀", "두부", "콩", "햄", "소시지", "식품"]),
    ("건강", ["홍삼", "비타민", "오메가", "루테인", "유산균", "프로바이오", "콜라겐", "효소", "영양제",
              "칼슘", "마그네슘", "아연", "밀크씨슬", "코엔자임", "글루코사민", "콘드로이친", "단백질",
              "보충제", "건강", "다이어트", "체지방", "숙취", "면역", "관절", "눈영양", "비오틴", "엽산"]),
    ("생활", ["세제", "섬유유연제", "주방", "수세미", "행주", "휴지", "키친타올", "물티슈", "기저귀",
              "칫솔", "치약", "비누", "샤워", "욕실", "청소", "걸레", "밀대", "빗자루", "쓰레기", "봉투",
              "수납", "정리", "옷걸이", "이불", "베개", "침구", "매트", "커튼", "러그", "방석", "수건",
              "타월", "캔들", "방향제", "탈취", "살충", "벌레", "모기", "건전지", "전구"]),
    ("가전", ["청소기", "로봇", "공기청정", "정수기", "비데", "냉장고", "세탁기", "건조기", "에어컨",
              "선풍기", "히터", "가습", "제습", "전기요", "전기장판", "온수매트", "믹서", "블렌더", "에어프라이",
              "전자레인지", "오븐", "밥솥", "쿠커", "커피머신", "토스터", "그릴", "프라이팬", "냄비",
              "가전", "TV", "모니터", "스피커", "이어폰", "헤드폰", "충전기", "선풍", "드라이기", "고데기",
              "면도기", "마사지", "안마", "티비", "태블릿", "노트북", "휴대폰"]),
    ("여행·보험", ["보험", "여행", "투어", "호텔", "리조트", "항공", "크루즈", "렌탈", "상담전용", "상담예약"]),
    ("기타", []),
]

# 상품명에서 방송 수식어를 걷어내고 검색 키워드만 남기는 규칙 (JS 쪽과 같은 규칙을 쓴다)
NOISE_PATTERNS = [
    r"\[[^\]]{0,40}\]", r"\([^)]{0,30}\)", r"★+", r"♥+", r"♡+", r"■+", r"◆+", r"●+", r"▶+",
    r"\d{1,2}월\s*\d{1,2}일", r"\d{2,4}(?:년|FW|SS|fw|ss)", r"\d{1,2}차", r"\d+프로", r"\d+%",
    r"무료배송", r"무이자", r"방송에서만", r"방송특가", r"단독", r"최다구성", r"완벽더블", r"론칭", r"앵콜",
    r"역대급", r"최신상", r"최신", r"NEW", r"New", r"new", r"리뉴얼", r"기획", r"특가", r"세일", r"SALE",
    r"즉시할인", r"카드할인", r"앱최종", r"최종혜택가", r"추가구성", r"사은품", r"증정",
]


def now_kst() -> datetime:
    return datetime.now(KST)


def ymd(dt: datetime) -> str:
    return dt.strftime("%Y%m%d")


def fetch(url: str, *, mobile: bool = False, data: dict | None = None,
          referer: str | None = None, timeout: int = 25) -> str:
    headers = {
        "User-Agent": UA_MOBILE if mobile else UA,
        "Accept": "application/json, text/html, application/xml;q=0.9, */*;q=0.8",
        "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "close",
    }
    if referer:
        headers["Referer"] = referer
    body = None
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded; charset=UTF-8"
        headers["X-Requested-With"] = "XMLHttpRequest"
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            try:
                raw = gzip.decompress(raw)
            except OSError:
                pass
        return raw.decode("utf-8", "ignore")


def strip_tags(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html_lib.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def to_int(v) -> int:
    if v is None:
        return 0
    if isinstance(v, (int, float)):
        return int(v)
    digits = re.sub(r"[^0-9]", "", str(v))
    return int(digits) if digits else 0


def classify(text: str) -> str:
    t = text or ""
    for cat, words in CATEGORY_RULES:
        for w in words:
            if w and w in t:
                return cat
    return "기타"


def clean_keyword(name: str) -> str:
    """상품명 → 판매처 검색용 핵심 키워드 (브랜드 + 핵심 명사 위주, 최대 40자)."""
    s = name or ""
    for pat in NOISE_PATTERNS:
        s = re.sub(pat, " ", s)
    s = re.sub(r"[\[\]\(\)\{\}<>\"'`~!@#$%^&*_=+|\\/;:,\.\?]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    words = [w for w in s.split(" ") if len(w) > 1]
    if not words:
        return ""
    return " ".join(words[:6])[:40]


def hhmm_from_epoch_ms(ms: int) -> str:
    return datetime.fromtimestamp(ms / 1000, KST).strftime("%H:%M")


def norm_time(s: str) -> str:
    """'20261201020000' / '202612010200' / '02:00' → 'HH:MM'"""
    s = (s or "").strip()
    if re.fullmatch(r"\d{2}:\d{2}", s):
        return s
    m = re.search(r"(\d{2})(\d{2})(\d{2})?$", s)
    if m:
        return f"{m.group(1)}:{m.group(2)}"
    return ""


# ────────────────────────────── 1) CJ온스타일
def collect_cj(date: str) -> list[dict]:
    url = ("https://display.cjonstyle.com/c/rest/tv/tvSchedule"
           f"?bdDt={date}&isMobile=false&broadType=live&isEmployee=false")
    j = json.loads(fetch(url))
    out = []
    for pgm in (j.get("result") or {}).get("programList") or []:
        start = hhmm_from_epoch_ms(pgm.get("bdStrDtm") or 0)
        end = hhmm_from_epoch_ms(pgm.get("bdEndDtm") or 0)
        prods = []
        for it in (pgm.get("itemList") or [])[:8]:
            name = strip_tags(it.get("itemNm") or "")
            if not name:
                continue
            prods.append({"n": name, "pr": to_int(it.get("salePrice")), "u": ""})
        out.append({"s": start, "e": end, "t": strip_tags(pgm.get("pgmNm") or ""), "p": prods})
    return out


# ────────────────────────────── 2) 롯데홈쇼핑
def collect_lotte(date: str) -> list[dict]:
    url = "https://www.lotteimall.com/main/scheduleLive.lotte"
    raw = fetch(url)
    j = json.loads(raw[raw.find("{"):])
    body = j.get("body") or {}
    out = []
    for pr in (body.get("prod") or []):
        name = strip_tags(pr.get("name") or "")
        if not name:
            continue
        link = pr.get("linkInfo") or ""
        if link.startswith("/"):
            link = "https://www.lotteimall.com" + link
        prods = [{"n": name, "pr": to_int(pr.get("price_disc")),
                  "o": to_int(pr.get("price_orig")), "u": link,
                  "b": strip_tags(pr.get("brand") or "")}]
        out.append({"s": norm_time(pr.get("stime")), "e": norm_time(pr.get("etime")),
                    "t": strip_tags(pr.get("brand") or "") or name[:30], "p": prods})
    return out


# ────────────────────────────── 3) 홈앤쇼핑
HNS_AREA_FALLBACK = [("60000059", "8005369"), ("60000059", "8005370")]


def collect_hns(date: str) -> list[dict]:
    """홈앤쇼핑 편성표는 SO(areaCacheView) 조각으로 내려온다.
    페이지 HTML 안에는 area 코드가 없어서, 실제로 렌더된 조각(60000059/8005369)을
    기본값으로 쓰되 **응답의 date 속성이 오늘과 다르면 실패로 처리**한다(엉뚱한 날짜를 쓰지 않는다).
    """
    page = fetch("https://www.hnsmall.com/display/tvschedule", referer="https://www.hnsmall.com/")
    m = re.search(r'areaCacheView/gca/(\d+)/(\d+)', page) or re.search(
        r'categorycode="(\d+)"\s+areacode="(\d+)"', page)
    pairs = [(m.group(1), m.group(2))] if m else []
    pairs += [p for p in HNS_AREA_FALLBACK if p not in pairs]
    frag = ""
    for cat, area in pairs:
        try:
            cand = fetch(f"https://www.hnsmall.com/gen/areaCacheView/gca/{cat}/{area}",
                         referer="https://www.hnsmall.com/display/tvschedule")
        except Exception:
            continue
        dm = re.search(r'date="(\d{8})"', cand)
        if "scheduleWrap" in cand and (not dm or dm.group(1) == date) and "class=\"item\"" in cand:
            frag = cand
            break
    if not frag:
        raise RuntimeError("홈앤쇼핑 편성표 조각을 받지 못했습니다(area 코드 변경 추정)")
    out = []
    for block in re.findall(r'<li class="item">(.*?)</li>', frag, re.S):
        tm = re.search(r"<b>(\d{2}:\d{2})</b>\s*~\s*(\d{2}:\d{2})", block)
        if not tm:
            continue
        pgm = strip_tags(re.search(r"</span>(.*?)</p>", block, re.S).group(1)) if re.search(r"</span>(.*?)</p>", block, re.S) else ""
        tit = re.search(r'<div class="tit">(.*?)</div>', block, re.S)
        price = re.search(r"<strong>([\d,]+)</strong>", block)
        code = re.search(r"goGoods\('(\d+)'", block)
        prods = []
        if tit:
            link = f"https://www.hnsmall.com/display/goods.do?goods_code={code.group(1)}" if code else ""
            prods.append({"n": strip_tags(tit.group(1)),
                          "pr": to_int(price.group(1)) if price else 0, "u": link})
        out.append({"s": tm.group(1), "e": tm.group(2), "t": pgm, "p": prods})
    return out


# ────────────────────────────── 4) 공영쇼핑
def collect_gy(date: str) -> list[dict]:
    res = fetch("https://www.gongyoungshop.kr/tvshopping/selectScheduleSub.do",
                data={"brcStdDate": date},
                referer="https://www.gongyoungshop.kr/tvshopping/tvSchedule.do")
    # 'X-Requested-With' 를 보내면 JSON, 아니면 XML 로 온다 — 둘 다 받아 준다.
    rows = []
    if res.lstrip().startswith("{"):
        rows = (json.loads(res) or {}).get("prdList") or []
        rows = [{
            "pgm": r.get("brcPgmNm") or "", "st": r.get("brcBgnDtm") or "",
            "en": r.get("brcEndDtm") or "", "prd": r.get("prdNm") or "",
            "prc": r.get("prdPrc") or 0, "cat": r.get("prdLclsNm") or "",
            "schdg": r.get("brcPgmSchdgId") or "",
        } for r in rows]
    else:
        for blk in re.findall(r"<prdList>(.*?)</prdList>", res, re.S):
            def g(tag: str, blk=blk) -> str:
                m = re.search(rf"<{tag}>(.*?)</{tag}>", blk, re.S)
                return (m.group(1) if m else "").strip()
            rows.append({
                "pgm": html_lib.unescape(g("brcPgmNm")), "st": g("brcBgnDtm"),
                "en": g("brcEndDtm"), "prd": html_lib.unescape(g("prdNm")),
                "prc": g("prdPrc"), "cat": html_lib.unescape(g("prdLclsNm")),
                "schdg": g("brcPgmSchdgId"),
            })
    out, seen = [], {}
    for it in rows:
        key = (it["st"], it["schdg"] or it["pgm"])
        if key not in seen:
            seen[key] = {"s": norm_time(it["st"]), "e": norm_time(it["en"]),
                         "t": it["pgm"], "p": []}
            if it.get("cat"):
                seen[key]["_src_cat"] = it["cat"]
            out.append(seen[key])
        if it["prd"]:
            seen[key]["p"].append({"n": it["prd"], "pr": to_int(it["prc"]), "u": ""})
    for o in out:
        o["p"] = o["p"][:8]
    return out


# ────────────────────────────── 5) SK스토아
def collect_sk(date: str) -> list[dict]:
    page = fetch("https://www.skstoa.com/tv_schedule")
    out = []
    # 상품 1건 = <div class="list ga-prd"> … <input p-name=…> … &lt;article&gt;&lt;div class="timebox"&gt; …
    for chunk in re.split(r'<div class="list ga-prd"', page)[1:]:
        tm = re.search(r'class="timebox">\s*(\d{2}:\d{2})\s*~\s*(\d{2}:\d{2})', chunk)
        name = re.search(r'p-name="([^"]*)"', chunk)
        if not tm or not name:
            continue
        price = re.search(r'p-price="([^"]*)"', chunk)
        cat = re.search(r'p-category="([^"]*)"', chunk)
        brand = re.search(r'p-brand="([^"]*)"', chunk)
        prods = [{"n": html_lib.unescape(name.group(1)),
                  "pr": to_int(price.group(1)) if price else 0,
                  "b": html_lib.unescape(brand.group(1)) if brand else "",
                  "u": ""}]
        rec = {"s": tm.group(1), "e": tm.group(2),
               "t": (html_lib.unescape(brand.group(1)) if brand else prods[0]["n"][:30]),
               "p": prods}
        if cat:
            rec["_src_cat"] = html_lib.unescape(cat.group(1)).split("^")[0]
        out.append(rec)
    return out


# ────────────────────────────── 6) W쇼핑
def collect_wsh(date: str) -> list[dict]:
    page = fetch("https://www.w-shopping.co.kr/broadcast/main")
    out = []
    parts = re.split(r'<p class="time">\s*(\d{2}:\d{2})\s*~\s*(\d{2}:\d{2})', page)
    # parts: [머리, s1, e1, 조각1, s2, e2, 조각2, ...]
    for i in range(1, len(parts) - 2, 3):
        s, e, chunk = parts[i], parts[i + 1], parts[i + 2]
        names = re.findall(r'<div class="item_name">\s*(?:<a[^>]*>)?(.*?)</div>', chunk, re.S)
        prices = re.findall(r'<div class="item_price">(.*?)</div>', chunk, re.S)
        links = re.findall(r'href="(https://www\.w-shopping\.co\.kr/display/goods/\d+)"|goUrl\(&#39;(/display/goods/\d+)&#39;\)', chunk)
        prods = []
        for idx, raw in enumerate(names[:8]):
            name = strip_tags(raw)
            if not name or len(name) < 3:
                continue
            ems = re.findall(r"<em>([\d,]+)</em>", prices[idx]) if idx < len(prices) else []
            final = to_int(ems[-1]) if ems else 0
            orig = to_int(ems[0]) if len(ems) > 1 else 0
            url = ""
            if idx < len(links):
                url = links[idx][0] or links[idx][1]
                if url.startswith("/"):
                    url = "https://www.w-shopping.co.kr" + url
            prods.append({"n": name, "pr": final, "o": orig, "u": url})
        if not prods:
            continue
        out.append({"s": s, "e": e, "t": prods[0]["n"][:40], "p": prods})
    return out


# ────────────────────────────── 7) NS홈쇼핑
def collect_ns(date: str) -> list[dict]:
    url = ("https://mapi.nsmall.com/md/api/v1/display/media/schedule/tv/"
           f"{date}?formDate={date}&cnnlCd=TV")
    j = json.loads(fetch(url, mobile=True))
    rows = ((j.get("data") or {}).get("resultData") or {}).get("totalOrgan") or []
    out = []
    for r in rows:
        gd = r.get("goods") or {}
        name = strip_tags(gd.get("productNm") or "")
        prods = []
        if name:
            prods.append({"n": name, "pr": to_int(gd.get("salePrice")),
                          "u": ""})
        out.append({"s": norm_time(r.get("startDtm")), "e": norm_time(r.get("endDtm")),
                    "t": strip_tags(r.get("pgmNm") or ""), "p": prods})
    return out


# ────────────────────────────── 8) 현대홈쇼핑
# 편성표 페이지(/md/dpl/index?mainDispSeq=2&brodType=all)가 부르는 공개 JSON API.
# tv-list 는 편성을 페이지로 나눠 주고, 마지막 페이지를 넘기면 전체 목록을 다시 준다 → 새 항목이 없으면 멈춘다.
HYUNDAI_CH = {"etv": "TV", "dtv": "TV+", "mtv": "쇼라", "mlive": "쇼라"}


def collect_hyundai(date: str) -> list[dict]:
    base = "https://www.hmall.com/api/hf/dp/v1/main-tv-new/tv-list"
    referer = "https://www.hmall.com/md/dpl/index?mainDispSeq=2&brodType=all"
    rows, seen = [], set()
    for page in range(1, 13):
        j = json.loads(fetch(f"{base}?brodDt={date}&brodPrrgPage={page}", referer=referer))
        items = (j.get("respData") or {}).get("broadItemList") or []
        fresh = 0
        for it in items:
            key = (it.get("brodStrtDtmParam"), it.get("brodEndDtmParam"),
                   it.get("brodChnlNm"), it.get("slitmCd"))
            if key in seen:
                continue
            seen.add(key)
            rows.append(it)
            fresh += 1
        if not fresh:
            break
    out, index = [], {}
    for it in rows:
        name = strip_tags(it.get("slitmNm") or "")
        s = norm_time(it.get("brodStrtDtmParam") or "")
        if not name or not s:
            continue
        e = norm_time(it.get("brodEndDtmParam") or "")
        ch = HYUNDAI_CH.get(it.get("brodChnlNm") or "", "")
        key = (s, e, ch)
        if key not in index:
            brand = strip_tags(it.get("brndNm") or "")
            index[key] = {"s": s, "e": e,
                          "t": ((ch + " · ") if ch else "") + (brand or name[:30]),
                          "p": []}
            out.append(index[key])
        index[key]["p"].append({"n": name, "pr": to_int(it.get("sellPrc")),
                                "b": strip_tags(it.get("brndNm") or ""), "u": ""})
    for o in out:
        o["p"] = o["p"][:8]
    return out


# ────────────────────────────── 9) 신세계라이브쇼핑
# 모바일 편성표가 AJAX 로 부르는 공개 JSON (TV 편성). 모바일 라이브는 별도 목록이라 다루지 않는다.
def collect_shinsegae(date: str) -> list[dict]:
    d = f"{date[:4]}/{date[4:6]}/{date[6:]}"
    url = f"https://m.shinsegaetvshopping.com/broadcast/allSchedule-ajax?&fromDate={d}"
    j = json.loads(fetch(url, mobile=True,
                         referer="https://m.shinsegaetvshopping.com/cp/broadcast/tvschedule"))
    out = []
    for pgm in j.get("scheduleList") or []:
        s = norm_time(pgm.get("bdBtime") or "")
        if not s:
            continue
        e = norm_time(pgm.get("bdEtime") or "")
        prods = []
        for g in (pgm.get("broadcastGoodsList") or [])[:8]:
            name = strip_tags(g.get("goodsName") or "")
            if not name:
                continue
            prods.append({"n": name, "pr": to_int(g.get("salePrice")),
                          "b": strip_tags(g.get("brandName") or ""), "u": ""})
        if not prods:
            continue
        out.append({"s": s, "e": e,
                    "t": strip_tags(pgm.get("progName") or "") or prods[0]["n"][:30],
                    "p": prods})
    return out


# ────────────────────────────── 10) GS SHOP
# 모바일 편성표는 오늘 편성을 서버에서 그려서 준다(www.gsshop.com 은 403 이지만 m.gsshop.com 은 200).
def collect_gs(date: str) -> list[dict]:
    page = fetch("https://m.gsshop.com/main/broadSchedule?mseq=W00323", mobile=True,
                 referer="https://m.gsshop.com/")
    out = []
    for block in re.split(r"<div class='prd-group-wrap'", page)[1:]:
        st = re.search(r'data-broadStartDate="(\d{14})"', block)
        if not st:
            continue
        en = re.search(r'data-broadEndDate="(\d{14})"', block)
        badge = re.search(r'<i class="ics-(?:gsshop_live|myshop|shoppy_live)">([^<]*)</i>', block)
        ch = strip_tags(badge.group(1)) if badge else ""
        prods = []
        for art in re.findall(r'<article class="prd-item card prime[^"]*"(.*?)</article>', block, re.S):
            nm = re.search(r'<span class="prd-name">(.*?)</span>', art, re.S)
            name = strip_tags(nm.group(1)) if nm else ""
            if not name:
                continue
            price = re.search(r'<span class="set-price">.*?<strong>([\d,]+)</strong>', art, re.S)
            brand = re.search(r'<em class="brand-name">(.*?)</em>', art, re.S)
            code = re.search(r'href="/prd/prd\.gs\?prdid=(\d+)', art)
            prods.append({"n": name,
                          "pr": to_int(price.group(1)) if price else 0,
                          "b": strip_tags(brand.group(1)) if brand else "",
                          "u": ("https://m.gsshop.com/prd/prd.gs?prdid=" + code.group(1)) if code else ""})
        if not prods:
            continue
        out.append({"s": norm_time(st.group(1)),
                    "e": norm_time(en.group(1)) if en else "",
                    "t": ch or prods[0]["n"][:30], "p": prods[:8]})
    return out


COLLECTORS = {
    "cj": collect_cj,
    "lotte": collect_lotte,
    "hns": collect_hns,
    "gy": collect_gy,
    "sk": collect_sk,
    "wsh": collect_wsh,
    "ns": collect_ns,
    "hyundai": collect_hyundai,
    "shinsegae": collect_shinsegae,
    "gs": collect_gs,
}


def build(out_path: str, dry: bool = False) -> dict:
    today = now_kst()
    date = ymd(today)
    programs, sources = [], []

    for ch in CHANNELS:
        fn = COLLECTORS.get(ch["id"])
        if not fn:
            continue
        t0 = time.time()
        try:
            rows = fn(date)
            ms = int((time.time() - t0) * 1000)
            n_prod = sum(len(r.get("p") or []) for r in rows)
            programs.extend(normalize(ch, rows))
            sources.append({"c": ch["id"], "ok": True, "programs": len(rows),
                            "products": n_prod, "ms": ms, "note": ""})
            print(f"  OK   {ch['name']:<12} 편성 {len(rows):>2}건 · 상품 {n_prod:>3}개 ({ms}ms)", file=sys.stderr)
        except Exception as e:  # 수집 실패는 그 채널만 링크 안내로 떨어뜨린다
            ms = int((time.time() - t0) * 1000)
            msg = f"{type(e).__name__}: {e}"[:160]
            sources.append({"c": ch["id"], "ok": False, "programs": 0, "products": 0,
                            "ms": ms, "note": msg})
            print(f"  FAIL {ch['name']:<12} {msg}", file=sys.stderr)

    programs.sort(key=lambda p: (p["s"], p["c"]))
    payload = {
        "generatedAt": today.isoformat(timespec="seconds"),
        "date": today.strftime("%Y-%m-%d"),
        "dateYmd": date,
        "channels": [{k: v for k, v in ch.items()} for ch in CHANNELS],
        "programs": programs,
        "sources": sources,
        "stats": {
            "channels": len(CHANNELS),
            "collected": sum(1 for s in sources if s["ok"]),
            "programs": len(programs),
            "products": sum(len(p.get("p") or []) for p in programs),
            "categories": sorted({p["cat"] for p in programs}),
        },
    }
    if not dry:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
        print(f"저장: {out_path} ({os.path.getsize(out_path):,} bytes)", file=sys.stderr)
    return payload


def normalize(ch: dict, rows: list[dict]) -> list[dict]:
    """채널별 원본 행 → 공통 스키마. 상품·프로그램 카테고리를 여기서 한 번만 정한다."""
    out = []
    for r in rows:
        prods = []
        for p in (r.get("p") or [])[:8]:
            name = re.sub(r"\s+", " ", p.get("n") or "").strip()[:110]
            if not name:
                continue
            prods.append({
                "n": name,
                "pr": int(p.get("pr") or 0),
                "o": int(p.get("o") or 0),
                "b": (p.get("b") or "")[:24],
                "u": p.get("u") or "",
                "cat": classify(name),
                "k": clean_keyword(name),
            })
        if not prods:
            continue
        src_cat = r.get("_src_cat") or ""
        cat = classify(src_cat) if src_cat else ""
        if not cat or cat == "기타":
            tally = {}
            for p in prods:
                tally[p["cat"]] = tally.get(p["cat"], 0) + 1
            cat = max(tally.items(), key=lambda kv: kv[1])[0] if tally else "기타"
        out.append({
            "c": ch["id"], "s": r.get("s") or "", "e": r.get("e") or "",
            "t": (r.get("t") or prods[0]["n"])[:60], "cat": cat, "p": prods,
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="홈쇼핑 채널·편성표 수집")
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    print(f"📺 홈쇼핑 편성표 수집 — {now_kst().strftime('%Y-%m-%d %H:%M KST')}", file=sys.stderr)
    payload = build(args.out, dry=args.dry_run)
    st = payload["stats"]
    print(f"완료: 채널 {st['collected']}/{st['channels']} · 편성 {st['programs']}건 · "
          f"상품 {st['products']}개 · {int(time.time() - t0)}s", file=sys.stderr)
    if args.dry_run:
        print(json.dumps({"stats": st, "sources": payload["sources"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
