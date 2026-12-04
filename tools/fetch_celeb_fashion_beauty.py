#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""골드퀸(1sub.gold-queen.com) 연예인 공항패션·행사룩·뷰티·대중반응 무료 수집기 (v1.0.0)

지연님 골드퀸 블로그(1sub.gold-queen.com)가 바로 글감으로 쓸 수 있도록
연예인 출·입국 공항패션 / 제작발표회·시사회·포토콜 행사룩 / 셀럽 화장품·피부관리 /
대중 반응 4가지 카테고리의 최근 기사를 모아 data/celeb-fashion-beauty.json 을 만든다.
GitHub Actions(.github/workflows/celeb-fashion-beauty.yml)가 하루 4번 실행하고,
바뀐 내용이 있을 때만 자동 커밋한다.

소스 (2026-12-05 실측으로 살아 있는 것만, 전부 무료·공개)
  1. 구글 뉴스 RSS 검색   https://news.google.com/rss/search?q=...   (물량·최신성 담당)
  2. 빙 뉴스 RSS 검색     https://www.bing.com/news/search?...&format=rss (요약문·원문 링크 담당)
  3. 연예·패션·뷰티 매체 RSS — slist(연예), 연합뉴스 연예, 보그, 얼루어, 마리끌레르,
     한국섬유신문(패션산업), 뷰티경제, 탑스타뉴스
  유료 API 키는 쓰지 않는다.

만드는 것
  - categories: 공항패션 / 행사룩 / 뷰티·화장품 / 대중반응 4묶음, 각 최신 15건
  - items: 4묶음을 최신순으로 편 목록(화면에서 한 줄씩 쓰기 좋게)
  - 기사 1건 = 제목, 출처, 발행시각(KST), 링크, 요약, 카테고리, 수집경로
  - sources: 소스별 성공/실패 (하나가 죽어도 나머지로 계속 진행)

쓰기
  python3 tools/fetch_celeb_fashion_beauty.py                 # data/celeb-fashion-beauty.json 저장
  python3 tools/fetch_celeb_fashion_beauty.py --dry-run       # 저장 없이 결과만 확인
  python3 tools/fetch_celeb_fashion_beauty.py --out /tmp/x.json
  python3 tools/fetch_celeb_fashion_beauty.py --hours 24 --per-category 10
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import html as H
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUT = os.path.join(ROOT, "data", "celeb-fashion-beauty.json")

KST = timezone(timedelta(hours=9))
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# 카테고리
# ---------------------------------------------------------------------------
CATEGORIES = [
    {"id": "airport", "name": "공항패션", "emoji": "✈️",
     "desc": "연예인 출국·입국 공항패션"},
    {"id": "event", "name": "행사룩", "emoji": "🎬",
     "desc": "제작발표회·시사회·포토콜·패션 행사 룩"},
    {"id": "beauty", "name": "뷰티·화장품", "emoji": "💄",
     "desc": "셀럽 화장품·메이크업·스킨케어·피부관리 아이템"},
    {"id": "reaction", "name": "대중반응", "emoji": "🔥",
     "desc": "셀럽 스타일·뷰티 화제, 커뮤니티·SNS 반응"},
]
CAT_BY_ID = {c["id"]: c for c in CATEGORIES}

# 구글 뉴스 / 빙 뉴스에 던질 검색어 (카테고리별)
QUERIES = {
    "airport": [
        "공항패션",
        "연예인 출국 공항패션",
        "연예인 입국 공항",
        "아이돌 공항패션",
        "공항 스타일 패션",
    ],
    "event": [
        "제작발표회 패션",
        "시사회 포토콜",
        "레드카펫 드레스",
        "행사 참석 스타 패션",
        "포토월 스타 룩",
        "시사회 룩",
        "시상식 드레스",
        "제작발표회 의상",
        "레드카펫 패션",
    ],
    "beauty": [
        "연예인 화장품",
        "셀럽 메이크업",
        "연예인 피부관리",
        "스타 스킨케어 아이템",
        "연예인 애정 화장품",
        "아이돌 메이크업",
        "셀럽 뷰티 화보",
    ],
    "reaction": [
        "연예인 패션 화제",
        "스타 스타일 반응",
        "연예인 뷰티 화제",
        "스타 룩 갑론을박",
        "패션 화제",
        "스타일 논란",
        "연예인 옷 화제",
        "뷰티 아이템 화제",
        "명품 착장",
        "의상 논란",
        "스타일 비교",
    ],
}

# 연예·패션·뷰티 매체 RSS — 검색어 없이도 최신 기사가 들어온다.
FEEDS = [
    {"id": "slist", "name": "싱글리스트(연예)", "category": None,
     "url": "https://www.slist.kr/rss/allArticle.xml"},
    {"id": "yna", "name": "연합뉴스 연예", "category": None,
     "url": "https://www.yna.co.kr/rss/entertainment.xml"},
    {"id": "vogue", "name": "보그 코리아", "category": None,
     "url": "https://www.vogue.co.kr/feed/"},
    {"id": "allure", "name": "얼루어 코리아", "category": "beauty",
     "url": "https://www.allurekorea.com/feed/"},
    {"id": "marieclaire", "name": "마리끌레르 코리아", "category": None,
     "url": "https://www.marieclairekorea.com/feed/"},
    {"id": "ktnews", "name": "한국섬유신문", "category": None,
     "url": "https://www.ktnews.com/rss/allArticle.xml"},
    {"id": "thebk", "name": "뷰티경제", "category": "beauty",
     "url": "https://www.thebk.co.kr/rss/allArticle.xml"},
    {"id": "topstarnews", "name": "탑스타뉴스", "category": None,
     "url": "https://www.topstarnews.net/rss/allArticle.xml"},
    {"id": "ize", "name": "아이즈(ize)", "category": None,
     "url": "https://www.ize.co.kr/rss/allArticle.xml"},
]

# ---------------------------------------------------------------------------
# 카테고리 판정 사전 (제목 + 요약 기준)
#   위에서부터 점수를 더하고, 가장 높은 카테고리로 보낸다.
# ---------------------------------------------------------------------------
# 강한 근거(그 카테고리라고 말할 수 있는 낱말) / 약한 근거(곁들임)
STRONG = {
    "airport": [
        r"공항\s*패션|공항\s*룩|공항\s*스타일",
        r"출국|입국|출국길|입국길|공항에\s*모습|공항\s*도착",
    ],
    "event": [
        r"포토콜|포토월",
        r"제작발표회|시사회|레드\s*카펫|레드카펫",
        r"시상식|쇼케이스|팬미팅|프리미어|무대\s*인사",
    ],
    "beauty": [
        r"화장품|코스메틱|뷰티",
        r"메이크업|스킨케어|피부관리|피부\s*미용|스킨\s*케어",
        r"립스틱|립\s*밤|쿠션|파운데이션|아이\s*섀도|블러셔|세럼|앰플|에센스|향수|네일",
    ],
    "reaction": [
        r"화제|난리|반응|댓글|갑론을박|논란|설전|이슈",
        r"커뮤니티|SNS|인스타|인스타그램|실검|밈",
        r"누리꾼|네티즌",
    ],
}
WEAK = {
    "airport": [r"공항"],
    "event": [
        r"패션쇼|컬렉션|런웨이|프리폴|쿠튀르|브랜드\s*행사",
        r"행사|파티|갤러리",
        r"니트|코트|패딩|원피스|드레스|슈트|정장|셔츠|가방|하이힐|스니커즈|부츠|청바지|데님|트렌치",
    ],
    "beauty": [r"피부|동안|헤어\s*스타일|염색|펌|왁싱|각질|모공"],
    "reaction": [r"화제성|관심\s*집중|눈길|설왕설래|말\s*많"],
}
STRONG = {k: [re.compile(p, re.I) for p in v] for k, v in STRONG.items()}
WEAK = {k: [re.compile(p, re.I) for p in v] for k, v in WEAK.items()}

# 골드퀸은 소비자(구독자) 중심 블로그라, 스타일·뷰티와 무관한 소식은 재료로 쓰지 않는다.
STYLE_TOKEN = re.compile(
    r"패션|스타일|룩|옷|의상|착장|드레스|슈트|코트|패딩|니트|원피스|가방|신발|액세서리|주얼리|"
    r"메이크업|화장|화장품|뷰티|스킨|피부|헤어|모발|네일|향수|립|미모|각선미|몸매|공항|"
    r"포토월|레드\s*카펫|런웨이|컬렉션|화보", re.I)

# 재료로 쓰면 안 되는 기사(산업·증시·정치·사건·먹거리)
NOISE = re.compile(
    r"주가|시총|코스피|코스닥|증권|공모가|수출\s*실적|영업이익|매출\s*[0-9]|분기\s*실적|"
    r"국회|선거|의원|정부\s*정책|장관|청문회|검찰|경찰|구속|재판|선고|소송|변호사|"
    r"사망|부고|화재|추락|음주\s*운전|마약|성범죄|폭행|사기\s*혐의|"
    r"디저트|카페|레스토랑|맛집|메뉴\s*출시|와인|위스키|요리\s*경연|"
    r"MOU|업무\s*협약|공동\s*기획|채용|인사\s*발표|"
    r"중계권|노미네이트|작품상|감독상|여우주연상|남우주연상|후보에\s*올|"
    r"예능\s*시장|시청률|방송\s*관계자|프로그램\s*론칭|제품군\s*확대|입점|유통\s*계약|수주|"
    r"판매량|점유율|훈장|포상|무역의\s*날|장학|기부|후원\s*사업|"
    r"10위권|순위\s*진입|겨울\s*컬렉션|시즌\s*컬렉션|컬렉션\s*(출시|공개)|"
    r"나눔|사회\s*공헌|봉사\s*활동|공식\s*론칭|브랜드\s*론칭|론칭\s*기념|"
    r"한정\s*컬렉션|전국\s*[0-9]+개\s*매장|매장\s*오픈", re.I)

# 외국어 매체를 기계번역한 기사는 한국 블로그 재료로 쓰지 않는다
PRESS_DROP = re.compile(r"vietnam\.vn|vietnamnet|thanhnien|네이트\s*판|디시|더쿠|뽐뿌|클리앙|오늘의유머", re.I)

# 커뮤니티 게시판 글(잡담·짤·ㅇㅎ)은 기사 재료로 쓰지 않는다
COMMUNITY_JUNK = re.compile(
    r"^\s*\[(잡담|유머|짤|움짤|질문|투표|인증|댓글\s*모음)\]|"
    r"ㄷㄷ|ㅇㅎ|ㅋㅋ|ㅎㅎ|ㅠㅠ|디시|더쿠|네이트\s*판|팬카페\s*글", re.I)


# 제목에 남는 꼬리표 정리
JUNK_TITLE = re.compile(r"\s*[\-–|]\s*(?:\[?(?:포토|사진|영상|종합|단독|속보)\]?\s*)?$")
TITLE_PRESS_SUFFIX = re.compile(r"\s+[-–|]\s+[^-–|]{1,20}$")   # 구글뉴스 "제목 - 매체명"

SPAM_WORDS = re.compile(r"^(test|테스트|샘플)$", re.I)


# ---------------------------------------------------------------------------
# 수집 도구
# ---------------------------------------------------------------------------
def http_get(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "application/rss+xml, application/xml, text/html, application/json;q=0.9, */*;q=0.8",
        "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
        "Cache-Control": "no-cache",
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
    best, best_bad = None, None
    for enc in ("utf-8", "euc-kr", "cp949"):
        try:
            text = raw.decode(enc)
        except UnicodeDecodeError:
            continue
        bad = text[:20000].count("\ufffd")
        if best is None or bad < best_bad:
            best, best_bad = text, bad
        if bad == 0:
            break
    return best if best is not None else raw.decode("utf-8", "replace")


def clean(text: str) -> str:
    text = H.unescape(text or "")
    text = re.sub(r"<!\[CDATA\[|\]\]>", "", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&nbsp;", " ", text)
    return re.sub(r"\s+", " ", text).strip()


BYLINE = [
    re.compile(r"^\s*[\|｜]\s*[^\|｜]{0,40}[\|｜]\s*"),
    re.compile(r"^\([^)]{0,40}\)\s*[가-힣]{2,5}\s*(특파원|기자)\s*=?\s*"),
    re.compile(r"^\[[^\]]{0,30}\]\s*[가-힣]{2,5}\s*기자\s*=?\s*"),
    re.compile(r"^[가-힣]{2,5}\s*기자\s*=\s*"),
    re.compile(r"^[가-힣]{2,5}\s*(특파원|기자)\s*$"),
]


def strip_byline(text: str) -> str:
    """요약 앞에 붙은 '| 서울=한스경제 박정현 기자 |' 같은 머리표를 떼어낸다."""
    for _ in range(3):
        before = text
        for pat in BYLINE:
            text = pat.sub("", text, count=1).strip()
        if text == before:
            break
    return text


def clip(text: str, n: int) -> str:
    text = strip_byline(clean(text))
    if len(text) <= n:
        return text
    cut = text[:n]
    # 문장이 끊기면 마지막 마침표 뒤로 자른다.
    for mark in ("다.", "요.", "음.", ".", "!", "?"):
        i = cut.rfind(mark)
        if i >= n * 0.5:
            return cut[:i + len(mark)].strip()
    return cut.rstrip() + "…"


def tidy_title(title: str) -> str:
    """제목에 붙은 사이트 꼬리표(- YouTube, > 사이트명)를 떼어낸다."""
    t = clean(title)
    t = re.sub(r"\s*[-–|]\s*YouTube(\s*shorts)?\s*$", "", t, flags=re.I)
    t = re.sub(r"\s*>\s*[^>]{0,40}$", "", t)
    t = JUNK_TITLE.sub("", t)
    return t.strip()


def norm_key(text: str) -> str:
    """중복 판정용 — 공백·따옴표·문장부호·대괄호 꼬리표 제거."""
    text = re.sub(r"^\[[^\]]{1,12}\]\s*", "", text or "")   # 맨 앞 [포토] 같은 꼬리표
    text = re.sub(r"\[[^\]]{1,12}\]", "", text)
    return re.sub(r"[\s'\"“”‘’\[\](){}<>·,.…\-—–:;!?~^#@%&*+=/\\|]", "", text).lower()


def norm_url(url: str) -> str:
    url = H.unescape(url or "").strip()
    url = re.sub(r"[?&](utm_[^&]+|oc|hl|gl|ceid)=[^&]*", "", url)
    return url.rstrip("/")


def parse_date(text: str) -> datetime | None:
    text = clean(text)
    if not text:
        return None
    # RSS 표준(RFC 822)
    try:
        dt = parsedate_to_datetime(text)
        if dt:
            return dt.astimezone(KST)
    except Exception:
        pass
    # 2026-12-04 19:12:43 / 2026-12-04T19:12:43+09:00 / 2026.12.04
    m = re.search(r"(20\d{2})[.\-/](\d{1,2})[.\-/](\d{1,2})(?:[ T](\d{1,2}):(\d{2})(?::(\d{2}))?)?", text)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        hh = int(m.group(4) or 0)
        mi = int(m.group(5) or 0)
        ss = int(m.group(6) or 0)
        try:
            return datetime(y, mo, d, hh, mi, ss, tzinfo=KST)
        except ValueError:
            return None
    return None


def rss_blocks(xml: str):
    """RSS 2.0 <item> / Atom <entry> 둘 다."""
    blocks = re.findall(r"<item[^>]*>(.*?)</item>", xml, re.S)
    if not blocks:
        blocks = re.findall(r"<entry[^>]*>(.*?)</entry>", xml, re.S)
    return blocks


def rss_tag(block: str, *names: str) -> str:
    for name in names:
        n = re.escape(name)
        m = re.search(r"<%s(?:\s[^>]*)?>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</%s>" % (n, n), block, re.S)
        if m:
            val = clean(m.group(1))
            if val:
                return val
    return ""


def rss_link(block: str) -> str:
    m = re.search(r"<link(?:\s[^>]*)?>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</link>", block, re.S)
    if m and m.group(1).strip():
        return m.group(1).strip()
    m = re.search(r"<link[^>]+href=\"([^\"]+)\"", block)
    return m.group(1).strip() if m else ""


# ---------------------------------------------------------------------------
# 소스별 수집
# ---------------------------------------------------------------------------
def google_news(query: str, hours: int) -> list[dict]:
    """구글 뉴스 RSS 검색 — 물량·최신성 담당(원문 링크는 구글 경유)."""
    q = urllib.parse.quote(f"{query} when:{max(1, min(hours // 24 + 1, 7))}d")
    url = f"https://news.google.com/rss/search?q={q}&hl=ko&gl=KR&ceid=KR:ko"
    xml = http_get(url)
    out = []
    for block in rss_blocks(xml):
        title = rss_tag(block, "title")
        link = rss_link(block)
        if not title_ok(title) or not link:
            continue
        press = rss_tag(block, "source")
        if not press:
            m = TITLE_PRESS_SUFFIX.search(title)
            if m:
                press = m.group(0).strip(" -–|")
                title = title[:m.start()].strip()
        else:
            # 구글뉴스 제목 뒤에 붙는 " - 매체명" 제거
            suffix = f" - {press}"
            if title.endswith(suffix):
                title = title[: -len(suffix)].strip()
        title = tidy_title(title)
        out.append({
            "title": title, "link": link, "press": press,
            "published": parse_date(rss_tag(block, "pubDate")),
            "summary": "",   # 구글뉴스 RSS 요약은 링크·매체명뿐이라 빈칸으로 둔다
            "via": "구글뉴스",
        })
    return out


def bing_news(query: str, hours: int) -> list[dict]:
    """빙 뉴스 RSS 검색 — 요약문과 원문 링크를 준다."""
    q = urllib.parse.quote(query)
    url = ("https://www.bing.com/news/search?q=" + q +
           "&format=rss&setlang=ko&cc=KR&mkt=ko-KR")
    xml = http_get(url)
    out = []
    for block in rss_blocks(xml):
        title = rss_tag(block, "title")
        link = rss_link(block)
        if not title_ok(title) or not link:
            continue
        link = unwrap_bing(link)
        press = rss_tag(block, "News:Source")
        if not press:
            m = TITLE_PRESS_SUFFIX.search(title)
            if m:
                press = m.group(0).strip(" -–|")
                title = title[:m.start()].strip()
        title = tidy_title(title)
        out.append({
            "title": title, "link": link, "press": press,
            "published": parse_date(rss_tag(block, "pubDate")),
            "summary": clip(rss_tag(block, "description"), 220),
            "via": "빙뉴스",
        })
    return out


def unwrap_bing(link: str) -> str:
    m = re.search(r"[?&]url=([^&]+)", link)
    if m:
        real = urllib.parse.unquote(m.group(1))
        if real.startswith("http"):
            return real
    return link


def press_ok(press: str) -> bool:
    return not PRESS_DROP.search(press or "")


def from_feed(feed: dict, hours: int) -> list[dict]:
    xml = http_get(feed["url"])
    out = []
    for block in rss_blocks(xml):
        title = rss_tag(block, "title")
        link = rss_link(block)
        if not title_ok(title) or not link:
            continue
        summary = rss_tag(block, "description", "summary", "content:encoded", "content")
        title = tidy_title(title)
        out.append({
            "title": title, "link": link,
            "press": feed["name"],
            "published": parse_date(rss_tag(block, "pubDate", "dc:date", "updated", "published")),
            "summary": clip(summary, 220),
            "via": feed["name"],
            "feed_category": feed.get("category"),
        })
    return out


def title_ok(title: str) -> bool:
    title = clean(title)
    if len(title) < 6:
        return False
    return not SPAM_WORDS.match(title)


# ---------------------------------------------------------------------------
# 분류·정리
# ---------------------------------------------------------------------------
def classify(title: str, summary: str, hint: str | None = None) -> tuple[str | None, list[str]]:
    """제목·요약으로 카테고리를 정한다. hint 는 검색어가 알려준 카테고리.

    - 제목에 강한 근거가 있는 기사를 우선한다. (사진 취재 기사는 제목에 다 적혀 있다)
    - 요약에만 근거가 있는 기사는 '뷰티·화장품'까지만 인정한다. (본문에 제품 이름이 나오는 경우)
    - 강한 근거가 하나도 없으면 None — '연예'라는 이유만으로 아무 기사나 넣지 않는다.
    """
    t = title or ""
    sm = summary or ""
    text = f"{t} {sm}"
    if NOISE.search(text) or COMMUNITY_JUNK.search(t):
        return None, []
    if not STYLE_TOKEN.search(text):      # 스타일·뷰티 이야기가 아니면 재료가 아니다
        return None, []

    order = list(CAT_BY_ID)
    scores = {cid: 0 for cid in order}
    strong_title = {cid: False for cid in order}
    strong_any = {cid: 0 for cid in order}
    hits: list[str] = []

    for cid in order:
        for pat in STRONG[cid]:
            word = pat.pattern.split("|")[0].replace("\\s*", " ")
            if pat.search(t):
                scores[cid] += 4
                strong_title[cid] = True
                strong_any[cid] += 1
                hits.append(word)
            elif pat.search(sm):
                scores[cid] += 2
                strong_any[cid] += 1
                hits.append(word + "(본문)")
        for pat in WEAK[cid]:
            if pat.search(t):
                scores[cid] += 2
            elif pat.search(sm):
                scores[cid] += 1

    # 요약(본문)에만 근거가 있으면 '뷰티'만, 그것도 단서가 2개 이상일 때 인정한다.
    # (방송 예능 리뷰에 립밤 한 번 나온 기사가 뷰티로 새는 것을 막는다)
    candidates = [c for c in order
                  if strong_title[c] or (c == "beauty" and strong_any[c] >= 2)]
    if not candidates:
        return None, hits[:4]
    if hint:
        scores[hint] = scores.get(hint, 0) + 2     # 검색어가 지목한 카테고리 가산

    best = max(candidates, key=lambda c: (scores[c], -order.index(c)))
    if hint in candidates and scores[best] <= scores[hint] + 2:
        chosen = hint                              # 검색어 의도를 존중
    else:
        chosen = best

    # '대중반응'은 스타일·뷰티 이야기에 대한 반응만 (위 STYLE_TOKEN 검사로 이미 걸러짐)
    if chosen == "reaction" and not STYLE_TOKEN.search(text):
        alt = [c for c in candidates if c != "reaction"]
        if not alt:
            return None, hits[:4]
        chosen = max(alt, key=lambda c: scores[c])

    return chosen, hits[:4]


STORY_TOPIC = re.compile(
    r"의상|표절|논란|드레스|원피스|착장|패션|스타일|데일리룩|공항|레드\s*카펫|제작발표회|"
    r"시사회|시상식|포토월|화보|메이크업|화장품|뷰티|스킨케어|헤어|몸매|뱃살|다이어트|"
    r"엄마룩|결혼식|문신|타투|성형|미모|각선미|비키니|노출", re.I)


def story_key(title: str) -> tuple[str, frozenset]:
    """같은 사건을 다룬 기사끼리 묶기 위한 열쇠 — (인물 앞 3글자, 화제 낱말 묶음)."""
    k = norm_key(title)
    if len(k) < 5:
        return "", frozenset()
    return k[:3], frozenset(STORY_TOPIC.findall(k))


def same_story(a_key: tuple[str, frozenset], a_raw: str,
               b_key: tuple[str, frozenset], b_raw: str) -> bool:
    """제목이 사실상 같은 사건인지 (같은 사건을 여러 매체가 쓴 경우)."""
    if not a_raw or not b_raw:
        return False
    if a_raw == b_raw:
        return True
    if len(a_raw) >= 8 and len(b_raw) >= 8:
        if difflib.SequenceMatcher(None, a_raw, b_raw).ratio() >= 0.62:
            return True
    # 같은 인물 + 같은 화제 낱말이면 같은 사건으로 본다
    if a_key[0] and (a_key[1] & b_key[1]):
        if a_key[0] == b_key[0] or a_key[0] in b_raw or b_key[0] in a_raw:
            return True
    return False


def item_id(link: str, title: str) -> str:
    return hashlib.sha1((norm_url(link) + "|" + norm_key(title)).encode("utf-8")).hexdigest()[:12]


def build(hours: int = 48, per_category: int = 15, verbose: bool = False) -> dict:
    now = datetime.now(KST)
    cutoff = now - timedelta(hours=hours)
    status: list[dict] = []
    pool: list[dict] = []

    def note_source(sid: str, name: str, ok: bool, count: int = 0, err: str = ""):
        status.append({"id": sid, "name": name, "ok": ok, "count": count, "error": err})

    # 1) 검색 소스 (구글뉴스 → 빙뉴스: 같은 제목이면 요약이 있는 빙뉴스 쪽을 남긴다)
    for cid, queries in QUERIES.items():
        got = {"google": 0, "bing": 0}
        errs: dict[str, list[str]] = {"google": [], "bing": []}
        for q in queries:
            for fn, kind, label in ((google_news, "google", "구글뉴스"),
                                    (bing_news, "bing", "빙뉴스")):
                try:
                    rows = [r for r in fn(q, hours) if press_ok(r.get("press", ""))]
                    for r in rows:
                        r["hint"] = cid
                        r["query"] = q
                    pool.extend(rows)
                    got[kind] += len(rows)
                    if verbose:
                        print(f"  [{cid}] {kind} '{q}' → {len(rows)}건", file=sys.stderr)
                except Exception as e:   # noqa: BLE001 — 한 검색어가 죽어도 계속
                    errs[kind].append(f"{q}: {str(e)[:50]}")
        for kind, label in (("google", "구글뉴스"), ("bing", "빙뉴스")):
            note_source(f"{kind}_{cid}", f"{label} 검색({CAT_BY_ID[cid]['name']})",
                        got[kind] > 0, got[kind],
                        ("0건" if got[kind] == 0 else "") or "; ".join(errs[kind])[:120])

    # 2) 매체 RSS
    for feed in FEEDS:
        try:
            rows = from_feed(feed, hours)
            for r in rows:
                r["hint"] = feed.get("category")
                r["query"] = ""
            pool.extend(rows)
            note_source(feed["id"], feed["name"], bool(rows), len(rows), "" if rows else "0건")
            if verbose:
                print(f"  [feed] {feed['name']} → {len(rows)}건", file=sys.stderr)
        except Exception as e:   # noqa: BLE001
            note_source(feed["id"], feed["name"], False, 0, str(e)[:80])

    # 3) 최근 구간만 + 제목/링크 중복 제거
    fresh = [r for r in pool if r.get("published") and r["published"] >= cutoff]
    fresh.sort(key=lambda r: r["published"], reverse=True)

    by_title: dict[str, dict] = {}
    by_link: dict[str, dict] = {}
    kept: list[dict] = []
    for r in fresh:
        tk, lk = norm_key(r["title"]), norm_url(r["link"])
        if not tk:
            continue
        prev = by_title.get(tk) or (by_link.get(lk) if lk else None)
        if prev is not None:
            # 같은 기사가 다시 왔을 때: 요약·원문 링크가 더 좋은 쪽으로 채운다
            if not prev.get("summary") and r.get("summary"):
                prev["summary"] = r["summary"]
            if not prev.get("press") and r.get("press"):
                prev["press"] = r["press"]
            if prev.get("via") == "구글뉴스" and r.get("via") != "구글뉴스":
                prev["link"] = r["link"]
                prev["via"] = r["via"]
            continue
        by_title[tk] = r
        if lk:
            by_link[lk] = r
        kept.append(r)

    # 3.5) 요약 채우기 — 구글뉴스는 요약을 주지 않으니, 같은 사건을 다룬 다른 매체 기사에서 가져온다.
    summarized = [r for r in kept if r.get("summary")]
    for r in kept:
        if r.get("summary") or not summarized:
            continue
        ka = norm_key(r["title"])
        person = ka[:3]
        for other in summarized:
            kb = norm_key(other["title"])
            exact = ka == kb or (len(ka) >= 10 and len(kb) >= 10 and
                                 difflib.SequenceMatcher(None, ka, kb).ratio() >= 0.85)
            # 같은 사건이면서, 그 사람 이름이 상대 기사(제목·요약)에 실제로 나올 때만 가져온다
            if not exact and not (person and len(person) >= 2 and person in kb + norm_key(other["summary"])):
                continue
            if exact or same_story(story_key(r["title"]), r["title"],
                                   story_key(other["title"]), other["title"]):
                r["summary"] = other["summary"]
                break

    # 4) 카테고리 판정 — 근거 약한 기사는 버린다
    judged: list[dict] = []
    dropped = 0
    for r in kept:
        cid, hits = classify(r["title"], r.get("summary", ""), r.get("hint"))
        if not cid:
            dropped += 1
            continue
        r["category"] = cid
        r["category_name"] = CAT_BY_ID[cid]["name"]
        r["matched"] = hits
        r["id"] = item_id(r["link"], r["title"])
        r["age_hours"] = round((now - r["published"]).total_seconds() / 3600, 1)
        r["published_label"] = r["published"].strftime("%m-%d %H:%M")
        judged.append(r)
    kept = judged

    # 5) 카테고리별 최신 15건 (같은 매체가 한 카테고리를 다 먹지 않게 4건 상한)
    categories = []
    used_ids: set[str] = set()
    for cat in CATEGORIES:
        rows = [r for r in kept if r["category"] == cat["id"]]
        picked, keys, raws, presses, press_count = [], [], [], [], {}
        for r in rows:                      # 이미 최신순
            press = r.get("press") or r.get("via") or ""
            if press_count.get(press, 0) >= 4:
                continue
            skey = story_key(r["title"])
            if any(same_story(skey, r["title"], k, raw) for k, raw in zip(keys, raws)):
                continue                            # 같은 사건을 다룬 다른 매체 기사
            if skey[0] and skey[0] in presses:
                continue                            # 같은 인물 사진을 여러 장 받은 경우 한 장만
            picked.append(r)
            keys.append(skey)
            raws.append(r["title"])
            presses.append(skey[0])
            press_count[press] = press_count.get(press, 0) + 1
            if len(picked) >= per_category:
                break
        if len(picked) < per_category:      # 사정상 모자라면 남은 기사로 채운다
            for r in rows:
                skey = story_key(r["title"])
                if r in picked:
                    continue
                if any(same_story(skey, r["title"], k, raw) for k, raw in zip(keys, raws)):
                    continue
                picked.append(r)
                keys.append(skey)
                raws.append(r["title"])
                if len(picked) >= per_category:
                    break
        items = [strip_item(r) for r in picked]
        used_ids.update(i["id"] for i in items)
        categories.append({
            "id": cat["id"], "name": cat["name"], "emoji": cat["emoji"],
            "desc": cat["desc"], "count": len(items), "items": items,
        })

    flat = [strip_item(r) for r in kept if r["id"] in used_ids]
    flat.sort(key=lambda r: r["published"], reverse=True)

    ok_sources = [s for s in status if s["ok"]]
    return {
        "version": VERSION,
        "site": "1sub.gold-queen.com",
        "label": "골드퀸 연예·패션·뷰티 소재",
        "generated_at": now.isoformat(timespec="seconds"),
        "generated_label": now.strftime("%m-%d %H:%M"),
        "window_hours": hours,
        "per_category": per_category,
        "auto_note": "무료 공개 RSS·구글뉴스·빙뉴스만 사용(유료 API 키·결제 없음)",
        "source_note": "구글뉴스 링크는 구글을 거쳐 원문으로 이동합니다. 빙뉴스·매체 RSS는 원문 직링크입니다.",
        "categories": categories,
        "items": flat,
        "sources": status,
        "stats": {
            "total": len(flat),
            "pool_after_dedup": len(kept),
            "dropped_offtopic": dropped,
            "with_summary": sum(1 for r in flat if r.get("summary")),
            "collected_raw": len(pool),
            "by_category": {c["id"]: c["count"] for c in categories},
            "sources_ok": len(ok_sources),
            "sources_total": len(status),
        },
    }


def strip_item(r: dict) -> dict:
    return {
        "id": r["id"],
        "title": r["title"],
        "press": r.get("press", ""),
        "published": r["published"].isoformat(timespec="seconds"),
        "published_label": r["published_label"],
        "age_hours": r["age_hours"],
        "link": r["link"],
        "summary": r.get("summary", ""),
        "category": r["category"],
        "category_name": r["category_name"],
        "via": r.get("via", ""),
        "matched": r.get("matched", []),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="골드퀸 연예·패션·뷰티 무료 수집기")
    ap.add_argument("--out", default=DEFAULT_OUT, help="저장 경로 (기본 data/celeb-fashion-beauty.json)")
    ap.add_argument("--hours", type=int, default=48, help="최근 몇 시간 기사까지 (기본 48)")
    ap.add_argument("--per-category", type=int, default=15, help="카테고리별 최대 건수 (기본 15)")
    ap.add_argument("--dry-run", action="store_true", help="저장하지 않고 결과만 확인")
    ap.add_argument("--verbose", action="store_true", help="소스별 수집 수 출력")
    args = ap.parse_args()

    data = build(hours=args.hours, per_category=args.per_category, verbose=args.verbose)
    body = json.dumps(data, ensure_ascii=False, indent=1)

    st = data["stats"]
    print(f"골드퀸 연예·패션·뷰티 수집 {data['generated_label']} KST — "
          f"기사 {st['total']}건 (원수집 {st['collected_raw']} → 중복제거 {st['pool_after_dedup']})")
    for c in data["categories"]:
        print(f"  {c['emoji']} {c['name']}: {c['count']}건")
    dead = [s for s in data["sources"] if not s["ok"]]
    print(f"  소스 정상 {st['sources_ok']}/{st['sources_total']}" +
          (f" · 실패: {', '.join(s['name'] for s in dead[:6])}" if dead else ""))

    if args.dry_run:
        print("\n[확인용 샘플]")
        for c in data["categories"]:
            for it in c["items"][:2]:
                print(f"  · [{c['name']}] {it['title']} — {it['press']} {it['published_label']}")
        return 0

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(body + "\n")
    print(f"저장: {args.out} ({len(body.encode('utf-8')) / 1024:.1f} KB)")
    return 0 if st["total"] else 1


if __name__ == "__main__":
    sys.exit(main())
