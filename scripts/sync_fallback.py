"""Copy Kazakh strings from content/kk.json into index.html so the built-in
fallback text always matches the dictionary.

Usage: python3 scripts/sync_fallback.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
kk = json.loads((ROOT / "content" / "kk.json").read_text(encoding="utf-8"))


def get(key):
    node = kk
    for part in key.split("."):
        node = node[part]
    return node


page = (ROOT / "index.html").read_text(encoding="utf-8")

# Elements whose whole text is a translation: <tag ... data-i18n="key" ...>TEXT</tag>
def repl_text(m):
    return m.group(1) + html.escape(get(m.group(2)), quote=False) + m.group(3)

page = re.sub(r'(<(\w+)\b[^>]*\bdata-i18n="([^"]+)"[^>]*>)[^<]*(</\2>)',
              lambda m: m.group(1) + html.escape(get(m.group(3)), quote=False) + m.group(4), page)

# Attributes: alt / aria-label / placeholder next to data-i18n-* keys
for data_attr, attr in (("data-i18n-alt", "alt"), ("data-i18n-aria", "aria-label"),
                        ("data-i18n-placeholder", "placeholder")):
    def repl_tag(m):
        tag = m.group(0)
        key = re.search(data_attr + r'="([^"]+)"', tag).group(1)
        value = html.escape(get(key), quote=True)
        return re.sub(r'\b' + attr + r'="[^"]*"', f'{attr}="{value}"', tag, count=1)
    page = re.sub(r'<[^>]*\b' + data_attr + r'="[^"]+"[^>]*>', repl_tag, page)

(ROOT / "index.html").write_text(page, encoding="utf-8")
print("index.html fallback text synced with content/kk.json")
