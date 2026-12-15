"""Compute Trismegistus evidence identifiers using only Python's standard library."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


def reject_number(value):
    raise ValueError(f"Use integer units or a quoted decimal instead of {value}")


def unique_fields(pairs):
    result = {}
    for field, value in pairs:
        if field in result:
            raise ValueError(f"Duplicate field: {field}")
        result[field] = value
    return result


def identifier(args):
    for token in (args.namespace, args.kind):
        if not re.fullmatch(r"[a-z][a-z0-9_-]*", token):
            raise ValueError("Invalid namespace or kind")
    if not all(re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", part)
               for part in args.slug.split("/")):
        raise ValueError("Invalid slug")
    mint = dict(scheme="ecta:v1", namespace=args.namespace, kind=args.kind, slug=args.slug)
    material = "|".join(mint.values()).encode("ascii")
    digest = hashlib.sha256(material).hexdigest()
    return dict(key=args.namespace + ":" + digest[:20], identity_sha256=digest, mint=mint)


def evidence(args):
    data = sys.stdin.buffer.read() if args.path == "-" else Path(args.path).read_bytes()
    if args.operation == "receipt":
        return dict(byte_length=len(data), capture_representation="exact-bytes",
                    receipt_sha256=hashlib.sha256(data).hexdigest())
    parsed = json.loads(data.decode("utf-8"), object_pairs_hook=unique_fields,
                        parse_float=reject_number, parse_constant=reject_number)
    canonical = json.dumps(parsed, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":")).encode("utf-8")
    return dict(serialization="trismegistus-json-v1",
                revision_sha256=hashlib.sha256(canonical).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="operation", required=True)
    key = commands.add_parser("key", help="Mint a stable identity")
    for field in ("namespace", "kind", "slug"):
        key.add_argument(field)
    for operation in ("revision", "receipt"):
        commands.add_parser(operation).add_argument("path", help="File or - for stdin")
    args = parser.parse_args()
    try:
        result = identifier(args) if args.operation == "key" else evidence(args)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
