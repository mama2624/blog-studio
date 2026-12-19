#!/usr/bin/env python3
"""전 블로그(구글 5 + 티스토리 3) 공개 글 본문 이미지·링크 HTTP 상태 전수 점검.

지연님 지시(2026-12-19): "블로그 글 전수 조사해서 … 교차 검증해서 제대로 수정해"
+ "발행/수정 직후 공개 URL 본문 이미지·내부링크·외부링크 HTTP 200 전수 확인 필수".

하는 일
  1. 사이트맵(``/sitemap.xml``, Blogger 는 ``?page=N`` 페이징 포함)에서 공개 글 URL 전체를 모은다.
  2. 각 글의 공개 HTML 을 받아 본문 영역(Blogger: ``div.post-body`` / Tistory: ``div.contents_style``)만 잘라
     ``<img>`` 의 src 와 ``<a>`` 의 href 를 모은다(스킨 공통 UI 링크는 본문 밖이라 자연히 빠진다).
  3. 모든 URL(이미지·내부링크·외부링크)의 HTTP 상태를 확인한다.
     - 2xx → OK
     - 403/429 → '확인 보류(차단)' 로 따로 분류(고장으로 단정하지 않음)
     - 400/404/410/5xx/연결실패 → 오류
     - 다른 페이지로 리다이렉트된 링크는 ``redirect_to`` 로 기록(내용이 바뀐 링크 점검용)
  4. 내부링크(골드퀸 8개 블로그 도메인)는 사이트맵 글 목록과 대조해 슬러그 잘림 등 존재하지 않는 글을 찾고,
     추정 정상 슬러그(접두사 일치·유사도)를 후보로 붙인다.
  5. 결과를 JSON 으로 저장하고 요약 표를 출력한다.

사용 예
  python3 tools/check_blog_links.py                       # 8곳 전수 점검 → reports/blog-link-audit-YYYYMMDD-HHMM.json
  python3 tools/check_blog_links.py --blogs www,glow     # 일부만
  python3 tools/check_blog_links.py --no-http             # URL 수집·내부링크 대조만(HTTP 점검 생략)
  python3 tools/check_blog_links.py --cache-dir /tmp/cache --jobs 6 --link-jobs 8
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import difflib
import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.parse as up
from html.parser import HTMLParser

try:
    import requests
except Exception:  # pragma: no cover
    requests = None

UA = "Mozilla/5.0 (compatible; blog-audit/1.0; +https://www.gold-queen.com)"
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "ko-KR,ko;q=0.9,en;q=0.8",
}

# 지연님 블로그 8곳 (2026-12-19 기준)
BLOGS = {
    "www":  {"host": "www.gold-queen.com",  "kind": "blogger", "label": "구글 영문 Daily Health & Pain Guide"},
    "glow": {"host": "glow.gold-queen.com", "kind": "blogger", "label": "구글 영문 K-Glow & Wellness"},
    "sub":  {"host": "sub.gold-queen.com",  "kind": "blogger", "label": "구글 부자닷컴"},
    "1sub": {"host": "1sub.gold-queen.com", "kind": "blogger", "label": "구글 골드퀸 블로그(연예·패션)"},
    "pick": {"host": "pick.gold-queen.com", "kind": "blogger", "label": "구글 골드퀸 추천템(쿠팡)"},
    "blog": {"host": "blog.gold-queen.com", "kind": "tistory", "label": "티스토리 blog"},
    "gq":   {"host": "gq.gold-queen.com",   "kind": "tistory", "label": "티스토리 gq"},
    "in":   {"host": "in.gold-queen.com",   "kind": "tistory", "label": "티스토리 in"},
}
ALL_HOSTS = {v["host"] for v in BLOGS.values()}
# 1sub 는 Google 봇 차단('sorry' 429)이 잦아 느리게 요청한다.
BLOG_MIN_INTERVAL = {"1sub": 3.0, "www": 2.0, "glow": 2.0, "sub": 2.0, "pick": 2.0,
                     "blog": 0.0, "gq": 0.0, "in": 0.0}
BLOG_JOBS = {"1sub": 1, "www": 1, "glow": 1, "sub": 1, "pick": 1,
             "blog": 6, "gq": 6, "in": 6}

# 본문 안에 있어도 점검 대상이 아닌 공유·댓글·라벨·피드 등 UI 성격 링크
UI_LINK_RE = re.compile(
    r"(blogger\.com/share|facebook\.com/sharer|twitter\.com/intent|x\.com/intent|"
    r"pinterest\.com/pin/create|api\.whatsapp\.com/send|plus\.google\.com/share|"
    r"buzz\.blogger\.com|www\.blogger\.com/|blogger\.com/profile|"
    r"/search/label/|/search\?|showComment=|#comment|comment-form|"
    r"sharer\.pinterest\.com|band\.us/share|share\.naver\.com|"
    r"tistory\.com/(manage|admin|toolbar)|"
    r"feedburner|feeds/posts/default|/rss(\?|$))"
)
IMG_SKIP_PREFIX = ("data:", "blob:", "about:")


class RateLimiter:
    """호스트별 최소 요청 간격을 지키게 하는 간단한 레이트 리미터."""

    def __init__(self, min_interval: float):
        self.min_interval = max(0.0, min_interval)
        self.lock = threading.Lock()
        self.last = 0.0

    def wait(self):
        if self.min_interval <= 0:
            return
        with self.lock:
            now = time.monotonic()
            gap = self.last + self.min_interval - now
            if gap > 0:
                time.sleep(gap)
            self.last = time.monotonic()


class BodyParser(HTMLParser):
    """본문 컨테이너(Blogger div.post-body / Tistory div.contents_style)만 잘라 img·a 를 모은다."""

    def __init__(self, kind: str):
        super().__init__(convert_charrefs=True)
        self.kind = kind
        self.depth = 0
        self.found = False
        self.tag_stack = []
        self.images = []  # {src, alt}
        self.links = []   # {href, text}
        self._a = None
        self._a_tag_depth = 0

    def _is_body(self, tag, attrs):
        if tag != "div":
            return False
        d = {k.lower(): (v or "") for k, v in attrs}
        cls = d.get("class", "")
        if self.kind == "blogger":
            return "post-body" in cls
        return ("contents_style" in cls or "article_view" in cls
                or d.get("id") == "article-view" or "entry-content" in cls)

    def handle_starttag(self, tag, attrs):
        if not self.found:
            if self._is_body(tag, attrs):
                self.found = True
                self.depth = 1
            return
        if tag == "div":
            self.depth += 1
        if tag == "img":
            d = {k.lower(): (v or "") for k, v in attrs}
            src = d.get("src") or ""
            if not src or src.startswith("data:"):
                src = d.get("data-src") or d.get("data-original") or d.get("data-lazy-src") or src
            self.images.append({"src": src, "alt": d.get("alt", ""), "srcset": d.get("srcset", "")})
        if tag == "a":
            d = {k.lower(): (v or "") for k, v in attrs}
            self._a = {"href": d.get("href", ""), "text": ""}
            self._a_tag_depth = 1
        elif self._a is not None:
            self._a_tag_depth += 1

    def handle_endtag(self, tag):
        if not self.found:
            return
        if tag == "div":
            self.depth -= 1
            if self.depth <= 0:
                self.found = True
                self.closed = True
                self.depth = 0
                # 본문 종료 후에도 플래그 유지(추가 수집 중단)
                self._ended = True
        if self._a is not None:
            if self._a_tag_depth <= 1:
                self.links.append(self._a)
                self._a = None
                self._a_tag_depth = 0
            else:
                self._a_tag_depth -= 1

    def handle_data(self, data):
        if self.found and not getattr(self, "_ended", False) and self._a is not None:
            if len(self._a["text"]) < 200:
                self._a["text"] += data

    def handle_startendtag(self, tag, attrs):
        # <img ... /> 처럼 스스로 닫히는 태그
        if self.found and not getattr(self, "_ended", False) and tag == "img":
            d = {k.lower(): (v or "") for k, v in attrs}
            src = d.get("src") or ""
            if not src or src.startswith("data:"):
                src = d.get("data-src") or d.get("data-original") or d.get("data-lazy-src") or src
            self.images.append({"src": src, "alt": d.get("alt", ""), "srcset": d.get("srcset", "")})


# BodyParser: 본문 div 가 닫힌 뒤에는 수집을 멈춘다.
def _patch_end(bp: BodyParser):
    orig = bp.handle_endtag

    def wrapped(tag):
        if getattr(bp, "_ended", False):
            return
        orig(tag)
    bp.handle_endtag = wrapped
    return bp


def make_session():
    s = requests.Session()
    s.headers.update(HEADERS)
    return s


def http_get(session, url, timeout=30, rate=None, retries=3):
    """돌려줌: dict(status, final_url, error, retried)"""
    last = None
    for attempt in range(retries):
        if rate:
            rate.wait()
        try:
            r = session.get(url, timeout=timeout, allow_redirects=True, stream=True)
            code = r.status_code
            final = r.url
            r.close()
            # Google 'sorry' 차단은 302→429 로 온다
            if code == 429 or "google.com/sorry" in final:
                last = {"status": 429, "final_url": final, "error": "rate-limit"}
                time.sleep(8 * (attempt + 1))
                continue
            return {"status": code, "final_url": final, "error": None}
        except requests.exceptions.Timeout:
            last = {"status": None, "final_url": url, "error": "timeout"}
        except requests.exceptions.ConnectionError as e:
            last = {"status": None, "final_url": url, "error": "connection: %s" % str(e)[:120]}
        except Exception as e:  # noqa
            last = {"status": None, "final_url": url, "error": "%s: %s" % (type(e).__name__, str(e)[:120])}
        time.sleep(1.5 * (attempt + 1))
    return last or {"status": None, "final_url": url, "error": "unknown"}


def collect_sitemap_urls(session, name, cfg, rate=None):
    """사이트맵에서 글 URL 전체 수집. (post_urls, other_urls) 반환."""
    host = cfg["host"]
    kind = cfg["kind"]
    locs = []
    seen = set()
    page = 1
    while page <= 60:  # 안전 상한
        url = "https://%s/sitemap.xml" % host
        if page > 1:
            url += "?page=%d" % page
        res = http_get(session, url, timeout=40, rate=rate, retries=4)
        if res["status"] != 200:
            if page == 1:
                raise RuntimeError("sitemap fetch failed for %s: %s" % (name, res))
            break
        r = session.get(url, timeout=40)
        body = r.text
        found = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body)
        new = [u for u in found if u not in seen]
        if not new:
            break
        for u in new:
            seen.add(u)
            locs.append(u)
        if kind != "blogger":
            break
        page += 1
    post_urls, other = [], []
    for u in locs:
        path = up.urlsplit(u).path
        if kind == "blogger":
            if re.search(r"/\d{4}/\d{2}/[^/]+\.html?$", path):
                post_urls.append(u)
            else:
                other.append(u)
        else:
            if "/entry/" in path:
                post_urls.append(u)
            else:
                other.append(u)
    return post_urls, other


def norm_key(url):
    """비교용 정규화 키: 소문자 호스트 + URL 디코딩한 경로(끝 슬래시 제거)."""
    p = up.urlsplit(url)
    host = p.netloc.lower()
    if host.startswith("www.") and host[4:] in ALL_HOSTS:
        host = host[4:]
    path = up.unquote(p.path or "/").rstrip("/") or "/"
    return host + path


def clean_url(raw, base):
    if raw is None:
        return None
    s = raw.strip()
    if not s:
        return None
    low = s.lower()
    if low.startswith(IMG_SKIP_PREFIX) or low.startswith("javascript:") or low.startswith("mailto:") or low.startswith("tel:"):
        return None
    if s.startswith("#"):
        return None
    s = s.replace(" ", "%20").replace("\n", "").replace("\t", "")
    # HTMLParser 가 &amp; 를 이미 풀어 주지만 이중 인코딩 방어
    s = s.replace("&amp;", "&")
    absu = up.urljoin(base, s)
    if not absu.startswith("http"):
        return None
    return absu


def extract_post(html, kind, base_url):
    bp = _patch_end(BodyParser(kind))
    try:
        bp.feed(html)
    except Exception:
        pass
    bp._ended = True
    title = ""
    m = re.search(r"<meta[^>]+property=['\"]og:title['\"][^>]+content=['\"]([^'\"]*)['\"]", html)
    if m:
        title = m.group(1)
    if not title:
        m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S)
        if m:
            title = re.sub(r"\s+", " ", m.group(1)).strip()
    return bp, title


def base_slug_candidates(broken_key, all_keys_by_host):
    """깨진 내부 글 URL 에 대해 추정 정상 슬러그 후보(접두사 일치·유사도)를 돌려준다."""
    host, _, path = broken_key.partition("/")
    path = "/" + path
    keys = all_keys_by_host.get(host, [])
    leaf = path.rstrip("/").split("/")[-1]
    leaf_noext = re.sub(r"\.html?$", "", leaf)
    scored = []
    for k in keys:
        kpath = "/" + k.partition("/")[2]
        kleaf = kpath.rstrip("/").split("/")[-1]
        kleaf_noext = re.sub(r"\.html?$", "", kleaf)
        if kleaf_noext == leaf_noext:
            r = 1.0
        elif kleaf_noext.startswith(leaf_noext) or leaf_noext.startswith(kleaf_noext):
            r = 0.92 - abs(len(kleaf_noext) - len(leaf_noext)) * 0.001
        else:
            r = difflib.SequenceMatcher(None, leaf_noext, kleaf_noext).ratio()
        if r >= 0.62:
            scored.append((r, k))
    scored.sort(key=lambda t: (-t[0], len(t[1])))
    return ["https://" + k for _, k in scored[:3]]


def main():
    ap = argparse.ArgumentParser(description="전 블로그 공개 글 본문 이미지·링크 HTTP 200 전수 점검")
    ap.add_argument("--blogs", default="all", help="쉼표 구분(www,glow,sub,1sub,pick,blog,gq,in) 또는 all")
    ap.add_argument("--out", default=None, help="JSON 결과 저장 경로")
    ap.add_argument("--cache-dir", default=None, help="받은 글 HTML 캐시 디렉터리(있으면 재사용)")
    ap.add_argument("--jobs", type=int, default=None, help="글 페이지 동시 요청 수(기본: 블로그별)")
    ap.add_argument("--link-jobs", type=int, default=8, help="URL 상태 확인 동시 수")
    ap.add_argument("--no-http", action="store_true", help="URL 수집·내부링크 대조만 하고 HTTP 상태는 확인하지 않음")
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--limit", type=int, default=0, help="디버그: 블로그당 앞 N개 글만")
    ap.add_argument("--state-file", default=None, help="URL HTTP 결과 캐시(JSON). 있으면 재사용·이어하기")
    ap.add_argument("--state-ttl", type=int, default=21600, help="state-file 결과 재사용 유효시간(초, 기본 6시간)")
    args = ap.parse_args()

    names = list(BLOGS) if args.blogs == "all" else [b.strip() for b in args.blogs.split(",") if b.strip()]
    for n in names:
        if n not in BLOGS:
            raise SystemExit("알 수 없는 블로그 키: %s (가능: %s)" % (n, ",".join(BLOGS)))

    if requests is None:
        raise SystemExit("requests 모듈이 필요합니다 (pip install requests)")
    session = make_session()
    cache_dir = args.cache_dir
    if cache_dir:
        os.makedirs(cache_dir, exist_ok=True)

    report = {
        "generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "blogs": {},
        "posts": {},
        "findings": [],
        "deferred": [],
        "redirects": [],
    }
    all_keys_by_host = {}
    url_meta = {}  # url -> list of {blog, post, kind, alt/text}

    per_blog_data = {}
    for name in names:
        cfg = BLOGS[name]
        rate = RateLimiter(BLOG_MIN_INTERVAL.get(name, 0.0))
        t0 = time.time()
        print("[%s] 사이트맵 수집…" % name, file=sys.stderr)
        post_urls, other = collect_sitemap_urls(session, name, cfg, rate=RateLimiter(1.0 if name == "1sub" else 0))
        if args.limit:
            post_urls = post_urls[: args.limit]
        all_keys_by_host.setdefault(cfg["host"], []).extend(norm_key(u) for u in post_urls)
        print("[%s] 글 %d개 (기타 URL %d개)" % (name, len(post_urls), len(other)), file=sys.stderr)

        jobs = args.jobs or BLOG_JOBS.get(name, 4)
        pages = {}

        body_markers = ("post-body",) if cfg["kind"] == "blogger" else ("contents_style", "article-view", "entry-content")

        def valid_html(h):
            return bool(h) and any(m in h for m in body_markers) and "google.com/sorry" not in h[:5000]

        import collections as _c
        _legacy = [re.sub(r"[^A-Za-z0-9._-]", "_", u.split("/", 3)[-1])[:180] for u in post_urls]
        _legacy_count = _c.Counter(_legacy)

        def fetch_one(u):
            fn = None
            if cache_dir:
                # 파일명은 해시 접미사로 유일하게(긴 한글 슬러그 잘림 충돌 방지). 예전 이름도 충돌 없는 경우만 재사용.
                h = hashlib.md5(u.encode("utf-8")).hexdigest()[:8]
                fn = os.path.join(cache_dir, name + "__" + re.sub(r"[^A-Za-z0-9._-]", "_", u.split("/", 3)[-1])[:150] + "__" + h + ".html")
                legacy_base = name + "__" + re.sub(r"[^A-Za-z0-9._-]", "_", u.split("/", 3)[-1])[:180] + ".html"
                legacy_fn = os.path.join(cache_dir, legacy_base)
                cand_fns = [fn]
                if _legacy_count.get(legacy_base[len(name) + 2:-5], 0) == 1:
                    cand_fns.append(legacy_fn)
                for cf in cand_fns:
                    if os.path.exists(cf) and os.path.getsize(cf) > 2000:
                        try:
                            ch = open(cf, encoding="utf-8", errors="replace").read()
                            if valid_html(ch):
                                return u, 200, ch, None
                        except Exception:
                            pass
            status, html, err = None, None, None
            for attempt in range(6):
                rate.wait()
                try:
                    r = session.get(u, timeout=args.timeout)
                    status = r.status_code
                    if status == 429 or "google.com/sorry" in r.url:
                        status = 429
                        err = "rate-limit"
                        time.sleep(8 * (attempt + 1))
                        continue
                    if status == 200 and not valid_html(r.text):
                        # 200 처럼 보이지만 본문 마커가 없는 차단·오류 페이지
                        status, err = 429, "blocked/empty-page"
                        time.sleep(10 * (attempt + 1))
                        continue
                    html = r.text if status == 200 else None
                    err = None if status == 200 else ("HTTP %s" % status)
                    break
                except Exception as e:  # noqa
                    status, err = None, "%s: %s" % (type(e).__name__, str(e)[:120])
                    time.sleep(2 * (attempt + 1))
            if fn and html and valid_html(html):
                try:
                    with open(fn, "w", encoding="utf-8") as fp:
                        fp.write(html)
                except Exception:
                    pass
            return u, status, html, err

        with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
            for u, status, html, err in ex.map(fetch_one, post_urls):
                pages[u] = {"status": status, "html": html, "error": err}
                if status != 200:
                    print("  ! 글 페이지 오류 %s %s %s" % (status, u, err or ""), file=sys.stderr)

        images_n = links_n = 0
        posts_failed = 0
        for u in post_urls:
            pg = pages[u]
            rec = {"blog": name, "url": u, "page_status": pg["status"], "title": "", "images": [], "links": []}
            report["posts"][u] = rec
            if pg["status"] != 200 or not pg["html"]:
                posts_failed += 1
                report["findings"].append({
                    "blog": name, "post_url": u, "post_title": "", "type": "post_page",
                    "url": u, "status": pg["status"], "reason": pg.get("error") or "글 페이지 비정상",
                })
                continue
            bp, title = extract_post(pg["html"], cfg["kind"], u)
            rec["title"] = title
            rec["body_found"] = bool(bp.found)
            seen_img = set()
            for im in bp.images:
                cu = clean_url(im["src"], u)
                if not cu:
                    continue
                if cu in seen_img:
                    continue
                seen_img.add(cu)
                rec["images"].append({"url": cu, "alt": im.get("alt", "")})
                url_meta.setdefault(cu, []).append({"blog": name, "post": u, "kind": "image", "text": im.get("alt", "")})
            seen_a = set()
            for a in bp.links:
                cu = clean_url(a["href"], u)
                if not cu:
                    continue
                if UI_LINK_RE.search(cu):
                    continue
                if cu in seen_a:
                    continue
                seen_a.add(cu)
                rec["links"].append({"url": cu, "text": (a.get("text") or "").strip()[:120]})
                kind_ = "internal_link" if up.urlsplit(cu).netloc.lower() in ALL_HOSTS else "external_link"
                url_meta.setdefault(cu, []).append({"blog": name, "post": u, "kind": kind_, "text": (a.get("text") or "").strip()[:120]})
            images_n += len(rec["images"])
            links_n += len(rec["links"])

        per_blog_data[name] = {
            "host": cfg["host"], "kind": cfg["kind"], "label": cfg["label"],
            "post_count": len(post_urls), "pages_failed": posts_failed,
            "images": images_n, "links": links_n,
            "sitemap_other_urls": other,
            "elapsed_sec": round(time.time() - t0, 1),
        }
        print("[%s] 완료: 글 %d · 이미지 %d · 링크 %d · 실패 %d (%.1fs)" % (
            name, len(post_urls), images_n, links_n, posts_failed, time.time() - t0), file=sys.stderr)

    # ------ 내부링크 존재 대조 ------
    post_status_by_key = {}
    for u, rec in report["posts"].items():
        post_status_by_key[norm_key(u)] = rec.get("page_status")
    internal_missing = []
    missing_urls = set()
    for url, metas in url_meta.items():
        for m in metas:
            if m["kind"] != "internal_link":
                continue
            p = up.urlsplit(url)
            host = p.netloc.lower()
            key = norm_key(url)
            # 글 URL 모양(숫자/월 또는 /entry/)이 아니면 존재 대조 생략(허브·고정페이지 등)
            is_post_like = ("/entry/" in p.path) or bool(re.search(r"/\d{4}/\d{2}/[^/]+\.html?$", p.path))
            if is_post_like and key not in set(all_keys_by_host.get(host, [])):
                internal_missing.append((url, m))
                missing_urls.add(url)

    # 내부 글 링크가 이미 수집(점검)한 글 URL 이면 그 글 페이지의 상태를 그대로 쓴다(같은 블로그를 또 두드리지 않음)
    pre_resolved = {}
    for url in url_meta:
        if up.urlsplit(url).netloc.lower() in ALL_HOSTS:
            k = norm_key(url)
            if k in post_status_by_key:
                st = post_status_by_key[k]
                pre_resolved[url] = {"status": st, "final_url": url, "error": None if st == 200 else "HTTP %s" % st}

    # ------ HTTP 상태 확인 ------
    http_results = {}
    state = {}
    if args.state_file and os.path.exists(args.state_file):
        try:
            state = json.load(open(args.state_file, encoding="utf-8"))
        except Exception:
            state = {}
    if not args.no_http:
        unique_urls = sorted(url_meta)
        now_ts = time.time()
        for u, res in pre_resolved.items():
            http_results[u] = res
        todo = []
        for u in unique_urls:
            if u in pre_resolved:
                continue
            st = state.get(u)
            if st and (now_ts - st.get("ts", 0)) < args.state_ttl and not (st.get("status") in (None, 429) or st.get("error") == "rate-limit"):
                http_results[u] = st
            else:
                todo.append(u)
        print("URL 상태 확인: 전체 %d개 · 글URL확정 %d · 캐시 %d · 남은 %d (동시 %d)" % (
            len(unique_urls), len(pre_resolved), len(unique_urls) - len(pre_resolved) - len(todo), len(todo), args.link_jobs), file=sys.stderr)
        done = [0]
        lock = threading.Lock()
        t0 = time.time()

        def save_state():
            if not args.state_file:
                return
            tmp = args.state_file + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fp:
                json.dump(state, fp, ensure_ascii=False)
            os.replace(tmp, args.state_file)

        def check_one(u):
            res = http_get(session, u, timeout=20, rate=None, retries=2)
            res["ts"] = time.time()
            with lock:
                state[u] = res
                done[0] += 1
                if done[0] % 100 == 0:
                    print("  … %d/%d (%.0fs)" % (done[0], len(todo), time.time() - t0), file=sys.stderr)
                    save_state()
            return u, res

        try:
            with cf.ThreadPoolExecutor(max_workers=args.link_jobs) as ex:
                for u, res in ex.map(check_one, todo):
                    http_results[u] = res
        finally:
            save_state()
    else:
        http_results = {u: {"status": None, "final_url": u, "error": "skipped"} for u in url_meta}

    def classify(u, res):
        st = res.get("status")
        if res.get("error") == "skipped":
            return "skipped"
        if st is not None and 200 <= st < 300:
            return "ok"
        if st in (403, 429):
            return "deferred"
        if st is None:
            return "error"
        return "error"

    # ------ 결과 정리 ------
    for u, metas in sorted(url_meta.items()):
        res = http_results.get(u, {"status": None, "final_url": u, "error": "no-result"})
        st = res.get("status")
        final = res.get("final_url") or u
        cls = classify(u, res)
        # 리다이렉트로 경로가 바뀐 링크(내용이 다른 페이지로 튄 경우 점검)
        redirected = False
        try:
            a, b = up.urlsplit(u), up.urlsplit(final)
            if (a.path.rstrip("/").lower() != b.path.rstrip("/").lower()) or (a.netloc.lower().replace("www.", "") != b.netloc.lower().replace("www.", "")):
                redirected = True
        except Exception:
            pass
        if cls == "deferred":
            if u in missing_urls:
                continue
            for m in metas:
                report["deferred"].append({
                    "blog": m["blog"], "post_url": m["post"], "post_title": report["posts"].get(m["post"], {}).get("title", ""),
                    "type": m["kind"], "url": u, "status": st, "text": m.get("text", ""),
                })
        elif cls == "error":
            if u in missing_urls:
                continue
            for m in metas:
                report["findings"].append({
                    "blog": m["blog"], "post_url": m["post"], "post_title": report["posts"].get(m["post"], {}).get("title", ""),
                    "type": m["kind"], "url": u, "status": st, "reason": res.get("error") or ("HTTP %s" % st),
                    "text": m.get("text", ""), "redirect_to": final if redirected else None,
                })
        if redirected and cls in ("ok", "deferred", "skipped") and u not in pre_resolved:
            for m in metas:
                report["redirects"].append({
                    "blog": m["blog"], "post_url": m["post"], "post_title": report["posts"].get(m["post"], {}).get("title", ""),
                    "type": m["kind"], "url": u, "status": st, "redirect_to": final, "text": m.get("text", ""),
                })

    for u, m in internal_missing:
        report["findings"].append({
            "blog": m["blog"], "post_url": m["post"], "post_title": report["posts"].get(m["post"], {}).get("title", ""),
            "type": "internal_link_missing", "url": u,
            "status": http_results.get(u, {}).get("status"),
            "reason": "사이트맵 글 목록에 없음(슬러그 잘림 등 추정)",
            "text": m.get("text", ""),
            "candidates": base_slug_candidates(norm_key(u), all_keys_by_host),
        })

    # 요약
    for name in names:
        d = per_blog_data[name]
        f = [x for x in report["findings"] if x["blog"] == name]
        dfr = [x for x in report["deferred"] if x["blog"] == name]
        d["findings"] = len(f)
        d["deferred"] = len(dfr)
        d["findings_by_type"] = {}
        for x in f:
            d["findings_by_type"][x["type"]] = d["findings_by_type"].get(x["type"], 0) + 1
        report["blogs"][name] = d

    # posts 의 images/links 는 커지므로 findings 와 중복이지만 유지(재검증에 필요)
    out = args.out or ("reports/blog-link-audit-%s.json" % dt.datetime.now().strftime("%Y%m%d-%H%M"))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fp:
        json.dump(report, fp, ensure_ascii=False, indent=1)
    print("\n=== 요약 ===")
    print("%-6s %6s %6s %8s %8s %8s %8s %8s" % ("blog", "posts", "err", "images", "links", "errors", "deferred", "redir"))
    for name in names:
        d = report["blogs"][name]
        rn = len([x for x in report["redirects"] if x["blog"] == name])
        print("%-6s %6d %6d %8d %8d %8d %8d %8d" % (
            name, d["post_count"], d["pages_failed"], d["images"], d["links"], d["findings"], d["deferred"], rn))
    print("JSON:", out)


if __name__ == "__main__":
    main()
