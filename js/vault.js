/* ============================================================
   🔒 vault.js — 작업실 잠금·복호화 로더 (v2.6.0 · 2026-12-01)

   이 작업실의 설정·프롬프트·젬 원문은 js/sealed.js 안에 **AES-256-GCM 암호문**으로만 있다.
   (평문 파일 js/config.js · js/gem_raw.js · js/prompts.js · gems/*.txt 는 저장소에서 지웠다)

     비밀번호 → PBKDF2-SHA256 600,000회 → 256비트 열쇠 → AES-256-GCM 복호화

   · 비밀번호·열쇠는 저장소에 없다. 비밀번호가 틀리면 GCM 인증에서 걸려 아무것도 나오지 않는다.
   · 복호화에 성공한 뒤에야 js/app.js 를 불러온다 — 잠금 전에는 앱 자체가 뜨지 않는다.
   · 이 브라우저에 기억할 때는 **파생 열쇠**만 localStorage(bs.vault.v3)에 둔다(비밀번호 아님).
   · ⚙️ 설정의 '🔒 화면 잠그기' → 열쇠를 지우고 새로고침한다(BS.lock.lockNow → 여기 relock).
   ============================================================ */
(function () {
  "use strict";

  var S = window.BS_SEALED || null;
  var K_KEY = "bs.vault.v3";                 // 이 브라우저 기억 — 파생 열쇠(base64)
  var K_OLD = ["bs.unlock.v2", "bs.unlocked"];  // v2.1.1~v2.5.3 의 해제 기억 — 청소만 한다
  var APP_SRC = "js/app.js?v=2.6.15";
  var busy = false;
  var booted = false;

  function $(s) { return document.querySelector(s); }

  function b64bytes(s) {
    var bin = atob(s), u8 = new Uint8Array(bin.length), i;
    for (i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    return u8;
  }
  function bytes64(u8) {
    var out = "", i;
    for (i = 0; i < u8.length; i++) out += String.fromCharCode(u8[i]);
    return btoa(out);
  }
  function setErr(msg) {
    var el = $("#lockErr");
    if (!el) return;
    el.textContent = msg || "";
    el.hidden = !msg;
  }
  function setBusy(on, label) {
    busy = !!on;
    var inp = $("#lockInput"), btn = $("#btnUnlock");
    if (inp) inp.disabled = !!on;
    if (btn) { btn.disabled = !!on; btn.textContent = on ? (label || "여는 중…") : "잠금 해제"; }
  }
  function readKey() { try { return localStorage.getItem(K_KEY) || ""; } catch (e) { return ""; } }
  function dropKey() { try { localStorage.removeItem(K_KEY); } catch (e) {} }

  function deriveKey(pw) {
    return crypto.subtle.importKey("raw", new TextEncoder().encode(pw), "PBKDF2", false, ["deriveKey"])
      .then(function (base) {
        return crypto.subtle.deriveKey(
          { name: "PBKDF2", salt: b64bytes(S.salt), iterations: S.iters || 600000, hash: "SHA-256" },
          base, { name: "AES-GCM", length: 256 }, true, ["decrypt"]);
      });
  }
  function importKey(b64) {
    return crypto.subtle.importKey("raw", b64bytes(b64), { name: "AES-GCM" }, true, ["decrypt"]);
  }
  function decryptWith(key) {
    return crypto.subtle.decrypt({ name: "AES-GCM", iv: b64bytes(S.iv) }, key, b64bytes(S.b64));
  }
  function remember(key) {
    try {
      return crypto.subtle.exportKey("raw", key).then(function (raw) {
        try { localStorage.setItem(K_KEY, bytes64(new Uint8Array(raw))); } catch (e) {}
      });
    } catch (e) { return Promise.resolve(); }
  }

  /* 복호화된 설정·프롬프트를 이 페이지에 그대로 넣는다(원래 <script src> 와 같은 순서).
     젬 원문(.txt)은 JS 가 아니므로 <script> 로 넣지 않고 글자로만 보관한다
     — 예전에는 .txt 까지 <script> 로 넣어 콘솔에 SyntaxError(appendChild)가 두 번 찍혔다(v2.6.2 정리) */
  function install(data) {
    var files = (data && data.files) || [];
    var text = {};
    for (var i = 0; i < files.length; i++) {
      var f = files[i] || {};
      if (!/\.js$/i.test(f.n || "")) { text[f.n || ("file" + i)] = f.t || ""; continue; }
      var sc = document.createElement("script");
      sc.textContent = (f.t || "") + "\n//# sourceURL=" + f.n;
      document.body.appendChild(sc);
    }
    try { window.BS_SEALED_TEXT = text; } catch (e) {}
  }

  /* 잠금 화면을 걷고 작업실을 보여 준다 */
  function reveal() {
    try { document.documentElement.classList.remove("locked"); } catch (e) {}
    var box = $("#lockScreen");
    if (box) box.setAttribute("aria-hidden", "true");
    setBusy(false);
    setErr("");
  }

  /* 앱 로직(js/app.js)은 복호화 뒤에 부른다 */
  function loadApp() {
    try {
      var s = document.createElement("script");
      s.src = APP_SRC;
      s.onload = reveal;
      s.onerror = function () {
        setBusy(false);
        setErr("앱 파일(js/app.js)을 불러오지 못했습니다. 새로고침해 주세요.");
      };
      document.body.appendChild(s);
    } catch (e) {
      setBusy(false);
      setErr("앱을 시작하지 못했습니다. 새로고침해 주세요.");
    }
  }

  function unlocked(key, buf, rememberIt) {
    var data;
    try {
      data = JSON.parse(new TextDecoder().decode(new Uint8Array(buf)));
    } catch (e) {
      setBusy(false);
      setErr("잠금 데이터가 손상되었습니다.");
      return;
    }
    var done = rememberIt ? remember(key) : Promise.resolve();
    done.then(function () {
      install(data);
      loadApp();
    });
  }

  function fail() {
    setBusy(false);
    setErr("비밀번호가 맞지 않습니다.");
    var inp = $("#lockInput");
    if (inp) { inp.value = ""; try { inp.focus(); } catch (e) {} }
  }

  function onSubmit(ev) {
    if (ev && ev.preventDefault) ev.preventDefault();
    if (busy) return;
    var inp = $("#lockInput");
    var pw = inp ? String(inp.value || "").trim() : "";
    setErr("");
    if (!pw) { setErr("비밀번호를 입력해 주세요."); return; }
    setBusy(true, "여는 중…");
    deriveKey(pw)
      .then(function (key) { return decryptWith(key).then(function (buf) { unlocked(key, buf, true); }); })
      .catch(fail);
  }

  /* 🔒 다시 잠그기 — 이 브라우저 기억을 지우고 새로고침(복호문은 메모리에서 함께 사라진다) */
  function relock() {
    dropKey();
    try { location.reload(); }
    catch (e) { location.href = location.pathname + "?l=" + (new Date().getTime()); }
  }

  function boot() {
    if (booted) return;
    booted = true;
    var i;
    for (i = 0; i < K_OLD.length; i++) { try { localStorage.removeItem(K_OLD[i]); } catch (e) {} }

    var form = $("#lockForm");
    if (form) form.addEventListener("submit", onSubmit);
    var inp = $("#lockInput");
    if (inp) inp.value = "";

    if (!(window.crypto && crypto.subtle && window.TextEncoder && window.TextDecoder)) {
      setBusy(true, "열 수 없음");
      setErr("이 브라우저에서는 열 수 없습니다. https 주소로 다시 열어 주세요.");
      return;
    }
    if (!S || !S.b64 || !S.salt || !S.iv) {
      setBusy(true, "열 수 없음");
      setErr("잠금 데이터(js/sealed.js)를 찾지 못했습니다.");
      return;
    }

    var saved = readKey();
    if (!saved) return;
    setBusy(true, "여는 중…");
    importKey(saved)
      .then(function (key) { return decryptWith(key).then(function (buf) { unlocked(key, buf, false); }); })
      .catch(function () { dropKey(); setBusy(false); setErr(""); });   // 기억이 낡았으면 비밀번호를 다시 묻는다
  }

  window.BS_VAULT = { relock: relock, version: "2.6.0" };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
