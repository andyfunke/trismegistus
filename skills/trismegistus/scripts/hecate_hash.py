#!/usr/bin/env python3
"""Deterministic hashing for Triple Hecate v0.2, section 6.1.

  key       <namespace> <kind> <slug>   Print the stable key, the full identity digest and the mint tuple.
  revision  <file.json | ->             Print the SHA-256 of the canonical JSON payload.
  receipt   <file | ->                  Print the SHA-256 of the exact captured bytes, and their length.

Canonical payload (serialization "hecate-json-v1"): UTF-8 JSON, object keys sorted
recursively, compact separators, no NaN/Infinity, no floats. Strings are left in
their original Unicode form (no escaping and no normalization). Array order is preserved.
"""
import hashlib
import json
import re
import sys

IDENT = re.compile(r"^[a-z][a-z0-9_-]*$")
SLUG = re.compile(r"^[a-z0-9][a-z0-9._-]*(/[a-z0-9][a-z0-9._-]*)*$")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read_bytes(path):
    return sys.stdin.buffer.read() if path == "-" else open(path, "rb").read()


def no_floats(x, path="$"):
    if isinstance(x, float):
        raise SystemExit(f"float at {path}: use integers in declared units or decimal strings")
    if isinstance(x, dict):
        for k, v in x.items():
            no_floats(v, f"{path}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            no_floats(v, f"{path}[{i}]")


def canonical(obj):
    no_floats(obj)
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def main(argv):
    if len(argv) < 2:
        raise SystemExit(__doc__)
    cmd, args = argv[1], argv[2:]
    if cmd == "key" and len(args) == 3:
        ns, kind, slug = args
        if not (IDENT.match(ns) and IDENT.match(kind)):
            raise SystemExit("namespace and kind must be lowercase ASCII identifiers")
        if not SLUG.match(slug):
            raise SystemExit("slug must be lowercase ASCII slash-separated tokens, without whitespace or pipes")
        full = sha(f"ecta:v1|{ns}|{kind}|{slug}".encode("utf-8"))
        print(json.dumps({"key": f"{ns}:{full[:20]}", "identity_sha256": full,
                          "mint": {"namespace": ns, "kind": kind, "slug": slug, "scheme": "ecta:v1"}}))
    elif cmd == "revision" and len(args) == 1:
        payload = json.loads(read_bytes(args[0]).decode("utf-8"),
                             parse_constant=lambda c: (_ for _ in ()).throw(SystemExit(f"{c} not allowed")))
        print(json.dumps({"revision_sha256": sha(canonical(payload)), "serialization": "hecate-json-v1"}))
    elif cmd == "receipt" and len(args) == 1:
        data = read_bytes(args[0])
        print(json.dumps({"receipt_sha256": sha(data), "byte_length": len(data),
                          "capture_representation": "exact-bytes"}))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
