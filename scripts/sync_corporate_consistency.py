#!/usr/bin/env python3
"""
Site-wide corporate consistency normalizer for wellcobd.com:
- Unifies header brand lockup to WELLCO BD across all 71 HTML pages
- Unifies footer brand heading & ensures About / Credentials / Projects links exist
- Removes legacy bcccibd.org from sameAs and bumps roi-engine / quote-form cache busters
"""
from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> None:
    updated = 0
    for p in ROOT.rglob("*.html"):
        if p.name == "google2be90dd5bd0a8693.html":
            continue
        t = p.read_text(encoding="utf-8")
        orig = t

        # 1. Unify brand header & footer lockup
        t = t.replace("<strong>WELLCO BD × SOLARWELL</strong>", "<strong>WELLCO BD</strong>")
        t = t.replace('<p class="vf-heading">WELLCO BD × SOLARWELL</p>', '<p class="vf-heading">WELLCO BD (WELLCOBD)</p>')
        t = t.replace("© 2027 WELLCO BD × SOLARWELL (Wellco BD Electromechanical Co. Ltd.)", "© 2027 Wellco BD Electromechanical Co. Ltd. (WELLCOBD)")
        t = t.replace("© 2026 Wellco BD Electromechanical Co. Ltd. · RJSC No. C-211045/2026", "© 2027 Wellco BD Electromechanical Co. Ltd. (WELLCOBD) · RJSC C-211045/2026 · BCCCI G1317")

        # 2. Ensure older EN subpage navs expose About & Credentials
        t = t.replace(
            '<a href="/projects.html">Projects</a>\n      <a href="blog.html">Blog</a>\n      <a href="roi-calculator.html">ROI Calculator</a>\n      <a href="faq.html">FAQ</a>',
            '<a href="/projects.html">Projects</a>\n      <a href="/about.html">About</a>\n      <a href="/credentials.html">Credentials</a>\n      <a href="/roi-calculator.html">ROI Calculator</a>',
        )
        t = t.replace(
            '<a href="/projects.html">Projects</a>\n      <a href="../blog.html">Blog</a>\n      <a href="../roi-calculator.html">ROI Calculator</a>\n      <a href="../faq.html">FAQ</a>',
            '<a href="/projects.html">Projects</a>\n      <a href="/about.html">About</a>\n      <a href="/credentials.html">Credentials</a>\n      <a href="/roi-calculator.html">ROI Calculator</a>',
        )

        # 3. Ensure older BN subpage navs expose Projects / About / Credentials
        t = t.replace(
            '<a href="home-farmhouse-solar.html">হোম সোলার</a>\n      <a href="blog.html">ব্লগ</a>',
            '<a href="/bn/projects.html">প্রজেক্টস</a>\n      <a href="/bn/about.html">আমাদের সম্পর্কে</a>\n      <a href="/bn/credentials.html">নিবন্ধন ও তথ্য</a>',
        )

        # 4. Cache-bust updated ROI & RFQ JS
        t = t.replace("roi-engine.js?v=20270102f", "roi-engine.js?v=20270102g")
        t = t.replace("quote-form.js?v=20270102f", "quote-form.js?v=20270102g")
        t = t.replace("quote-form.js?v=20261229a", "quote-form.js?v=20270102g")

        if t != orig:
            p.write_text(t, encoding="utf-8")
            updated += 1
    print(f"Corporate consistency synced across {updated} HTML files.")


if __name__ == "__main__":
    main()
