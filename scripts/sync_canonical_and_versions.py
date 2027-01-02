#!/usr/bin/env python3
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
changed = 0
for p in root.rglob("*.html"):
    if p.name == "google2be90dd5bd0a8693.html":
        continue
    t = p.read_text(encoding="utf-8")
    orig = t
    t = t.replace("styles.css?v=20270102h", "styles.css?v=20270102i")
    t = t.replace("roi-engine.js?v=20261231b", "roi-engine.js?v=20270102f")
    t = t.replace("roi-engine.js?v=20270102b", "roi-engine.js?v=20270102f")
    t = t.replace("quote-form.js?v=20261229a", "quote-form.js?v=20270102f")
    t = t.replace('href="index.html#projects"', 'href="/projects.html"')
    t = t.replace('href="../index.html#projects"', 'href="/projects.html"')
    t = t.replace('href="bn/index.html"', 'href="/bn/"')
    t = t.replace('href="../bn/index.html"', 'href="/bn/"')
    if t != orig:
        p.write_text(t, encoding="utf-8")
        changed += 1
print(f"Synced canonical links & asset versions across {changed} HTML files.")
