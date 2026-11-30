"""Check that content/kk.json, ru.json and en.json have identical keys and no empty values.

Usage: python3 scripts/check_i18n.py
"""
import json
import sys
from pathlib import Path

LANGS = ("kk", "ru", "en")
ROOT = Path(__file__).resolve().parent.parent / "content"


def flatten(obj, prefix=""):
    """Return {dotted.key: value} for nested dicts/lists."""
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(flatten(v, f"{prefix}{k}."))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.update(flatten(v, f"{prefix}{i}."))
    else:
        out[prefix.rstrip(".")] = obj
    return out


def main():
    data = {}
    for lang in LANGS:
        path = ROOT / f"{lang}.json"
        with path.open(encoding="utf-8") as f:
            data[lang] = flatten(json.load(f))

    ok = True
    base = set(data["kk"])
    for lang in LANGS[1:]:
        missing = base - set(data[lang])
        extra = set(data[lang]) - base
        for key in sorted(missing):
            print(f"[{lang}] missing key: {key}")
        for key in sorted(extra):
            print(f"[{lang}] extra key: {key}")
        ok &= not missing and not extra

    for lang in LANGS:
        for key, value in data[lang].items():
            if isinstance(value, str) and not value.strip():
                print(f"[{lang}] empty value: {key}")
                ok = False

    print("OK: all language files match" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
