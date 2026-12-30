#!/usr/bin/env python3
"""발행·예약 전 6대 게이트 강제 체크 (Python 표준 라이브러리만 사용).

2026-12-24 사용자 지시 "강제체크 넣어" — `handoffs/2026-12-23-pre-schedule-gate-notice.md`
(§2-15) 6대 통과 게이트를 예약·발행 전에 기계적으로 판정한다.
FAIL 이 1건이라도 있으면 **exit code 1**. 전부 통과하면 **exit 0**.

사용 예
  python3 tools/pre_publish_gate_check.py --url https://www.gold-queen.com/2026/12/xxx.html
  python3 tools/pre_publish_gate_check.py --file work/check1223/fever_feed.html --channel www
  python3 tools/pre_publish_gate_check.py --url <URL> --channel blogger-ko --json
  python3 tools/pre_publish_gate_check.py --file <HTML> --skip-http

채널: www | blogger-ko | tistory | naver   (기본 www)

6대 게이트
  ① 이미지·해상도        <img> 0장, 금지 호스트(pollinations.ai), Blogger /s<1000/ 저해상도
                         (히어로 크롭 w###-h### 은 WARN), 외부 이미지 실측 너비 < 1000px FAIL
                         (--skip-http 시 실측 생략), alt 비어 있음·www 40자 미만·한글,
                         AI 이미지 안내 1줄, figcaption 0개(WARN, --strict 시 FAIL)
  ② 목차 앵커·번호 1:1   목차 컨테이너가 있는데 앵커 0개(텍스트 div 회귀), 깨진 #앵커,
                         H2 개수·번호·문구와 목차 항목 1:1
  ③ 링크·출처 HTTP 200   모든 <img>, 모든 <a href>를 브라우저 UA GET으로 확인
                         (리다이렉트 추적 후 최종 상태 기준; 404/410/5xx/DNS FAIL,
                         403/429/999 WARN=봇차단), www 외부 공식 출처 1개 미만 FAIL
  ④ 필수 요소            FAQ(Q./A.), 면책 박스(gq-disclaimer/disclaimer/면책), AI 안내
  ⑤ URL·언어·제목        기본 슬러그(blog-post.html 등), www 본문·제목 한글 노출
  ⑥ 분량 하한            www 1,800단어 · blogger-ko/tistory 1,500자 · naver 1,200자 (공백 제외)
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import ssl
import struct
import sys
import urllib.error
import urllib.parse as up
import urllib.request
from html.parser import HTMLParser

# ---------------------------------------------------------------------------
# 상수
# ---------------------------------------------------------------------------
UA = ("Mozilla/5.0 (compatible; blog-audit/1.0; +https://www.gold-queen.com)")
UA_BROWSER = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

def _headers(ua):
    return {
        "User-Agent": ua,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,ko-KR;q=0.8",
    }


HEADERS = _headers(UA)

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
             "meta", "param", "source", "track", "wbr"}
SKIP_TEXT_TAGS = {"script", "style", "noscript", "template", "svg"}

HANGUL_RE = re.compile(r"[\uac00-\ud7a3]+")

DEFAULT_SLUGS = {"blog-post", "post", "untitled", "new-post", "newpost", "temp", "temp-post",
                 "draft", "test", "article", "entry", "default", "null", "none",
                 "page", "index", "sample", "example"}

BODY_TOKENS = {
    "www": ["post-body", "entry-content", "article-body", "articleBody"],
    "blogger-ko": ["post-body", "entry-content", "article-body", "articleBody"],
    "tistory": ["contents_style", "tt_article_useless_p_margin", "article-view", "entry-content"],
    "naver": ["se-main-container", "article-view", "post-view", "entry-content"],
}
BODY_FALLBACK_TOKENS = ["post-body", "contents_style", "tt_article_useless_p_margin",
                        "se-main-container", "entry-content", "article-body", "articleBody"]

SELF_HOSTS = ("gold-queen.com", "blogspot.com", "blogger.com")
BANNED_IMAGE_HOSTS = (
    "pollinations.ai",
)
NON_SOURCE_HOSTS = (
    "googleusercontent.com", "google.com", "googleapis.com", "gstatic.com", "google.co.kr",
    "facebook.com", "twitter.com", "x.com", "pinterest.com", "linkedin.com", "reddit.com",
    "whatsapp.com", "wa.me", "t.me", "telegram.me", "tumblr.com", "getpocket.com",
    "instagram.com", "threads.net", "youtube.com", "youtu.be", "band.us",
    "share.naver.com", "naver.me", "addthis.com", "sharethis.com", "line.me",
)

AI_NOTICE_RE = re.compile(
    r"AI[\s\-_]*(?:image|images|generated|illustration|art)|AI(?:로|가|에서)?\s*생성|이미지\s*생성", re.I)

VOLUME_RULES = {
    "www": {"kind": "words", "min": 1800, "label": "단어"},
    "blogger-ko": {"kind": "chars", "min": 1500, "label": "자(공백 제외)"},
    "tistory": {"kind": "chars", "min": 1500, "label": "자(공백 제외)"},
    "naver": {"kind": "chars", "min": 1200, "label": "자(공백 제외)"},
}


# ---------------------------------------------------------------------------
# 초경량 DOM (stdlib html.parser)
# ---------------------------------------------------------------------------
class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs=None, parent=None):
        self.tag = tag
        self.attrs = attrs or {}
        self.children = []
        self.parent = parent

    def get(self, key, default=""):
        v = self.attrs.get(key)
        return default if v is None else v

    @property
    def class_tokens(self):
        return (self.attrs.get("class") or "").split()

    def iter_elements(self):
        for c in self.children:
            if isinstance(c, Node):
                yield c
                yield from c.iter_elements()


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#document")
        self.stack = [self.root]

    def _mk(self, tag, attrs):
        d = {}
        for k, v in attrs:
            d[k.lower()] = "" if v is None else v
        return Node(tag.lower(), d, self.stack[-1])

    def handle_starttag(self, tag, attrs):
        node = self._mk(tag, attrs)
        self.stack[-1].children.append(node)
        if node.tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        node = self._mk(tag, attrs)
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag):
        tag = tag.lower()
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(data)


def parse_html(html_text):
    tb = TreeBuilder()
    try:
        tb.feed(html_text)
        tb.close()
    except Exception:
        pass
    return tb.root


def node_text(node):
    """텍스트 노드를 공백 하나로 이어 붙임 (스크립트·스타일 제외)."""
    parts: list[str] = []

    def walk(n):
        for c in n.children:
            if isinstance(c, str):
                parts.append(c)
            elif c.tag not in SKIP_TEXT_TAGS:
                parts.append(" ")
                walk(c)
                parts.append(" ")

    walk(node)
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def find_first_by_class(doc, tokens):
    """tokens 는 우선순위 순서 — 문서순서가 아니라 우선순위 토큰을 먼저 찾는다."""
    els = list(doc.iter_elements())
    for t in tokens:
        tl = t.lower()
        for el in els:
            if tl in [c.lower() for c in el.class_tokens]:
                return el
    return None


def find_body(doc, channel):
    el = find_first_by_class(doc, BODY_TOKENS.get(channel, BODY_TOKENS["www"]))
    if el is not None:
        return el, "class:" + " ".join(el.class_tokens)
    el = find_first_by_class(doc, BODY_FALLBACK_TOKENS)
    if el is not None:
        return el, "class:" + " ".join(el.class_tokens)
    for tag in ("article", "main", "body"):
        for node in doc.iter_elements():
            if node.tag == tag:
                return node, "tag:" + tag
    return doc, "document"


# ---------------------------------------------------------------------------
# Finding helpers
# ---------------------------------------------------------------------------
class Gate:
    def __init__(self, gid, title):
        self.id = gid
        self.title = title
        self.findings: list[dict] = []

    def add(self, level, message):
        self.findings.append({"level": level, "message": message})

    def fail(self, msg):
        self.add("FAIL", msg)

    def warn(self, msg):
        self.add("WARN", msg)

    def info(self, msg):
        self.add("INFO", msg)

    @property
    def fail_count(self):
        return sum(1 for f in self.findings if f["level"] == "FAIL")

    @property
    def warn_count(self):
        return sum(1 for f in self.findings if f["level"] == "WARN")

    @property
    def status(self):
        if self.fail_count:
            return "FAIL"
        if self.warn_count:
            return "WARN"
        return "PASS"

    def to_dict(self):
        return {"id": self.id, "title": self.title, "status": self.status,
                "fail_count": self.fail_count, "warn_count": self.warn_count,
                "findings": self.findings}


# ---------------------------------------------------------------------------
# 문서 메타
# ---------------------------------------------------------------------------
def extract_url_candidates(doc):
    canonical = ""
    og_url = ""
    title = ""
    for el in doc.iter_elements():
        if el.tag == "link" and "canonical" in (el.get("rel") or "").lower().split():
            if not canonical:
                canonical = el.get("href").strip()
        elif el.tag == "meta":
            prop = (el.get("property") or el.get("name") or "").lower()
            if prop == "og:url" and not og_url:
                og_url = el.get("content").strip()
            elif prop == "og:title" and not title:
                title = el.get("content").strip()
        elif el.tag == "title" and not title:
            title = node_text(el).strip()
    return canonical, og_url, title


def normalize_url(u):
    u = (u or "").strip()
    if not u:
        return ""
    if u.startswith("//"):
        u = "https:" + u
    return u


def last_slug(url):
    path = up.urlsplit(url).path
    seg = [s for s in path.split("/") if s]
    if not seg:
        return ""
    last = seg[-1]
    last = re.sub(r"\.(html?|php|aspx?)$", "", last, flags=re.I)
    return last.strip().lower()


# ---------------------------------------------------------------------------
# Gate ① 이미지·해상도
# ---------------------------------------------------------------------------
SIZE_S_RE = re.compile(r"^s(\d+)(?:-[a-z0-9\-]+)?$", re.I)
SIZE_WH_RE = re.compile(r"^w(\d+)-h(\d+)(?:-[a-z0-9\-]+)?$", re.I)
SIZE_W_RE = re.compile(r"^w(\d+)(?:-[a-z0-9\-]+)?$", re.I)
SIZE_H_RE = re.compile(r"^h(\d+)(?:-[a-z0-9\-]+)?$", re.I)
SIZE_EQ_RE = re.compile(r"=s(\d+)(?:-[a-z0-9\-]+)?$", re.I)


def blogger_size(url):
    """Blogger/googleusercontent URL 의 크기 토큰 → (kind, w, h, token). 없으면 None."""
    try:
        sp = up.urlsplit(url)
    except Exception:
        return None
    segs = [s for s in sp.path.split("/") if s]
    if not segs:
        return None
    # 파일명 앞의 크기 세그먼트 (예: /s1600/01-thumb.jpg, /w945-h600-p-k-no-nu/01-thumb.jpg)
    for seg in segs[:-1]:
        m = SIZE_WH_RE.match(seg)
        if m:
            return ("wh", int(m.group(1)), int(m.group(2)), seg)
        m = SIZE_S_RE.match(seg)
        if m:
            return ("s", int(m.group(1)), None, seg)
        m = SIZE_W_RE.match(seg)
        if m:
            return ("w", int(m.group(1)), None, seg)
        m = SIZE_H_RE.match(seg)
        if m:
            return ("h", None, int(m.group(1)), seg)
    # `...image.jpg=s600` 형태
    m = SIZE_EQ_RE.search(segs[-1])
    if m:
        return ("s", int(m.group(1)), None, "=s" + m.group(1))
    return None


def is_blogger_image_host(url):
    host = (up.urlsplit(url).hostname or "").lower()
    return ("googleusercontent.com" in host or host.endswith("bp.blogspot.com")
            or "blogger.googleusercontent.com" in host)


def banned_image_host(url):
    host = (up.urlsplit(url).hostname or "").lower()
    for banned in BANNED_IMAGE_HOSTS:
        if host == banned or host.endswith("." + banned):
            return banned
    return None


def parse_image_dimensions(data: bytes):
    """PNG / GIF / JPEG / WebP 바이트 헤더에서 (width, height) 추출. 실패 시 None."""
    if len(data) < 10:
        return None
    # PNG
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return (w, h) if w > 0 and h > 0 else None
    # GIF
    if data[:6] in (b"GIF87a", b"GIF89a"):
        w, h = struct.unpack("<HH", data[6:10])
        return (w, h) if w > 0 and h > 0 else None
    # WebP
    if data[:4] == b"RIFF" and len(data) >= 30 and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X" and len(data) >= 30:
            w = 1 + int.from_bytes(data[24:27], "little")
            h = 1 + int.from_bytes(data[27:30], "little")
            return (w, h) if w > 0 and h > 0 else None
        if chunk == b"VP8 " and len(data) >= 30 and data[23:26] == b"\x9d\x01\x2a":
            w, h = struct.unpack("<HH", data[26:30])
            return (w & 0x3FFF, h & 0x3FFF)
        if chunk == b"VP8L" and len(data) >= 25 and data[20] == 0x2F:
            b0, b1, b2, b3 = data[21:25]
            w = 1 + (((b1 & 0x3F) << 8) | b0)
            h = 1 + (((b3 & 0x0F) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))
            return (w, h) if w > 0 and h > 0 else None
    # JPEG
    if data[:2] == b"\xff\xd8":
        i = 2
        n = len(data)
        sof_markers = {
            0xC0, 0xC1, 0xC2, 0xC3,
            0xC5, 0xC6, 0xC7,
            0xC9, 0xCA, 0xCB,
            0xCD, 0xCE, 0xCF,
        }
        while i + 9 < n:
            if data[i] != 0xFF:
                i += 1
                continue
            while i < n and data[i] == 0xFF:
                i += 1
            if i >= n:
                break
            marker = data[i]
            i += 1
            if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
                continue
            if i + 2 > n:
                break
            seg_len = struct.unpack(">H", data[i:i + 2])[0]
            if seg_len < 2 or i + seg_len > n:
                break
            if marker in sof_markers and i + 7 <= n:
                h, w = struct.unpack(">HH", data[i + 3:i + 7])
                return (w, h) if w > 0 and h > 0 else None
            i += seg_len
    return None


def fetch_image_dimensions(url: str, timeout: float = 12.0):
    """외부 이미지 헤더를 읽어 (width, height, err) 반환 (최대 512KB/2MB 읽기)."""
    ctx = ssl.create_default_context()
    opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx))
    req = urllib.request.Request(url, headers={
        "User-Agent": UA_BROWSER,
        "Accept": "image/avif,image/webp,image/png,image/jpeg,image/*;q=0.8,*/*;q=0.5",
        "Range": "bytes=0-262143",
    })
    try:
        with opener.open(req, timeout=timeout) as resp:
            data = resp.read(262144)
        dims = parse_image_dimensions(data)
        if dims is not None:
            return dims[0], dims[1], ""
        # 일부 JPEG는 EXIF/ICC 메타데이터로 인해 SOF 마커가 256KB 뒤에 있을 수 있음 → 2MB 재시도
        req2 = urllib.request.Request(url, headers={
            "User-Agent": UA_BROWSER,
            "Accept": "image/*,*/*;q=0.8",
        })
        with opener.open(req2, timeout=timeout) as resp2:
            data2 = resp2.read(2 * 1024 * 1024)
        dims2 = parse_image_dimensions(data2)
        if dims2 is not None:
            return dims2[0], dims2[1], ""
        return None, None, "해상도 헤더 파싱 실패"
    except Exception as e:
        return None, None, f"{type(e).__name__}: {e}"


def gate_images(gate, body, text, channel, strict, skip_http=False, timeout=12.0):
    imgs = [el for el in body.iter_elements() if el.tag == "img"]
    if not imgs:
        gate.fail("이미지 0장 — 대표 썸네일 1장 + 목차(H2)별 1장 필수")
        return

    ext_to_probe = []
    for i, img in enumerate(imgs, 1):
        src = (img.get("src") or img.get("data-src") or img.get("data-lazy-src") or "").strip()
        tail = "/".join(up.urlsplit(src).path.split("/")[-2:]) if src else "(src 없음)"
        alt_raw = img.attrs.get("alt")
        alt = "" if alt_raw is None else alt_raw.strip()

        # 금지 호스트(pollinations.ai 등) — skip_http 여부와 무관하게 즉시 FAIL
        banned = banned_image_host(src) if src else None
        if banned:
            gate.fail(f"img[{i}] 금지 이미지 호스트({banned}) — 워터마크·부적절 이미지 재발 위험, 교체 필수 — {tail}")

        # alt
        if not alt:
            gate.fail(f"img[{i}] alt 비어 있음 — {tail}")
        else:
            if channel == "www" and HANGUL_RE.search(alt):
                gate.fail(f"img[{i}] alt 한글 포함({HANGUL_RE.findall(alt)[:2]}) — {tail}")
            if len(alt) < 40:
                if channel == "www":
                    gate.fail(f"img[{i}] alt 40자 미만({len(alt)}자) — {tail}: {alt[:60]}")
                else:
                    gate.warn(f"img[{i}] alt 40자 미만({len(alt)}자) — {tail}")

        # 해상도 (Blogger googleusercontent)
        if src and is_blogger_image_host(src):
            info = blogger_size(src)
            if info is None:
                gate.warn(f"img[{i}] 해상도 파라미터 없음(원본/기본 크기) — {tail}")
            else:
                kind, w, h, token = info
                if kind == "s" and w is not None and w < 1000:
                    gate.fail(f"img[{i}] 저해상도 /{token}/ (< s1000) — {tail}")
                elif kind == "wh" and w is not None and w < 1000:
                    gate.warn(f"img[{i}] 히어로 크롭 파라미터 /{token}/ (w{w} < 1000, 원본 크롭) — {tail}")
                elif kind == "w" and w is not None and w < 1000:
                    gate.fail(f"img[{i}] 저해상도 /{token}/ (w{w} < 1000) — {tail}")
                elif kind == "h" and h is not None and h < 1000:
                    gate.warn(f"img[{i}] 높이 파라미터 /{token}/ (h{h} < 1000) — {tail}")
        elif src and not banned and src.startswith(("http://", "https://", "//")):
            probe_url = normalize_url(src)
            ext_to_probe.append((i, probe_url, tail))

    # 외부 이미지 실제 해상도(<1000px) 실측
    if ext_to_probe and not skip_http:
        with cf.ThreadPoolExecutor(max_workers=6) as ex:
            futs = {ex.submit(fetch_image_dimensions, u, timeout): (i, u, tail) for i, u, tail in ext_to_probe}
            results = {}
            for fut in cf.as_completed(futs):
                i, u, tail = futs[fut]
                results[i] = (fut.result(), tail)
        for i in sorted(results):
            (w, h, err), tail = results[i]
            if err or w is None or h is None:
                gate.warn(f"img[{i}] 외부 이미지 해상도 확인 불가({err or 'unknown'}) — {tail}")
            elif w < 1000:
                gate.fail(f"img[{i}] 외부 이미지 저해상도 실측 {w}×{h} (< 1000px) — {tail}")
            else:
                gate.info(f"img[{i}] 외부 이미지 해상도 {w}×{h} OK — {tail}")

    # figcaption
    figcaps = [el for el in body.iter_elements() if el.tag == "figcaption"]
    if not figcaps:
        if strict:
            gate.fail("figcaption 0개 (--strict)")
        else:
            gate.warn("figcaption 0개 (엄격 모드 --strict 시 FAIL)")

    # AI 이미지 안내
    if not AI_NOTICE_RE.search(text):
        gate.fail("본문에 AI 이미지 안내(AI image / AI-generated / AI 생성) 1줄 없음")

    gate.info(f"이미지 {len(imgs)}장 · figcaption {len(figcaps)}개 · alt {sum(1 for x in imgs if (x.attrs.get('alt') or '').strip())}/{len(imgs)}")


# ---------------------------------------------------------------------------
# Gate ② 목차 앵커·번호 1:1
# ---------------------------------------------------------------------------
TOC_LIST_TOKENS = {"gq-toc-list", "toc-list", "toc_list", "table-of-contents", "tableofcontents"}
TOC_BOX_TOKENS = {"gq-toc-box", "toc-box", "toc_box", "toc-container", "toc", "목차"}


def find_toc(body):
    for el in body.iter_elements():
        toks = [c.lower() for c in el.class_tokens]
        if el.get("id"):
            toks.append(el.get("id").lower())
        if any(t in TOC_LIST_TOKENS for t in toks):
            return el
    for el in body.iter_elements():
        toks = [c.lower() for c in el.class_tokens]
        if el.get("id"):
            toks.append(el.get("id").lower())
        if any(t in TOC_BOX_TOKENS or "목차" in t or "table-of-contents" in t for t in toks):
            return el
    return None


def toc_item_nodes(toc):
    """목차 항목 텍스트 목록."""
    lis = [n for n in toc.iter_elements() if n.tag == "li"]
    if lis:
        return lis
    direct = [c for c in toc.children
              if isinstance(c, Node) and c.tag in ("div", "p", "a", "span")]
    if direct:
        return direct
    cur = toc
    while True:
        kids = [c for c in cur.children if isinstance(c, Node)]
        if len(kids) == 1:
            cur = kids[0]
            continue
        return kids


NUM_RE = re.compile(r"^\s*(\d+)\s*[.)]\s*(.*)$", re.S)


def norm_text(s):
    s = s.lower()
    s = re.sub(r"[\s\W_]+", "", s, flags=re.UNICODE)
    return s


def gate_toc(gate, body, doc):
    toc = find_toc(body)
    ids = set()
    for el in doc.iter_elements():
        i = el.attrs.get("id")
        if i:
            ids.add(i)
    # 문서 내 모든 #앵커
    anchor_hrefs = []
    for el in body.iter_elements():
        if el.tag == "a":
            href = (el.get("href") or "").strip()
            if href.startswith("#") and len(href) > 1:
                anchor_hrefs.append(href)

    h2_nodes = [el for el in body.iter_elements() if el.tag == "h2"]
    h2_texts = [node_text(h) for h in h2_nodes]

    if toc is None:
        gate.warn("목차 컨테이너 없음(.gq-toc-list / toc)")
    else:
        toc_anchors = [(a.get("href") or "").strip() for a in toc.iter_elements()
                       if a.tag == "a" and (a.get("href") or "").strip().startswith("#")]
        if not toc_anchors:
            gate.fail("목차 앵커 0개 — <a href=\"#...\"> 링크가 아닌 텍스트 div 회귀(클릭 이동 불가)")

        items = toc_item_nodes(toc)
        item_texts = [node_text(n) for n in items]
        item_texts = [t for t in item_texts if t]
        if not item_texts and toc_anchors:
            item_texts = [node_text(a) for a in toc.iter_elements()
                          if a.tag == "a" and (a.get("href") or "").startswith("#")]
        n_items = len(item_texts)

        if h2_texts and n_items and n_items != len(h2_texts):
            gate.fail(f"H2 개수({len(h2_texts)}) ≠ 목차 항목 수({n_items}) — 번호 1:1 불일치")

        # 번호 1:1
        toc_nums, toc_bodies = [], []
        for t in item_texts:
            m = NUM_RE.match(t)
            if m:
                toc_nums.append(int(m.group(1)))
                toc_bodies.append(m.group(2).strip())
            else:
                toc_bodies.append(t.strip())
        h2_nums, h2_bodies = [], []
        for t in h2_texts:
            m = NUM_RE.match(t)
            if m:
                h2_nums.append(int(m.group(1)))
                h2_bodies.append(m.group(2).strip())
            else:
                h2_bodies.append(t.strip())

        if toc_nums and h2_nums and toc_nums != h2_nums:
            gate.fail(f"목차 번호 {toc_nums} ≠ H2 번호 {h2_nums}")
        elif (toc_nums and not h2_nums) or (h2_nums and not toc_nums):
            gate.warn(f"목차·H2 번호 표기 한쪽만 존재 (목차 {len(toc_nums)}개 · H2 {len(h2_nums)}개)")

        # 문구 1:1 (공백·기호 무시하고 비교)
        if toc_bodies and h2_bodies and len(toc_bodies) == len(h2_bodies):
            mism = []
            for i, (a, b) in enumerate(zip(toc_bodies, h2_bodies), 1):
                if norm_text(a) != norm_text(b):
                    mism.append(f"{i}: 목차「{a[:50]}」≠ H2「{b[:50]}」")
            if mism:
                gate.warn(f"목차 문구 ≠ H2 문구 {len(mism)}건 — " + " / ".join(mism[:3]))

        if len(anchor_hrefs) and not toc_anchors:
            pass  # 이미 FAIL
        gate.info(f"목차 항목 {n_items}개 · 앵커 {len(toc_anchors)}개 · H2 {len(h2_texts)}개")

    # 깨진 앵커 (문서 내 모든 #링크)
    broken = []
    for href in anchor_hrefs:
        target = up.unquote(href[1:])
        if target not in ids:
            broken.append(href)
    if broken:
        uniq = list(dict.fromkeys(broken))
        gate.fail(f"깨진 앵커 {len(uniq)}개 — id 없음: {', '.join(uniq[:12])}"
                  + (" ..." if len(uniq) > 12 else ""))
    else:
        gate.info(f"#앵커 {len(anchor_hrefs)}개 모두 문서 id와 매칭")


# ---------------------------------------------------------------------------
# Gate ③ 링크·출처 HTTP 200
# ---------------------------------------------------------------------------
SOCIAL_HOSTS = NON_SOURCE_HOSTS


def host_of(url):
    try:
        return (up.urlsplit(url).hostname or "").lower()
    except Exception:
        return ""


def host_matches(host, suffixes):
    return any(host == s or host.endswith("." + s) for s in suffixes)


def is_self_link(url):
    host = host_of(url)
    return host_matches(host, SELF_HOSTS)


def is_source_link(url):
    host = host_of(url)
    if not host:
        return False
    if host_matches(host, SELF_HOSTS):
        return False
    if host_matches(host, NON_SOURCE_HOSTS):
        return False
    return True


GET_PREFIX_BYTES = 2048  # GET 본문은 앞부분만 읽고 close — 대용량 응답 안전 처리
BLOCK_STATUSES = (401, 403, 429, 999)


def _http_once(url, method, timeout, ua=None):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, method=method, headers=_headers(ua or UA))
    opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx))
    try:
        with opener.open(req, timeout=timeout) as resp:
            status = getattr(resp, "status", None) or resp.getcode()
            final = resp.geturl()
            if method == "GET":
                try:
                    resp.read(GET_PREFIX_BYTES)  # 앞부분만 읽고 with 종료 시 연결 close
                except Exception:
                    pass
            return int(status), "", final
    except urllib.error.HTTPError as e:
        try:
            final = e.geturl()
        except Exception:
            final = url
        return int(e.code), "", final
    except Exception as e:  # URLError, socket.timeout, ssl, ...
        reason = getattr(e, "reason", None) or e
        return 0, f"{type(e).__name__}: {reason}", url


def _is_ok(status, err):
    return err == "" and 200 <= status < 300


def _prefer_result(primary, secondary):
    """브라우저 UA 1차 결과와 감사 UA 교차 결과 중 더 정확한 판정을 고른다.
    - HTTP 응답(오류 없음) > 네트워크 오류
    - 일반 4xx/5xx > 봇차단 추정(401/403/429/999)
    """
    st, err, final = primary
    st2, err2, final2 = secondary
    if err and not err2:
        return secondary
    if err2:
        return primary
    if st in BLOCK_STATUSES and st2 not in BLOCK_STATUSES:
        return secondary
    return primary


def check_url_status(url, timeout=12.0):
    """브라우저 UA GET 기준 — 리다이렉트를 추적한 뒤 도착 응답의 최종 상태로 판정.
    Blogger(GSE) 등은 없는 글 URL에도 HEAD에 200(content-length 0)을 주고 GET에 404를
    주므로 HEAD는 쓰지 않는다 (HEAD 200 / GET 404 오탐 방지).
    브라우저 UA가 403/429 등으로 막히면 감사 UA GET으로 교차 확인한다.
    (CDC 등은 브라우저 UA를 403으로 막고 일반 UA에는 정상 200/404를 준다)
    반환: (status, err, final_url)"""
    primary = _http_once(url, "GET", timeout, ua=UA_BROWSER)
    if _is_ok(primary[0], primary[1]):
        return primary
    secondary = _http_once(url, "GET", timeout)
    if _is_ok(secondary[0], secondary[1]):
        return secondary
    return _prefer_result(primary, secondary)


def classify_status(status, err):
    if err or not status:
        return "FAIL"
    if 200 <= status < 300:
        return "OK"
    if status in (401, 403, 429, 999):
        return "WARN"
    return "FAIL"


def gate_links(gate, body, channel, skip_http, timeout, workers=4):
    img_urls = []
    for el in body.iter_elements():
        if el.tag == "img":
            src = (el.get("src") or el.get("data-src") or el.get("data-lazy-src") or "").strip()
            if src.startswith("http://") or src.startswith("https://"):
                img_urls.append(src)
    link_urls = []
    for el in body.iter_elements():
        if el.tag == "a":
            href = (el.get("href") or "").strip()
            if href.startswith("http://") or href.startswith("https://"):
                link_urls.append(href)
    img_urls = list(dict.fromkeys(img_urls))
    link_urls = list(dict.fromkeys(link_urls))

    # 외부 공식 출처(자사·SNS·이미지CDN 제외)
    source_links = sorted({u for u in link_urls if is_source_link(u)})
    if channel == "www":
        if len(source_links) < 1:
            gate.fail("외부 공식 출처 링크 0개 (www 기준 1개 이상 필수)")
        else:
            gate.info(f"외부 공식 출처 링크 {len(source_links)}개")

    if skip_http:
        gate.info("HTTP 점검 생략(--skip-http) — 링크·이미지 상태 미확인")
        return {"skipped": True, "img_total": len(img_urls), "link_total": len(link_urls),
                "img_bad": [], "link_bad": [], "link_warn": [], "redirects": [],
                "source_links": source_links}

    all_urls = img_urls + [u for u in link_urls if u not in img_urls]
    results = {}
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(check_url_status, u, timeout): u for u in all_urls}
        for fut in cf.as_completed(futs):
            u = futs[fut]
            try:
                results[u] = fut.result()
            except Exception as e:  # pragma: no cover
                results[u] = (0, f"{type(e).__name__}: {e}", u)

    img_bad, link_bad, link_warn, redirects = [], [], [], []
    for u in img_urls:
        st, err, final = results.get(u, (0, "no result", u))
        if not (err == "" and 200 <= st < 300):
            img_bad.append({"url": u, "status": st, "error": err, "final": final})

    for u in link_urls:
        st, err, final = results.get(u, (0, "no result", u))
        verdict = classify_status(st, err)
        if verdict == "FAIL":
            link_bad.append({"url": u, "status": st, "error": err, "final": final})
        elif verdict == "WARN":
            link_warn.append({"url": u, "status": st, "error": err, "final": final})
        elif final and final != u:
            redirects.append({"url": u, "final": final, "status": st})

    for b in img_bad:
        detail = f"HTTP {b['status']}" if not b["error"] else b["error"]
        if b.get("final") and b["final"] != b["url"]:
            detail += f" · 리다이렉트 최종: {b['final']}"
        gate.fail(f"이미지 비정상({detail}) — {b['url']}")
    for b in link_bad:
        detail = f"HTTP {b['status']}" if not b["error"] else b["error"]
        if b.get("final") and b["final"] != b["url"]:
            detail += f" · 리다이렉트 최종: {b['final']}"
        gate.fail(f"링크 오류({detail}) — {b['url']}")
    for w in link_warn:
        detail = f"HTTP {w['status']}" if not w["error"] else w["error"]
        if w.get("final") and w["final"] != w["url"]:
            detail += f" · 리다이렉트 최종: {w['final']}"
        gate.warn(f"링크 봇차단 의심({detail}) 별도 확인 필요 — {w['url']}")
    if redirects:
        sample = " / ".join(f"{r['url'][:90]} → {r['final'][:90]} (최종 HTTP {r['status']})"
                            for r in redirects[:3])
        gate.info(f"리다이렉트 후 최종 2xx 확인 {len(redirects)}건 — {sample}"
                  + (" ..." if len(redirects) > 3 else ""))

    ok_imgs = len(img_urls) - len(img_bad)
    ok_links = len(link_urls) - len(link_bad) - len(link_warn)
    gate.info(f"이미지 {ok_imgs}/{len(img_urls)} 200 · 링크 {ok_links}/{len(link_urls)} 200"
              f" · 링크 FAIL {len(link_bad)} · WARN {len(link_warn)}")
    return {"skipped": False, "img_total": len(img_urls), "link_total": len(link_urls),
            "img_bad": img_bad, "link_bad": link_bad, "link_warn": link_warn,
            "redirects": redirects, "source_links": source_links}


# ---------------------------------------------------------------------------
# Gate ④ 필수 요소
# ---------------------------------------------------------------------------
FAQ_Q_RE = re.compile(r"(?:^|\s)Q\s*[.):]\s*\S")
FAQ_A_RE = re.compile(r"(?:^|\s)A\s*[.):]\s*\S")


def gate_required(gate, body, text):
    faq_el = None
    disc_el = None
    for el in body.iter_elements():
        toks = [c.lower() for c in el.class_tokens] + ([el.get("id").lower()] if el.get("id") else [])
        for t in toks:
            if "faq" in t and faq_el is None:
                faq_el = t
            if ("disclaimer" in t or "면책" in t) and disc_el is None:
                disc_el = t
    faq_ok = faq_el is not None or bool(FAQ_Q_RE.search(text) and FAQ_A_RE.search(text))
    if not faq_ok:
        gate.fail("FAQ 누락 — Q./A. 쌍 또는 faq 섹션 없음")

    disc_ok = disc_el is not None or re.search(r"disclaimer|면책", text, re.I) is not None
    if not disc_ok:
        gate.fail("면책 박스 누락 — gq-disclaimer / disclaimer / 면책 없음")

    ai_ok = bool(AI_NOTICE_RE.search(text))
    if not ai_ok:
        gate.fail("AI 이미지 안내 누락 — AI image / AI-generated / AI 생성 1줄 없음")

    gate.info(f"FAQ {'OK' if faq_ok else '누락'}({'섹션 ' + faq_el if faq_el else 'Q./A.'}) · "
              f"면책 {'OK' if disc_ok else '누락'}({disc_el or 'text'}) · AI 안내 {'OK' if ai_ok else '누락'}")
    return {"faq": faq_ok, "disclaimer": disc_ok, "ai_notice": ai_ok}


# ---------------------------------------------------------------------------
# Gate ⑤ URL·언어·제목
# ---------------------------------------------------------------------------
def gate_url_lang(gate, url, channel, text, title):
    if url:
        slug = last_slug(url)
        if not slug:
            gate.fail(f"URL 에 슬러그 없음(홈/루트) — {url}")
        elif slug in DEFAULT_SLUGS:
            gate.fail(f"기본 슬러그 '{slug}' — SEO/퍼머링크 기본값, 고유 슬러그로 교체 필요")
        else:
            gate.info(f"슬러그 '{slug}'")
    else:
        gate.fail("URL 판별 불가 — --url 을 주거나 canonical/og:url 이 있는 HTML 을 넣으세요")

    if channel == "www":
        korean = HANGUL_RE.findall(text)
        if korean:
            uniq = list(dict.fromkeys(korean))
            gate.fail(f"본문 한글 노출 {len(korean)}건 — {', '.join(uniq[:8])}")
        if title:
            tk = HANGUL_RE.findall(title)
            if tk:
                gate.fail(f"제목 한글 노출 — {title[:80]}")
        if not title:
            gate.warn("제목(<title>/og:title) 없음")
        else:
            gate.info(f"제목: {title[:90]}")
        gate.info(f"본문 한글 {len(korean)}건")


# ---------------------------------------------------------------------------
# Gate ⑥ 분량 하한
# ---------------------------------------------------------------------------
def gate_volume(gate, channel, text, min_words=None, min_chars=None):
    rule = dict(VOLUME_RULES[channel])
    if rule["kind"] == "words" and min_words is not None:
        rule["min"] = min_words
    if rule["kind"] == "chars" and min_chars is not None:
        rule["min"] = min_chars

    words = len(text.split())
    chars_ns = len(re.sub(r"\s+", "", text))
    if rule["kind"] == "words":
        if words < rule["min"]:
            gate.fail(f"분량 부족: {words:,}단어 < 하한 {rule['min']:,}단어 (부족 {rule['min'] - words:,})")
        else:
            gate.info(f"분량 OK: {words:,}단어 (하한 {rule['min']:,}단어)")
    else:
        if chars_ns < rule["min"]:
            gate.fail(f"분량 부족: {chars_ns:,}자(공백 제외) < 하한 {rule['min']:,}자 (부족 {rule['min'] - chars_ns:,})")
        else:
            gate.info(f"분량 OK: {chars_ns:,}자(공백 제외) (하한 {rule['min']:,}자)")
    return {"words": words, "chars_no_space": chars_ns, "min": rule["min"], "kind": rule["kind"],
            "label": rule["label"]}


# ---------------------------------------------------------------------------
# 입력 읽기
# ---------------------------------------------------------------------------
def fetch_html(url, timeout=20.0, retries=3):
    """대상 URL 가져오기. Blogger 429/5xx 대비 백오프 재시도(UA 교대)."""
    import time as _time
    last = None
    for attempt in range(retries):
        ua = UA if attempt % 2 == 0 else UA_BROWSER
        req = urllib.request.Request(url, headers=_headers(ua))
        ctx = ssl.create_default_context()
        opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx))
        try:
            with opener.open(req, timeout=timeout) as resp:
                raw = resp.read()
                charset = resp.headers.get_content_charset() or "utf-8"
            try:
                return raw.decode(charset, "replace")
            except LookupError:
                return raw.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                _time.sleep(2 + attempt * 4)
                continue
            raise
        except Exception as e:
            last = e
            if attempt < retries - 1:
                _time.sleep(2 + attempt * 4)
                continue
            raise
    raise last  # pragma: no cover


# ---------------------------------------------------------------------------
# 본체
# ---------------------------------------------------------------------------
def run_check(args):
    channel = args.channel
    html_text = ""
    source_label = ""
    if not args.url and not args.file:
        print("--url 또는 --file 중 하나는 필요합니다.", file=sys.stderr)
        return 2
    if args.url and not args.file:
        source_label = args.url
        try:
            html_text = fetch_html(args.url, timeout=args.timeout + 8)
        except Exception as e:
            reason = getattr(e, "reason", None) or e
            msg = f"대상 URL 가져오기 실패: {type(e).__name__}: {reason}"
            out = {"target": {"url": args.url, "file": None, "channel": channel},
                   "verdict": "FAIL", "exit_code": 1, "fail_count": 1, "warn_count": 0,
                   "error": msg, "gates": [], "metrics": {}}
            if args.json:
                print(json.dumps(out, ensure_ascii=False, indent=2))
            else:
                print(f"[발행 전 6대 게이트 체크] channel={channel}")
                print(f"대상: {args.url}")
                print(f"FAIL  {msg}")
                print("판정: FAIL (exit 1) — 예약·발행 금지")
            return 1
    else:
        source_label = args.file
        try:
            with open(args.file, "r", encoding="utf-8", errors="replace") as f:
                html_text = f.read()
        except Exception as e:
            print(f"파일을 읽을 수 없음: {args.file} ({e})", file=sys.stderr)
            return 2

    doc = parse_html(html_text)
    canonical, og_url, title = extract_url_candidates(doc)
    url = normalize_url(args.url or canonical or og_url)

    body, body_src = find_body(doc, channel)
    text = node_text(body)

    g_images = Gate("images", "① 이미지·해상도")
    g_toc = Gate("toc", "② 목차 앵커·번호 1:1")
    g_links = Gate("links", "③ 링크·출처 HTTP 200")
    g_req = Gate("required", "④ 필수 요소(FAQ·면책·AI 라벨)")
    g_url = Gate("url_lang", "⑤ URL·언어·제목")
    g_vol = Gate("volume", "⑥ 분량 하한")

    gate_images(g_images, body, text, channel, args.strict, args.skip_http, args.timeout)
    gate_toc(g_toc, body, doc)
    http_info = gate_links(g_links, body, channel, args.skip_http, args.timeout)
    req_info = gate_required(g_req, body, text)
    gate_url_lang(g_url, url, channel, text, title)
    vol_info = gate_volume(g_vol, channel, text, args.min_words, args.min_chars)

    gates = [g_images, g_toc, g_links, g_req, g_url, g_vol]
    fail_count = sum(g.fail_count for g in gates)
    warn_count = sum(g.warn_count for g in gates)
    verdict = "FAIL" if fail_count else "PASS"
    exit_code = 1 if fail_count else 0

    hangul = HANGUL_RE.findall(text)
    metrics = {
        "url": url, "canonical": canonical, "og_url": og_url, "title": title,
        "body_source": body_src, "channel": channel,
        "words": vol_info["words"], "chars_no_space": vol_info["chars_no_space"],
        "volume_min": vol_info["min"], "volume_kind": vol_info["kind"],
        "hangul_count": len(hangul),
        "img_count": len([e for e in body.iter_elements() if e.tag == "img"]),
        "figcaption_count": len([e for e in body.iter_elements() if e.tag == "figcaption"]),
        "h2_count": len([e for e in body.iter_elements() if e.tag == "h2"]),
        "faq": req_info["faq"], "disclaimer": req_info["disclaimer"], "ai_notice": req_info["ai_notice"],
        "http_skipped": http_info["skipped"],
        "source_links_count": len(http_info["source_links"]),
    }

    if args.json:
        out = {
            "target": {"url": args.url, "file": args.file, "channel": channel},
            "url": url, "verdict": verdict, "exit_code": exit_code,
            "fail_count": fail_count, "warn_count": warn_count,
            "gates": [g.to_dict() for g in gates],
            "metrics": metrics,
            "http": {k: http_info[k] for k in ("skipped", "img_total", "link_total",
                                                "img_bad", "link_bad", "link_warn", "redirects",
                                                "source_links")},
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return exit_code

    # 텍스트 리포트
    print(f"[발행 전 6대 게이트 체크] channel={channel}")
    print(f"대상: {source_label}" + (f"  (URL: {url})" if url and args.file else ""))
    print(f"본문 추출: {body_src} · 본문 {metrics['words']:,}단어 / {metrics['chars_no_space']:,}자(공백 제외)")
    print("─" * 68)
    for g in gates:
        mark = {"PASS": "PASS", "WARN": "WARN", "FAIL": "FAIL"}[g.status]
        print(f"{g.title}  [{mark}]")
        for f in g.findings:
            tag = {"FAIL": "FAIL", "WARN": "WARN", "INFO": "  · "}[f["level"]]
            print(f"   [{tag}] {f['message']}" if f["level"] != "INFO" else f"   · {f['message']}")
    print("─" * 68)
    if exit_code == 0:
        print(f"판정: PASS (FAIL 0 · WARN {warn_count}) → 예약·발행 가능 (exit 0)")
    else:
        print(f"판정: FAIL (FAIL {fail_count} · WARN {warn_count}) → 예약·발행 금지 (exit 1)")
    return exit_code


def main(argv=None):
    p = argparse.ArgumentParser(
        description="발행·예약 전 6대 게이트 강제 체크 (stdlib only). FAIL 1건 이상이면 exit 1.")
    p.add_argument("--url", help="공개 글 URL (가져와서 검사). --file 과 함께 주면 그 파일의 페이지 URL로 사용")
    p.add_argument("--file", help="저장된 HTML 파일 경로")
    p.add_argument("--channel", choices=["www", "blogger-ko", "tistory", "naver"], default="www",
                   help="채널 (기본 www)")
    p.add_argument("--min-words", type=int, default=None,
                   help="www 단어 하한 override (기본 1800)")
    p.add_argument("--min-chars", type=int, default=None,
                   help="국문 채널 공백 제외 글자 하한 override (blogger-ko/tistory 1500, naver 1200)")
    p.add_argument("--skip-http", action="store_true",
                   help="③ 링크·이미지 HTTP 실측 생략(외부 출처 개수는 HTML로 확인)")
    p.add_argument("--strict", action="store_true",
                   help="엄격 모드: figcaption 0개를 WARN 대신 FAIL")
    p.add_argument("--timeout", type=float, default=12.0, help="HTTP 확인 타임아웃(초, 기본 12)")
    p.add_argument("--json", action="store_true", help="JSON 결과 출력")
    args = p.parse_args(argv)
    return run_check(args)


if __name__ == "__main__":
    sys.exit(main())
