#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""작업실 잠금 번들 만들기 — .src/ 의 평문 → js/sealed.js (AES-256-GCM 암호문).

  python3 tools/seal_bundle.py

· 입력: .src/js/config.js · .src/js/gem_raw.js · .src/js/prompts.js
        .src/gems/keyword-gem-original-062624.txt · .src/gems/keyword-gem-copy-062624.txt
· 출력: js/sealed.js — 창에 window.BS_SEALED = { salt, iv, iters, b64 } 만 남는다(평문 없음)
· 비밀번호는 실행할 때 물어본다(명령행 인자·파일·깃에 남기지 않는다)

평문을 고칠 때:  python3 tools/unseal_bundle.py → .src/ 수정 → python3 tools/seal_bundle.py
"""
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seal_lib  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, ".src")
OUT = os.path.join(REPO, "js/sealed.js")
FILES = [
    "js/config.js",
    "js/gem_raw.js",
    "js/prompts.js",
    "gems/keyword-gem-original-062624.txt",
    "gems/keyword-gem-copy-062624.txt",
]

HEADER = """/* ============================================================
   🔒 잠금 번들 — 작업실 설정·프롬프트·젬 원문 (AES-256-GCM 암호문)
   만든 날: %s
   담긴 파일: %s
   여는 법: 비밀번호 → PBKDF2-SHA256 600,000회 → 열쇠 → 복호화 (js/vault.js)
   이 파일에는 평문이 한 글자도 없다. 비밀번호·열쇠도 없다.
   만드는 법: python3 tools/seal_bundle.py  (원본은 .src/ — 깃에 올리지 않는다)
   ============================================================ */
"""


def main() -> int:
    missing = [f for f in FILES if not os.path.exists(os.path.join(SRC, f))]
    if missing:
        print("원본이 없습니다: %s" % ", ".join(missing))
        print("먼저 python3 tools/unseal_bundle.py 로 .src/ 를 풀어 두세요.")
        return 2

    files = []
    for rel in FILES:
        text = open(os.path.join(SRC, rel), encoding="utf-8", newline="").read()
        files.append({"n": rel, "t": text})
    payload = {
        "format": "bs-sealed",
        "v": 1,
        "built": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "files": files,
    }
    plain = json.dumps(payload, ensure_ascii=False).encode("utf-8")

    pw = seal_lib.ask_password(confirm=True)
    box = seal_lib.seal_bytes(plain, pw)

    names = ", ".join(f["n"] for f in files)
    out = HEADER % (payload["built"], names)
    out += "window.BS_SEALED = {\n"
    out += "  format: \"bs-sealed\",\n  v: 1,\n"
    out += "  iters: %d,\n" % box["iters"]
    out += "  salt: \"%s\",\n" % box["salt"]
    out += "  iv: \"%s\",\n" % box["iv"]
    out += "  n: %d,\n" % box["n"]
    out += "  b64: \"%s\"\n" % box["b64"]
    out += "};\n"
    open(OUT, "w", encoding="utf-8", newline="").write(out)

    print("저장: js/sealed.js")
    print("  평문 %s자 → 암호문 %s bytes → base64 %s자" %
          (seal_lib.human(len(plain)), seal_lib.human(len(box["b64"]) * 3 // 4), seal_lib.human(len(box["b64"]))))
    print("  파일 %d개: %s" % (len(files), names))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
