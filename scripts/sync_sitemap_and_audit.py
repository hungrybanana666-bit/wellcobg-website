#!/usr/bin/env python3
"""
Wellco BD (wellcobd.com) — Full Sitemap Sync & Site-Wide SEO/Link/Schema/CJK Audit
"""
from __future__ import annotations

import html
import json
import pathlib
import re
import subprocess
from urllib.parse import urljoin

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://wellcobd.com"
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

EXCLUDE_FILES = {
    "google2be90dd5bd0a8693.html",
    "404.html",
    "checkout.html",
    "bn/checkout.html",
}

HREFLANG_PAIRS = {
    "": "bn/",
    "about.html": "bn/about.html",
    "credentials.html": "bn/credentials.html",
    "projects.html": "bn/projects.html",
    "industrial-solar-epc.html": "bn/industrial-solar-epc.html",
    "building-mep-bess.html": "bn/building-mep-bess.html",
    "home-farmhouse-solar.html": "bn/home-farmhouse-solar.html",
    "solar-street-lamps.html": "bn/solar-street-lamps.html",
    "products.html": "bn/products.html",
    "roi-calculator.html": "bn/roi-calculator.html",
    "blog.html": "bn/blog.html",
    "faq.html": "bn/faq.html",
    "contact.html": "bn/contact.html",
    "privacy-policy.html": "bn/privacy-policy.html",
    "terms.html": "bn/terms.html",
    "delivery-return-policy.html": "bn/delivery-return-policy.html",
    "solar-epc-gazipur-savar.html": "bn/solar-epc-gazipur-savar.html",
    "solar-epc-chattogram.html": "bn/solar-epc-chattogram.html",
    "solar-epc-dhaka-narayanganj.html": "bn/solar-epc-dhaka-narayanganj.html",
    "blog/industrial-rooftop-solar-cost-payback-bangladesh.html": "bn/blog/industrial-solar-cost-bangladesh.html",
    "blog/bangladesh-net-metering-sreda-guide.html": "bn/blog/net-metering-bangladesh-guide.html",
    "blog/home-farmhouse-hybrid-solar-price-bangladesh.html": "bn/blog/home-hybrid-solar-price-bangladesh.html",
    "blog/commercial-solar-street-road-lamps-bangladesh.html": "bn/blog/solar-street-light-price-bangladesh.html",
    "blog/hybrid-solar-vs-ips-generator-dhaka-bangladesh.html": "bn/blog/hybrid-solar-vs-ips-generator-dhaka-bangladesh.html",
    "blog/huawei-vs-growatt-vs-sungrow-inverter-bangladesh.html": "bn/blog/huawei-vs-growatt-vs-sungrow-inverter-bangladesh.html",
    "blog/bangladesh-bank-gtf-green-solar-loan-factories.html": "bn/blog/bangladesh-bank-gtf-green-solar-loan-factories.html",
    "blog/bangladesh-fuel-diesel-hike-us-iran-war-solar-shield-2027.html": "bn/blog/bangladesh-fuel-diesel-hike-us-iran-war-solar-shield-2027.html",
    "blog/best-solar-epc-company-bangladesh-buyers-guide-2027.html": "bn/blog/best-solar-company-bangladesh-guide-2027.html",
    "blog/5kw-10kw-solar-system-price-bangladesh-2027.html": "bn/blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
    "blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html": "bn/blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html",
    "products/solar-road-lamp-20w.html": "bn/products/solar-road-lamp-20w.html",
    "products/solar-street-lamp-50w.html": "bn/products/solar-street-lamp-50w.html",
    "products/home-solar-kit-5kw.html": "bn/products/home-solar-kit-5kw.html",
    "products/home-solar-kit-10kw.html": "bn/products/home-solar-kit-10kw.html",
    "products/hybrid-inverter-lifepo4-5kw.html": "bn/products/hybrid-inverter-lifepo4-5kw.html",
    "products/tier1-solar-panel-620w.html": "bn/products/tier1-solar-panel-620w.html",
}
REV_PAIRS = {v: k for k, v in HREFLANG_PAIRS.items()}


def priority_for(url_path: str) -> tuple[str, str]:
    if url_path in ("", "bn/"):
        return ("weekly", "1.0" if url_path == "" else "0.95")
    if url_path in (
        "about.html",
        "bn/about.html",
        "credentials.html",
        "bn/credentials.html",
        "projects.html",
        "bn/projects.html",
        "industrial-solar-epc.html",
        "bn/industrial-solar-epc.html",
        "roi-calculator.html",
        "bn/roi-calculator.html",
        "products.html",
        "bn/products.html",
        "blog.html",
        "bn/blog.html",
    ):
        return ("weekly", "0.95")
    if "solar-epc-" in url_path or "best-solar" in url_path or "5kw-10kw" in url_path or "fuel-diesel" in url_path:
        return ("weekly", "0.92")
    if url_path.startswith(("blog/", "bn/blog/", "products/", "bn/products/")):
        return ("weekly", "0.88")
    if url_path in ("privacy-policy.html", "terms.html", "delivery-return-policy.html", "bn/delivery-return-policy.html"):
        return ("yearly", "0.35")
    return ("monthly", "0.85")


def extract_primary_images(rel_file: str, text: str) -> list[tuple[str, str]]:
    imgs: list[tuple[str, str]] = []
    seen = set()
    # Grab og:image first
    m_og = re.search(r'<meta[^>]+property="og:image"[^>]+content="(https://wellcobd\.com/[^"]+)"', text)
    m_title = re.search(r"<title>(.*?)</title>", text, re.S)
    page_title = html.unescape(m_title.group(1).strip()) if m_title else "Wellco BD Solar Bangladesh"
    if m_og:
        u = m_og.group(1)
        seen.add(u)
        imgs.append((u, page_title))
    # Grab up to 2 body content images under assets/img/
    for m in re.finditer(r'<img[^>]+src="([^"]*assets/img/[^"]+)"[^>]*alt="([^"]*)"', text):
        raw_src, alt = m.group(1), html.unescape(m.group(2).strip())
        if "hero_poster" in raw_src:
            continue
        base_url = f"{SITE}/{rel_file}"
        abs_url = urljoin(base_url, raw_src)
        if abs_url not in seen:
            seen.add(abs_url)
            imgs.append((abs_url, alt or page_title))
        if len(imgs) >= 3:
            break
    return imgs


def git_lastmod(rel: str) -> str:
    try:
        out = subprocess.check_output(
            ["git", "log", "-1", "--format=%cs", "--", rel],
            cwd=str(ROOT),
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
        if re.match(r"^\d{4}-\d{2}-\d{2}$", out):
            return out
    except Exception:
        pass
    return "2027-01-02"


def build_sitemap() -> int:
    html_files = sorted(
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*.html")
        if p.relative_to(ROOT).as_posix() not in EXCLUDE_FILES
    )
    entries = []
    for rel in html_files:
        url_path = "" if rel == "index.html" else ("bn/" if rel == "bn/index.html" else rel)
        loc = f"{SITE}/{url_path}"
        freq, prio = priority_for(url_path)
        text = (ROOT / rel).read_text(encoding="utf-8")

        lines = ["  <url>", f"    <loc>{loc}</loc>"]
        if url_path in HREFLANG_PAIRS:
            bn_p = HREFLANG_PAIRS[url_path]
            lines.append(f'    <xhtml:link rel="alternate" hreflang="en-BD" href="{SITE}/{url_path}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="bn-BD" href="{SITE}/{bn_p}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{url_path}"/>')
        elif url_path in REV_PAIRS:
            en_p = REV_PAIRS[url_path]
            lines.append(f'    <xhtml:link rel="alternate" hreflang="en-BD" href="{SITE}/{en_p}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="bn-BD" href="{SITE}/{url_path}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{en_p}"/>')

        lines.append(f"    <lastmod>{git_lastmod(rel)}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{prio}</priority>")
        for img_url, img_title in extract_primary_images(rel, text):
            lines.append("    <image:image>")
            lines.append(f"      <image:loc>{html.escape(img_url)}</image:loc>")
            lines.append(f"      <image:title>{html.escape(img_title)}</image:title>")
            lines.append("    </image:image>")
        lines.append("  </url>")
        entries.append("\n".join(lines))

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml"\n'
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    return len(entries)


def run_audit() -> None:
    errors: list[str] = []
    html_files = sorted(p for p in ROOT.rglob("*.html") if p.name != "google2be90dd5bd0a8693.html")

    for f in html_files:
        rel = f.relative_to(ROOT).as_posix()
        txt = f.read_text(encoding="utf-8")

        if CJK_RE.search(txt):
            errors.append(f"CJK detected in {rel}")
        if not re.search(r"<title>.+?</title>", txt, re.S):
            errors.append(f"Missing <title> in {rel}")
        h1s = re.findall(r"<h1[\s>]", txt, re.I)
        if len(h1s) != 1:
            errors.append(f"Expected 1 <h1>, found {len(h1s)} in {rel}")
        if rel not in EXCLUDE_FILES and 'rel="canonical"' not in txt:
            errors.append(f"Missing canonical in {rel}")

        # Validate JSON-LD
        for idx, m in enumerate(re.finditer(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)):
            try:
                obj = json.loads(m.group(1))
                if isinstance(obj, dict) and obj.get("@type") == "Product":
                    if not any(k in obj for k in ("offers", "review", "aggregateRating", "additionalProperty")):
                        errors.append(f"Invalid Product JSON-LD without offers or additionalProperty in {rel} (block {idx})")
            except Exception as exc:
                errors.append(f"Broken JSON-LD in {rel}: {exc}")

        # Validate local links and images
        for attr, pattern in [("href", r'href="([^"]+)"'), ("src", r'src="([^"]+)"')]:
            for m in re.finditer(pattern, txt):
                val = m.group(1).strip()
                if not val or "${" in val or val.startswith(("#", "http://", "https://", "mailto:", "tel:", "javascript:", "data:")):
                    continue
                clean = val.split("#", 1)[0].split("?", 1)[0]
                if not clean:
                    continue
                target = (ROOT / clean.lstrip("/")) if clean.startswith("/") else (f.parent / clean).resolve()
                if not target.exists():
                    errors.append(f"Broken {attr} '{val}' in {rel}")

    if errors:
        print(f"AUDIT FAILED ({len(errors)} issues):")
        for e in errors[:40]:
            print("  -", e)
        raise SystemExit(1)
    print(f"AUDIT PASSED: {len(html_files)} HTML pages verified (0 CJK, 0 broken links/imgs, 0 JSON-LD errors, 100% single-H1).")


if __name__ == "__main__":
    count = build_sitemap()
    print(f"SITEMAP WRITTEN: {count} URLs in sitemap.xml")
    run_audit()
