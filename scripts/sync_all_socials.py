#!/usr/bin/env python3
"""
Wellco BD (wellcobd.com) — Site-Wide 5-Platform Social Media Icon & Schema Sync
Ensures Facebook, Instagram, YouTube, X (@solarwellbd), and LinkedIn are cleanly linked
in EVERY public HTML page footer, LocalBusiness sameAs JSON-LD, llms.txt, llms-full.txt,
and generator templates (scripts/build_store.py & scripts/build_seo_wave4.py).
"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

SOCIAL_URLS = {
    "facebook": "https://www.facebook.com/profile.php?id=61597932463797",
    "instagram": "https://www.instagram.com/solarwellbd/",
    "youtube": "https://www.youtube.com/channel/UCi44YO7HN-TLy3rCurGN7Uw",
    "x": "https://x.com/solarwellbd",
    "linkedin": "https://www.linkedin.com/in/solar-well-3b52a645a/",
}

FULL_SOCIAL_ROW = f"""        <div class="v-social-row" aria-label="Wellco BD Social Media">
          <a class="v-social-btn" href="{SOCIAL_URLS['facebook']}" target="_blank" rel="noopener" aria-label="Facebook — Solar Well">
            <svg viewBox="0 0 24 24"><path d="M14 13.5h2.5l1-4H14v-2c0-1.03 0-2 2-2h1.5V2.14c-.326-.043-1.557-.14-2.857-.14C11.928 2 10 3.657 10 6.7v2.8H7v4h3V22h4v-8.5z"/></svg>
          </a>
          <a class="v-social-btn" href="{SOCIAL_URLS['instagram']}" target="_blank" rel="noopener" aria-label="Instagram — Solar Well">
            <svg viewBox="0 0 24 24"><path d="M12 2.2c3.2 0 3.584.012 4.85.07 1.17.054 1.97.24 2.43.418.61.236 1.045.52 1.503.978.458.458.742.893.978 1.503.178.46.364 1.26.418 2.43.058 1.266.07 1.65.07 4.85s-.012 3.584-.07 4.85c-.054 1.17-.24 1.97-.418 2.43a4.06 4.06 0 0 1-.978 1.503 4.06 4.06 0 0 1-1.503.978c-.46.178-1.26.364-2.43.418-1.266.058-1.65.07-4.85.07s-3.584-.012-4.85-.07c-1.17-.054-1.97-.24-2.43-.418a4.06 4.06 0 0 1-1.503-.978 4.06 4.06 0 0 1-.978-1.503c-.178-.46-.364-1.26-.418-2.43C2.212 15.584 2.2 15.2 2.2 12s.012-3.584.07-4.85c.054-1.17.24-1.97.418-2.43a4.06 4.06 0 0 1 .978-1.503 4.06 4.06 0 0 1 1.503-.978c.46-.178 1.26-.364 2.43-.418C8.416 2.212 8.8 2.2 12 2.2zm0 3.638a6.162 6.162 0 1 0 0 12.324 6.162 6.162 0 0 0 0-12.324zm0 10.162a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.406-11.845a1.44 1.44 0 1 0 0 2.88 1.44 1.44 0 0 0 0-2.88z"/></svg>
          </a>
          <a class="v-social-btn" href="{SOCIAL_URLS['youtube']}" target="_blank" rel="noopener" aria-label="YouTube — Solar Well Bangladesh">
            <svg viewBox="0 0 24 24"><path d="M23.5 6.2a3.02 3.02 0 0 0-2.12-2.14C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.38.56A3.02 3.02 0 0 0 .5 6.2C0 8.08 0 12 0 12s0 3.92.5 5.8a3.02 3.02 0 0 0 2.12 2.14c1.88.56 9.38.56 9.38.56s7.5 0 9.38-.56a3.02 3.02 0 0 0 2.12-2.14C24 15.92 24 12 24 12s0-3.92-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>
          </a>
          <a class="v-social-btn" href="{SOCIAL_URLS['x']}" target="_blank" rel="noopener" aria-label="X (Twitter) — @solarwellbd">
            <svg viewBox="0 0 24 24"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>
          </a>
          <a class="v-social-btn" href="{SOCIAL_URLS['linkedin']}" target="_blank" rel="noopener" aria-label="LinkedIn — Solar Well">
            <svg viewBox="0 0 24 24"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg>
          </a>
        </div>"""

SOCIAL_ROW_RE = re.compile(r'[ \t]*<div class="v-social-row"[^>]*>.*?</div>', re.S)

SAME_AS_OLD = '''    "sameAs": [
      "https://www.youtube.com/channel/UCi44YO7HN-TLy3rCurGN7Uw",
      "https://www.facebook.com/profile.php?id=61597932463797",
      "https://www.instagram.com/solarwellbd/"
    ],'''

SAME_AS_NEW = f'''    "sameAs": [
      "{SOCIAL_URLS['youtube']}",
      "{SOCIAL_URLS['facebook']}",
      "{SOCIAL_URLS['instagram']}",
      "{SOCIAL_URLS['x']}",
      "{SOCIAL_URLS['linkedin']}"
    ],'''


def main() -> None:
    updated_social_row = 0
    added_compact_social = 0

    for html_file in sorted(ROOT.rglob("*.html")):
        if html_file.name == "google2be90dd5bd0a8693.html":
            continue
        txt = html_file.read_text(encoding="utf-8")
        orig = txt

        if SOCIAL_ROW_RE.search(txt):
            txt = SOCIAL_ROW_RE.sub(FULL_SOCIAL_ROW, txt)
            updated_social_row += 1
        elif '<footer class="virya-footer">' in txt and "v-social-row" not in txt:
            # Compact footers (product detail, checkout, delivery-return-policy)
            txt = re.sub(
                r'<footer class="virya-footer">\s*<div class="vf-bottom">',
                f'<footer class="virya-footer">\n    <div style="max-width:1280px;margin:0 auto 14px;display:flex;justify-content:center;">\n{FULL_SOCIAL_ROW}\n    </div>\n    <div class="vf-bottom">',
                txt,
                count=1,
            )
            if "v-social-row" in txt:
                added_compact_social += 1

        if SAME_AS_OLD in txt:
            txt = txt.replace(SAME_AS_OLD, SAME_AS_NEW)

        if txt != orig:
            html_file.write_text(txt, encoding="utf-8")

    # Also update build_seo_wave4.py and build_store.py templates so future regenerations keep all 5 icons
    w4 = ROOT / "scripts" / "build_seo_wave4.py"
    w4_txt = w4.read_text(encoding="utf-8")
    if SOCIAL_ROW_RE.search(w4_txt):
        w4.write_text(SOCIAL_ROW_RE.sub(FULL_SOCIAL_ROW, w4_txt), encoding="utf-8")

    bs = ROOT / "scripts" / "build_store.py"
    bs_txt = bs.read_text(encoding="utf-8")
    if "v-social-row" not in bs_txt and '<footer class="virya-footer">\n    <div class="vf-bottom">' in bs_txt:
        bs_txt = bs_txt.replace(
            '<footer class="virya-footer">\n    <div class="vf-bottom">',
            f'<footer class="virya-footer">\n    <div style="max-width:1280px;margin:0 auto 14px;display:flex;justify-content:center;">\n{FULL_SOCIAL_ROW}\n    </div>\n    <div class="vf-bottom">',
        )
        bs.write_text(bs_txt, encoding="utf-8")

    # Update llms.txt & llms-full.txt
    llms = ROOT / "llms.txt"
    ltxt = llms.read_text(encoding="utf-8")
    if SOCIAL_URLS["x"] not in ltxt:
        ltxt = ltxt.replace(
            f"- **YouTube Channel:** {SOCIAL_URLS['youtube']}",
            f"- **Official Social Channels:** [YouTube]({SOCIAL_URLS['youtube']}) · [Facebook]({SOCIAL_URLS['facebook']}) · [Instagram]({SOCIAL_URLS['instagram']}) · [X (@solarwellbd)]({SOCIAL_URLS['x']}) · [LinkedIn]({SOCIAL_URLS['linkedin']})",
        )
        llms.write_text(ltxt, encoding="utf-8")

    llms_f = ROOT / "llms-full.txt"
    lftxt = llms_f.read_text(encoding="utf-8")
    if SOCIAL_URLS["x"] not in lftxt:
        lftxt = lftxt.replace(
            f"Official Social Profiles: YouTube {SOCIAL_URLS['youtube']} | Facebook {SOCIAL_URLS['facebook']} | Instagram {SOCIAL_URLS['instagram']}",
            f"Official Social Profiles: YouTube {SOCIAL_URLS['youtube']} | Facebook {SOCIAL_URLS['facebook']} | Instagram {SOCIAL_URLS['instagram']} | X {SOCIAL_URLS['x']} | LinkedIn {SOCIAL_URLS['linkedin']}",
        )
        llms_f.write_text(lftxt, encoding="utf-8")

    # Verify every public HTML file now contains all 5 social links
    missing = []
    for html_file in sorted(ROOT.rglob("*.html")):
        if html_file.name == "google2be90dd5bd0a8693.html":
            continue
        t = html_file.read_text(encoding="utf-8")
        for k, u in SOCIAL_URLS.items():
            if u not in t:
                missing.append((html_file.relative_to(ROOT).as_posix(), k))

    print(f"SOCIAL SYNC DONE: updated={updated_social_row}, added_compact={added_compact_social}, missing={len(missing)}")
    if missing:
        for m in missing[:20]:
            print("  MISSING:", m)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
