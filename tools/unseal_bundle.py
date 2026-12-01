#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""작업실 잠금 번들 풀기 — js/sealed.js → .src/ (평문, 깃 제외).

  python3 tools/unseal_bundle.py

· 비밀번호는 실행할 때 물어본다.
· .src/ 는 .gitignore 에 있어 커밋되지 않는다(공개 저장소에 평문이 올라가지 않게).
· 고친 뒤에는 python3 tools/seal_bundle.py 로 다시 잠근다.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seal_lib  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, ".src")
SEALED = os.path.join(REPO, "js/sealed.js")


def main() -> int:
    if not os.path.exists(SEALED):
        print("js/sealed.js 가 없습니다.")
        return 2
    box = seal_lib.read_sealed_js(SEALED)
    pw = seal_lib.ask_password()
    try:
        plain = seal_lib.open_bytes(box["b64"], box["salt"], box["iv"], box["iters"], pw)
    except Exception:
        print("비밀번호가 맞지 않습니다(또는 파일이 변조되었습니다).")
        return 3
    data = json.loads(plain.decode("utf-8"))
    for f in data.get("files", []):
        dst = os.path.join(SRC, f["n"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "w", encoding="utf-8", newline="").write(f["t"])
        print("풀림: .src/%s (%s자)" % (f["n"], seal_lib.human(len(f["t"]))))
    print("완료 — .src/ 는 깃에 올라가지 않습니다. 고친 뒤 seal_bundle.py 로 다시 잠그세요.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
