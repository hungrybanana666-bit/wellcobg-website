"""
Wellco BD — IndexNow Instant Ping & Weekly SEO/GEO Audit Utility
Usage:
  python scripts/ping_indexnow.py
Pings api.indexnow.org (Bing, ChatGPT Search, Copilot, Yandex) for every URL in sitemap.xml.
"""
import json, re, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = "wellcobd2026indexnow8801352424213"
HOST = "wellcobd.com"
KEY_LOC = f"https://{HOST}/{KEY}.txt"

def main():
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    urls = re.findall(r"<loc>(https://wellcobd\.com[^<]*)</loc>", sm)
    payload = json.dumps({
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOC,
        "urlList": urls,
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        print(f"IndexNow HTTP {r.status} — Submitted {len(urls)} URLs!")

if __name__ == "__main__":
    main()
