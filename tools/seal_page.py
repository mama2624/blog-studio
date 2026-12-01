#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTML 한 장을 잠긴 페이지로 만든다 — 본문 전체를 AES-256-GCM 으로 암호화.

  python3 tools/seal_page.py .src/블로그-작업현황.html 블로그-작업현황.html

· 원본 HTML 전문을 암호화해 base64 로만 싣는다 — 평문은 소스에 남지 않는다.
· 비밀번호 → PBKDF2-SHA256 600,000회 → AES-256-GCM → 복호화되면 document.write 로 그린다.
· 같은 탭에서 새로고침하면 sessionStorage 의 열쇠로 다시 묻지 않는다(탭을 닫으면 사라진다).
· 잠근 뒤 화면 오른쪽 아래 '🔄 새로고침'(캐시 우회) · '🔒 잠그기' 버튼을 함께 붙인다.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seal_lib  # noqa: E402

TEMPLATE = """<!doctype html>
<html lang="ko"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="referrer" content="no-referrer">
<title>🔒 잠긴 페이지</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%94%92%3C/text%3E%3C/svg%3E">
<style>
  :root{ --bg:#0b0b0c; --card:#141517; --line:#2a2b2f; --ink:#f5f5f5; --dim:#9a9a9a; --accent:#ff6b00; --err:#ff6b6b; }
  *{box-sizing:border-box}
  html,body{margin:0;height:100%}
  body{background:var(--bg);color:var(--ink);display:flex;align-items:center;justify-content:center;
    padding:24px;font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif;
    -webkit-text-size-adjust:100%}
  .card{width:100%;max-width:380px;background:var(--card);border:1px solid var(--line);border-radius:18px;
    padding:28px 22px 22px;text-align:center;box-shadow:0 18px 50px rgba(0,0,0,.45)}
  .mark{font-size:34px;line-height:1;margin-bottom:14px}
  h1{margin:0 0 8px;font-size:19px;font-weight:700;letter-spacing:-.02em}
  p{margin:0 0 18px;color:var(--dim);font-size:13.5px;line-height:1.6;word-break:keep-all}
  form{display:flex;flex-direction:column;gap:10px}
  input{width:100%;padding:15px 16px;border-radius:12px;border:1px solid var(--line);background:#0e0f11;
    color:#fff;font-size:17px;letter-spacing:.12em;text-align:center}
  input:focus{outline:none;border-color:var(--accent)}
  button{width:100%;padding:15px 18px;border-radius:12px;border:0;background:var(--accent);color:#12100c;
    font-size:15.5px;font-weight:800;cursor:pointer}
  button:disabled{opacity:.6;cursor:default}
  .err{color:var(--err);font-size:13px;min-height:20px;margin:12px 0 0;line-height:1.45}
  .foot{margin:14px 0 0;color:#6f6f75;font-size:11.5px;line-height:1.5}
  @media (max-width:380px){ .card{padding:22px 16px 18px} h1{font-size:17px} }
</style></head>
<body>
<div class="card">
  <div class="mark">🔒</div>
  <h1>잠긴 페이지</h1>
  <p>비밀번호를 넣으면 열립니다.<br>이 탭에서는 새로고침해도 다시 묻지 않습니다.</p>
  <form id="f" autocomplete="off" novalidate>
    <input id="pw" type="password" inputmode="numeric" maxlength="24" placeholder="비밀번호"
           autocomplete="off" spellcheck="false" aria-label="비밀번호" autofocus>
    <button id="go" type="submit">열기</button>
  </form>
  <p class="err" id="err" role="alert"></p>
  <p class="foot">AES-256-GCM · PBKDF2-SHA256 (600,000회)<br>비밀번호와 열쇠는 서버에 보내지 않습니다</p>
</div>
<script>
(function () {
  "use strict";
  var SALT = "__SALT__", IV = "__IV__", ITERS = __ITERS__, PAYLOAD = "__PAYLOAD__";
  var K = "bs.page.key." + SALT.slice(0, 10);
  var busy = false;
  var $ = function (s) { return document.querySelector(s); };

  function b64b(s) {
    var bin = atob(s), u8 = new Uint8Array(bin.length), i;
    for (i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    return u8;
  }
  function b64s(u8) {
    var out = "", i;
    for (i = 0; i < u8.length; i++) out += String.fromCharCode(u8[i]);
    return btoa(out);
  }
  function say(msg) { var e = $("#err"); if (e) e.textContent = msg || ""; }
  function state(on, label) {
    busy = on;
    var go = $("#go"), pw = $("#pw");
    if (go) { go.disabled = on; go.textContent = label || (on ? "여는 중…" : "열기"); }
    if (pw) pw.disabled = on;
  }
  function derive(pw) {
    return crypto.subtle.importKey("raw", new TextEncoder().encode(pw), "PBKDF2", false, ["deriveKey"])
      .then(function (base) {
        return crypto.subtle.deriveKey(
          { name: "PBKDF2", salt: b64b(SALT), iterations: ITERS, hash: "SHA-256" },
          base, { name: "AES-GCM", length: 256 }, true, ["decrypt"]);
      });
  }
  function open_(key) {
    return crypto.subtle.decrypt({ name: "AES-GCM", iv: b64b(IV) }, key, b64b(PAYLOAD));
  }
  function render(buf) {
    var html = new TextDecoder().decode(new Uint8Array(buf));
    var go = function () {
      document.open(); document.write(html); document.close();
      lockButton();
    };
    /* 문서가 아직 로딩 중이면 document.write 가 '본문 교체'가 아니라 '현재 위치에 삽입'이 된다.
       (탭 기억으로 바로 열 때 잠금 카드가 남는 원인) → load 가 끝난 뒤에 교체한다. */
    if (document.readyState === "complete") { go(); return; }
    window.addEventListener("load", go, { once: true });
  }
  function reloadFresh(btn) {
    /* 캐시에 남은 옛 화면을 피하려고 ?t=시각 을 붙여 새 주소로 연다(서버는 쿼리를 무시한다). */
    var label = btn ? btn.textContent : "";
    if (btn) { btn.disabled = true; btn.textContent = "⏳ 여는 중"; }
    function back() { if (btn) { btn.disabled = false; btn.textContent = label; } }
    window.setTimeout(function () {
      try {
        var u = new URL(window.location.href);
        u.searchParams.set("t", String(Date.now()));
        window.location.replace(u.toString());
      } catch (e) {
        try { window.location.reload(); } catch (e2) {}
      }
      window.setTimeout(back, 3000); /* 주소 이동이 막힌 브라우저에서도 버튼이 잠긴 채 남지 않게 */
    }, 120);
  }
  function lockButton() {
    try {
      var base = "border-radius:999px;font-size:12.5px;font-weight:700;font-family:inherit;cursor:pointer;" +
        "opacity:.92;box-shadow:0 6px 18px rgba(0,0,0,.28);";
      var bar = document.createElement("div");
      bar.setAttribute("data-bs-floatbar", "1");
      bar.style.cssText = "position:fixed;right:14px;bottom:14px;z-index:2147483647;display:flex;" +
        "align-items:center;gap:8px";

      var rb = document.createElement("button");
      rb.type = "button";
      rb.textContent = "🔄 새로고침";
      rb.title = "캐시를 건너뛰고 최신 화면으로 다시 엽니다";
      rb.style.cssText = base + "padding:9px 12px;font-size:12px;" +
        "border:1px solid rgba(0,0,0,.18);background:#FFFDF8;color:#4A3F35";
      rb.onclick = function () { reloadFresh(rb); };

      var b = document.createElement("button");
      b.type = "button";
      b.textContent = "🔒 잠그기";
      b.title = "잠그고 비밀번호를 다시 묻습니다";
      b.style.cssText = base + "padding:10px 14px;" +
        "border:1px solid rgba(0,0,0,.18);background:#22201d;color:#fff";
      b.onclick = function () { try { sessionStorage.removeItem(K); } catch (e) {} location.reload(); };

      bar.appendChild(rb);
      bar.appendChild(b);
      document.body.appendChild(bar);
    } catch (e) {}
  }
  function saved() { try { return sessionStorage.getItem(K) || ""; } catch (e) { return ""; } }
  function keep(key) {
    try {
      return crypto.subtle.exportKey("raw", key).then(function (raw) {
        try { sessionStorage.setItem(K, b64s(new Uint8Array(raw))); } catch (e) {}
      });
    } catch (e) { return Promise.resolve(); }
  }

  if (!(window.crypto && crypto.subtle && window.TextEncoder)) {
    say("이 브라우저에서는 열 수 없습니다. https 주소로 다시 열어 주세요.");
    state(true, "열 수 없음");
    return;
  }

  var key = saved();
  if (key) {
    state(true, "여는 중…");
    crypto.subtle.importKey("raw", b64b(key), { name: "AES-GCM" }, false, ["decrypt"])
      .then(open_).then(render)
      .catch(function () { try { sessionStorage.removeItem(K); } catch (e) {} state(false); say(""); });
  }

  $("#f").addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (busy) return;
    var pw = $("#pw").value.trim();
    say("");
    if (!pw) { say("비밀번호를 넣어 주세요."); return; }
    state(true, "여는 중…");
    derive(pw).then(function (key) {
      return open_(key).then(function (buf) { keep(key); render(buf); });
    }).catch(function () {
      state(false);
      say("비밀번호가 맞지 않습니다.");
      var el = $("#pw"); if (el) { el.value = ""; el.focus(); }
    });
  });
})();
</script>
</body></html>
"""


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    src, dst = sys.argv[1], sys.argv[2]
    if not os.path.exists(src):
        print("원본이 없습니다: %s" % src)
        print("먼저 .src/ 에 원본을 두세요(예: 캡처해 둔 평문 HTML).")
        return 2
    plain = open(src, "rb").read()
    pw = seal_lib.ask_password(confirm=True)
    box = seal_lib.seal_bytes(plain, pw)
    html = (TEMPLATE
            .replace("__SALT__", box["salt"])
            .replace("__IV__", box["iv"])
            .replace("__ITERS__", str(box["iters"]))
            .replace("__PAYLOAD__", box["b64"]))
    open(dst, "w", encoding="utf-8", newline="").write(html)
    print("저장: %s" % dst)
    print("  평문 %s bytes → 암호문 %s bytes → base64 %s자 (페이지 %s bytes)" %
          (seal_lib.human(len(plain)), seal_lib.human(len(box["b64"]) * 3 // 4),
           seal_lib.human(len(box["b64"])), seal_lib.human(len(html))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
