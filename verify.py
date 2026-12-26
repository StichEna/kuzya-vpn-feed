# -*- coding: utf-8 -*-
"""Verify Ed25519 signature of feed.json (standalone, needs `cryptography`).

Usage:
  python verify.py [feed.json] [public_key_base64_or_path]
"""
from __future__ import annotations

import base64
import json
import os
import sys

DEFAULT_PUBLIC_KEY = "lTLLBeL7RjYu3enZ3j2/696iF1OKxs1okbEvIt+xy14="


def load_pub(arg: str) -> bytes:
    if os.path.isfile(arg):
        with open(arg, "r", encoding="utf-8") as f:
            for raw in f:
                line = raw.strip()
                if line and not line.startswith("#"):
                    return base64.b64decode(line)
        raise ValueError(f"no key in {arg}")
    return base64.b64decode(arg.strip())


def verify(feed_path: str, pub_b64: str) -> bool:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    with open(feed_path, "r", encoding="utf-8") as f:
        feed = json.load(f)
    sig_b64 = feed.get("signature", "")
    payload = {k: v for k, v in feed.items() if k != "signature"}
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=False).encode("utf-8")
    pub = Ed25519PublicKey.from_public_bytes(load_pub(pub_b64))
    try:
        pub.verify(base64.b64decode(sig_b64), canon)
        return True
    except Exception:
        return False


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    feed_path = argv[0] if len(argv) > 0 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "feed.json")
    pub = argv[1] if len(argv) > 1 else DEFAULT_PUBLIC_KEY
    try:
        ok = verify(feed_path, pub)
        with open(feed_path, "r", encoding="utf-8") as f:
            feed = json.load(f)
        if ok:
            print(f"SIGNATURE OK: profiles={len(feed.get('profiles', []))} "
                  f"updated_at={feed.get('updated_at')}")
        else:
            print("SIGNATURE INVALID")
        return 0 if ok else 1
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
