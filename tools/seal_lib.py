#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""잠금 공통 모듈 — AES-256-GCM + PBKDF2-SHA256(600,000회).

쓰는 곳
  tools/seal_bundle.py   — 작업실 잠금 번들(js/sealed.js) 만들기
  tools/unseal_bundle.py — 잠금 번들 풀어 .src/ 에 원본 두기
  tools/seal_page.py     — HTML 한 글자를 잠긴 페이지로 만들기

원리
  · 비밀번호 → PBKDF2-SHA256 600,000회 → 256비트 열쇠 → AES-256-GCM 암호문
  · 저장소에는 salt·IV·암호문만 남는다. 비밀번호와 열쇠는 파일에 없다.
  · 비밀번호가 틀리면 GCM 인증 태그에서 걸려 아무것도 나오지 않는다(평문 유출 없음).
  · 브라우저(js/vault.js)와 파이썬이 같은 값(salt · iv · iters)을 써야 서로 열린다.
"""
import base64
import getpass
import os
import re
import sys

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ITERATIONS = 600_000


def derive(pw: str, salt: bytes, iters: int = ITERATIONS) -> bytes:
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt,
                      iterations=iters).derive(pw.encode("utf-8"))


def seal_bytes(plain: bytes, pw: str) -> dict:
    salt = os.urandom(16)
    iv = os.urandom(12)
    key = derive(pw, salt)
    blob = AESGCM(key).encrypt(iv, plain, None)      # ct || 16바이트 태그
    return {
        "salt": base64.b64encode(salt).decode("ascii"),
        "iv": base64.b64encode(iv).decode("ascii"),
        "iters": ITERATIONS,
        "b64": base64.b64encode(blob).decode("ascii"),
        "n": len(plain),
    }


def open_bytes(b64: str, salt_b64: str, iv_b64: str, iters: int, pw: str) -> bytes:
    key = derive(pw, base64.b64decode(salt_b64), iters)
    return AESGCM(key).decrypt(base64.b64decode(iv_b64), base64.b64decode(b64), None)


def ask_password(confirm: bool = False) -> str:
    """비밀번호를 물어본다(명령행 인자·파일·환경변수에 남기지 않는다).

    자동화를 위해 BS_LOCK_PASSWORD 가 있으면 그 값을 쓴다 — 이 환경변수는 저장소에
    쓰지 말고, 쓰더라도 그 실행이 끝나면 지운다.
    """
    env = os.environ.get("BS_LOCK_PASSWORD")
    if env:
        return env
    try:
        pw = getpass.getpass("비밀번호: ")
    except (EOFError, KeyboardInterrupt):
        print("\n취소했습니다.")
        raise SystemExit(2)
    if not pw:
        print("비밀번호가 비었습니다.")
        raise SystemExit(2)
    if confirm:
        again = getpass.getpass("한 번 더: ")
        if again != pw:
            print("두 번이 다릅니다.")
            raise SystemExit(2)
    return pw


def read_sealed_js(path: str) -> dict:
    """js/sealed.js · 잠긴 HTML 에서 salt · iv · iters · b64 를 읽는다."""
    src = open(path, encoding="utf-8").read()

    def grab(key):
        m = (re.search(r'%s\s*:\s*"([^"]+)"' % key, src)
             or re.search(r'%s\\?"?\s*[:=]\s*\\?"([A-Za-z0-9+/=]{8,})' % key, src))
        if not m:
            raise SystemExit("%s 에서 %s 값을 찾지 못했습니다." % (path, key))
        return m.group(1)

    it = re.search(r'iters\s*:\s*(\d+)', src) or re.search(r'ITERS\s*=\s*(\d+)', src)
    return {
        "salt": grab("salt"),
        "iv": grab("iv"),
        "iters": int(it.group(1)) if it else ITERATIONS,
        "b64": grab("b64") if '"b64"' in src or "b64:" in src else grab("payload"),
    }


def human(n: int) -> str:
    return "{:,}".format(n)
