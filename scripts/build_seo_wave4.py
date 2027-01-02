#!/usr/bin/env python3
"""
Wellco BD (wellcobd.com) — Wave 4 Google Page-1 SEO & Bangla Silo Builder
Generates:
  - 5 Bangla (/bn/) Mirror Hub Pages:
      bn/industrial-solar-epc.html
      bn/home-farmhouse-solar.html
      bn/solar-street-lamps.html
      bn/blog.html
      bn/contact.html
  - 4 Page-1 Capture Pillar Guides (2 EN + 2 BN):
      blog/best-solar-epc-company-bangladesh-buyers-guide-2027.html
      bn/blog/best-solar-company-bangladesh-guide-2027.html
      blog/5kw-10kw-solar-system-price-bangladesh-2027.html
      bn/blog/5kw-10kw-solar-system-price-bangladesh-2027.html
  - Updates Bangla nav links across existing /bn/ pages so Bangla crawl equity stays inside /bn/.
  - Enforces 0 CJK characters and validates all JSON-LD blocks.
"""
from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

FONTS_HTML = """  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=optional" onload="this.onload=null;this.rel='stylesheet'" />
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=optional" /></noscript>"""

ICONS_HTML = """  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png" />
  <link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <link rel="manifest" href="/site.webmanifest" />
  <link rel="ard" href="/.well-known/ard.json" />"""

SOCIAL_ROW = """        <div class="v-social-row" aria-label="Wellco BD Social Media">
          <a class="v-social-btn" href="https://www.facebook.com/profile.php?id=61597932463797" target="_blank" rel="noopener" aria-label="Facebook — Solar Well">
            <svg viewBox="0 0 24 24"><path d="M14 13.5h2.5l1-4H14v-2c0-1.03 0-2 2-2h1.5V2.14c-.326-.043-1.557-.14-2.857-.14C11.928 2 10 3.657 10 6.7v2.8H7v4h3V22h4v-8.5z"/></svg>
          </a>
          <a class="v-social-btn" href="https://www.instagram.com/solarwellbd/" target="_blank" rel="noopener" aria-label="Instagram — Solar Well">
            <svg viewBox="0 0 24 24"><path d="M12 2.2c3.2 0 3.584.012 4.85.07 1.17.054 1.97.24 2.43.418.61.236 1.045.52 1.503.978.458.458.742.893.978 1.503.178.46.364 1.26.418 2.43.058 1.266.07 1.65.07 4.85s-.012 3.584-.07 4.85c-.054 1.17-.24 1.97-.418 2.43a4.06 4.06 0 0 1-.978 1.503 4.06 4.06 0 0 1-1.503.978c-.46.178-1.26.364-2.43.418-1.266.058-1.65.07-4.85.07s-3.584-.012-4.85-.07c-1.17-.054-1.97-.24-2.43-.418a4.06 4.06 0 0 1-1.503-.978 4.06 4.06 0 0 1-.978-1.503c-.178-.46-.364-1.26-.418-2.43C2.212 15.584 2.2 15.2 2.2 12s.012-3.584.07-4.85c.054-1.17.24-1.97.418-2.43a4.06 4.06 0 0 1 .978-1.503 4.06 4.06 0 0 1 1.503-.978c.46-.178 1.26-.364 2.43-.418C8.416 2.212 8.8 2.2 12 2.2zm0 3.638a6.162 6.162 0 1 0 0 12.324 6.162 6.162 0 0 0 0-12.324zm0 10.162a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.406-11.845a1.44 1.44 0 1 0 0 2.88 1.44 1.44 0 0 0 0-2.88z"/></svg>
          </a>
          <a class="v-social-btn" href="https://www.youtube.com/channel/UCi44YO7HN-TLy3rCurGN7Uw" target="_blank" rel="noopener" aria-label="YouTube — Solar Well Bangladesh">
            <svg viewBox="0 0 24 24"><path d="M23.5 6.2a3.02 3.02 0 0 0-2.12-2.14C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.38.56A3.02 3.02 0 0 0 .5 6.2C0 8.08 0 12 0 12s0 3.92.5 5.8a3.02 3.02 0 0 0 2.12 2.14c1.88.56 9.38.56 9.38.56s7.5 0 9.38-.56a3.02 3.02 0 0 0 2.12-2.14C24 15.92 24 12 24 12s0-3.92-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>
          </a>
          <a class="v-social-btn" href="https://x.com/solarwellbd" target="_blank" rel="noopener" aria-label="X (Twitter) — @solarwellbd">
            <svg viewBox="0 0 24 24"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>
          </a>
          <a class="v-social-btn" href="https://www.linkedin.com/in/solar-well-3b52a645a/" target="_blank" rel="noopener" aria-label="LinkedIn — Solar Well">
            <svg viewBox="0 0 24 24"><path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/></svg>
          </a>
        </div>"""


def header_html(lang: str, depth: int, alt_href: str) -> str:
    prefix = "../" * depth
    if lang == "bn":
        bn_base = "" if depth == 1 else "../"
        return f"""  <header class="virya-header" id="virya-header">
    <a href="{bn_base}index.html" class="v-brand">
      <img src="{prefix}assets/logos/wellco_logo.png" alt="ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড — ঢাকা, বাংলাদেশে সোলার EPC ও MEP অফিশিয়াল লোগো" width="128" height="128" decoding="async" />
      <div><strong>WELLCO BD × SOLARWELL</strong></div>
    </a>
    <nav class="v-nav">
      <a href="{bn_base}industrial-solar-epc.html">সমাধানসমূহ</a>
      <a href="{bn_base}products.html">প্রোডাক্টস</a>
      <a href="{bn_base}home-farmhouse-solar.html">হোম সোলার</a>
      <a href="{bn_base}blog.html">ব্লগ</a>
      <a href="{bn_base}roi-calculator.html">ROI ক্যালকুলেটর</a>
      <a href="{bn_base}contact.html">যোগাযোগ</a>
    </nav>
    <div class="v-header-right">
      <a href="{alt_href}" class="v-lang">EN</a>
    </div>
  </header>"""
    return f"""  <header class="virya-header" id="virya-header">
    <a href="{prefix}index.html" class="v-brand">
      <img src="{prefix}assets/logos/wellco_logo.png" alt="Wellco BD Electromechanical Co. Ltd. — Official Solar EPC &amp; MEP Logo, Dhaka, Bangladesh" width="128" height="128" decoding="async" />
      <div><strong>WELLCO BD × SOLARWELL</strong></div>
    </a>
    <nav class="v-nav">
      <a href="{prefix}industrial-solar-epc.html">Solutions</a>
      <a href="{prefix}products.html">Products</a>
      <a href="{prefix}index.html#projects">Projects</a>
      <a href="{prefix}blog.html">Blog</a>
      <a href="{prefix}roi-calculator.html">ROI Calculator</a>
      <a href="{prefix}faq.html">FAQ</a>
      <a href="{prefix}contact.html">Contact</a>
    </nav>
    <div class="v-header-right">
      <a href="{alt_href}" class="v-lang">বাংলা</a>
    </div>
  </header>"""


def footer_html(lang: str, depth: int) -> str:
    prefix = "../" * depth
    if lang == "bn":
        bn_base = "" if depth == 1 else "../"
        return f"""  <footer class="virya-footer">
    <div class="vf-grid">
      <div class="vf-col">
        <p class="vf-heading">WELLCO BD × SOLARWELL</p>
        <p style="margin:0; font-size:14px; color:rgba(238,232,226,0.78); line-height:1.6;">
          বাংলাদেশে নিবন্ধিত সোলার EPC কোম্পানি — ইন্ডাস্ট্রিয়াল সোলার, বিল্ডিং MEP ও BESS, সোলার স্ট্রিট লাইট এবং হোম/ফার্মহাউস হাইব্রিড সোলার (RJSC No. C-211045/2026)।
        </p>
{SOCIAL_ROW}
      </div>
      <div class="vf-col">
        <p class="vf-heading">সমাধান ও ক্যাটালগ</p>
        <ul>
          <li><a href="{bn_base}industrial-solar-epc.html">ইন্ডাস্ট্রিয়াল ও গার্মেন্টস সোলার EPC</a></li>
          <li><a href="{bn_base}home-farmhouse-solar.html">হোম ও ফার্মহাউস হাইব্রিড সোলার</a></li>
          <li><a href="{bn_base}solar-street-lamps.html">সোলার স্ট্রিট ও রোড লাইট</a></li>
          <li><a href="{bn_base}products.html">প্রোডাক্ট ক্যাটালগ</a></li>
          <li><a href="{prefix}building-mep-bess.html">বিল্ডিং MEP ও BESS</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">টুলস ও রিসোর্স</p>
        <ul>
          <li><a href="{bn_base}roi-calculator.html">বাংলাদেশ সোলার ROI ক্যালকুলেটর</a></li>
          <li><a href="{bn_base}blog.html">বাংলা সোলার ব্লগ ও গাইড</a></li>
          <li><a href="{bn_base}solar-epc-gazipur-savar.html">গাজীপুর ও সাভার সোলার EPC</a></li>
          <li><a href="{bn_base}solar-epc-chattogram.html">চট্টগ্রাম সোলার EPC</a></li>
          <li><a href="{bn_base}solar-epc-dhaka-narayanganj.html">ঢাকা ও নারায়ণগঞ্জ সোলার EPC</a></li>
          <li><a href="{bn_base}contact.html">যোগাযোগ ও ফ্রি সাইট সার্ভে</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">সরাসরি যোগাযোগ</p>
        <ul>
          <li>WhatsApp: <a href="https://wa.me/8801352424213" target="_blank" rel="noopener">+880 1352-424213</a></li>
          <li>Email: <a href="mailto:solarwellbd@gmail.com">solarwellbd@gmail.com</a></li>
          <li>YouTube: <a href="https://www.youtube.com/channel/UCi44YO7HN-TLy3rCurGN7Uw" target="_blank" rel="noopener">Solar Well Bangladesh</a></li>
          <li>বারিধারা DOHS, ঢাকা ১২০৬, বাংলাদেশ</li>
        </ul>
      </div>
    </div>
    <div class="vf-bottom">
      <div>© 2027 WELLCO BD × SOLARWELL (Wellco BD Electromechanical Co. Ltd.) · RJSC No. C-211045/2026</div>
      <div><a href="{prefix}privacy-policy.html">Privacy</a> · <a href="{prefix}terms.html">Terms</a> · <a href="{bn_base}delivery-return-policy.html">Delivery &amp; Refund</a></div>
    </div>
  </footer>
  <a class="wa-float" href="https://wa.me/8801352424213?text=%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20%E0%A6%95%E0%A7%8B%E0%A6%9F%E0%A7%87%E0%A6%B6%E0%A6%A8%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
    <span>WhatsApp +880 1352-424213</span>
  </a>
  <script defer src="{prefix}subpage-3d.js?v=20270102a"></script>
  <script defer src="{prefix}app.js?v=20261230a"></script>"""
    return f"""  <footer class="virya-footer">
    <div class="vf-grid">
      <div class="vf-col">
        <p class="vf-heading">WELLCO BD × SOLARWELL</p>
        <p style="margin:0; font-size:14px; color:rgba(238,232,226,0.78); line-height:1.6;">
          Turnkey Solar EPC, Building MEP &amp; BESS, Commercial Solar Street Lamps, and Home Hybrid Solar registered in Dhaka, Bangladesh (RJSC No. C-211045/2026).
        </p>
{SOCIAL_ROW}
      </div>
      <div class="vf-col">
        <p class="vf-heading">Solutions &amp; Catalog</p>
        <ul>
          <li><a href="{prefix}industrial-solar-epc.html">Industrial &amp; RMG Solar EPC</a></li>
          <li><a href="{prefix}home-farmhouse-solar.html">Home &amp; Farmhouse Hybrid Solar</a></li>
          <li><a href="{prefix}solar-street-lamps.html">Solar Street &amp; Ad Lamps</a></li>
          <li><a href="{prefix}products.html">Products &amp; Road Lamps Catalog</a></li>
          <li><a href="{prefix}building-mep-bess.html">Building MEP &amp; BESS</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">Regional Hubs &amp; Tools</p>
        <ul>
          <li><a href="{prefix}roi-calculator.html">Bangladesh Solar ROI Calculator</a></li>
          <li><a href="{prefix}blog.html">Solar &amp; MEP Insights Blog</a></li>
          <li><a href="{prefix}solar-epc-gazipur-savar.html">Gazipur &amp; Savar Solar EPC</a></li>
          <li><a href="{prefix}solar-epc-chattogram.html">Chattogram Solar EPC</a></li>
          <li><a href="{prefix}solar-epc-dhaka-narayanganj.html">Dhaka &amp; Narayanganj Solar EPC</a></li>
          <li><a href="{prefix}contact.html">Contact &amp; Free Site Survey</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">Direct Contact</p>
        <ul>
          <li>WhatsApp: <a href="https://wa.me/8801352424213" target="_blank" rel="noopener">+880 1352-424213</a></li>
          <li>Email: <a href="mailto:solarwellbd@gmail.com">solarwellbd@gmail.com</a></li>
          <li>YouTube: <a href="https://www.youtube.com/channel/UCi44YO7HN-TLy3rCurGN7Uw" target="_blank" rel="noopener">Solar Well Bangladesh</a></li>
          <li>Baridhara DOHS, Dhaka 1206, Bangladesh</li>
        </ul>
      </div>
    </div>
    <div class="vf-bottom">
      <div>© 2027 WELLCO BD × SOLARWELL (Wellco BD Electromechanical Co. Ltd.) · RJSC No. C-211045/2026</div>
      <div><a href="{prefix}privacy-policy.html">Privacy</a> · <a href="{prefix}terms.html">Terms</a> · <a href="{prefix}delivery-return-policy.html">Delivery &amp; Refund</a></div>
    </div>
  </footer>
  <a class="wa-float" href="https://wa.me/8801352424213?text=Hello%20Wellco%20BD%2C%20I%20would%20like%20a%20solar%20quote%20in%20Bangladesh." target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
    <span>WhatsApp +880 1352-424213</span>
  </a>
  <script defer src="{prefix}subpage-3d.js?v=20270102a"></script>
  <script defer src="{prefix}app.js?v=20261230a"></script>"""


def write_checked(rel_path: str, content: str) -> None:
    if CJK_RE.search(content):
        raise ValueError(f"CJK character detected in {rel_path}")
    # Validate all JSON-LD scripts
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', content, re.S):
        json.loads(m.group(1))
    out = ROOT / rel_path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")
    print(f"WROTE {rel_path} ({len(content):,} bytes)")


def build_article_page(cfg: dict) -> None:
    lang = cfg["lang"]
    depth = 2 if lang == "bn" else 1
    prefix = "../" * depth
    is_bn = lang == "bn"
    en_url = f"https://wellcobd.com/{cfg['en_rel']}"
    bn_url = f"https://wellcobd.com/{cfg['bn_rel']}"
    canon = bn_url if is_bn else en_url
    alt_href = f"{prefix}{cfg['en_rel']}" if is_bn else f"{prefix}{cfg['bn_rel']}"
    blog_href = "../blog.html" if is_bn else "../blog.html"
    home_href = "../index.html" if is_bn else "../index.html"
    roi_href = "../roi-calculator.html" if is_bn else "../roi-calculator.html"

    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": cfg["h1"],
        "description": cfg["desc"],
        "image": [f"https://wellcobd.com/{cfg['img1']}", f"https://wellcobd.com/{cfg['img2']}"],
        "inLanguage": "bn-BD" if is_bn else "en-BD",
        "datePublished": "2027-01-02",
        "dateModified": "2027-01-02",
        "author": {"@type": "Organization", "name": "Wellco BD Electromechanical Co. Ltd.", "url": "https://wellcobd.com/"},
        "publisher": {
            "@type": "Organization",
            "name": "Wellco BD Electromechanical Co. Ltd.",
            "logo": {"@type": "ImageObject", "url": "https://wellcobd.com/assets/logos/wellco_logo.png"},
        },
        "mainEntityOfPage": canon,
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in cfg["faqs"]
        ],
    }
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম" if is_bn else "Home", "item": "https://wellcobd.com/bn/" if is_bn else "https://wellcobd.com/"},
            {"@type": "ListItem", "position": 2, "name": "ব্লগ" if is_bn else "Blog", "item": "https://wellcobd.com/bn/blog.html" if is_bn else "https://wellcobd.com/blog.html"},
            {"@type": "ListItem", "position": 3, "name": cfg["h1"], "item": canon},
        ],
    }

    faq_html = "\n".join(
        f'<details class="v-faq-item" {"open" if idx == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for idx, (q, a) in enumerate(cfg["faqs"])
    )

    rel_links_html = "\n".join(
        f'<li><a href="{href}">{label}</a></li>' for label, href in cfg["related_links"]
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{cfg['title']}</title>
  <meta name="description" content="{cfg['desc']}" />
  <link rel="canonical" href="{canon}" />
  <link rel="alternate" hreflang="en-BD" href="{en_url}" />
  <link rel="alternate" hreflang="bn-BD" href="{bn_url}" />
  <link rel="alternate" hreflang="x-default" href="{en_url}" />
{ICONS_HTML}
  <meta property="og:type" content="article" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:title" content="{cfg['h1']}" />
  <meta property="og:description" content="{cfg['desc']}" />
  <meta property="og:image" content="https://wellcobd.com/{cfg['img1']}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="750" />
  <meta property="og:image:alt" content="{cfg['img1_alt']}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="https://wellcobd.com/{cfg['img1']}" />
  <meta name="twitter:image:alt" content="{cfg['img1_alt']}" />
{FONTS_HTML}
  <link rel="preload" as="image" href="{prefix}assets/img/hero_poster.webp" fetchpriority="high" />
  <link rel="stylesheet" href="{prefix}styles.css?v=20270102f" />
  <script defer src="{prefix}tracking.js?v=20270102e"></script>
  <script type="application/ld+json">{json.dumps(article_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(bc_ld, ensure_ascii=False)}</script>
</head>
<body>
{header_html(lang, depth, alt_href)}
  <main>
    <section class="sub-hero">
      <img class="sub-hero-poster" src="{prefix}assets/img/hero_poster.webp" alt="{cfg['img1_alt']}" width="1280" height="720" fetchpriority="high" decoding="sync" />
      <canvas class="sub-hero-canvas" data-frames-base="{prefix}assets/frames/" data-poster="{prefix}assets/img/hero_poster.webp" aria-hidden="true"></canvas>
      <div class="sub-hero-scrim" aria-hidden="true"></div>
      <div class="inner">
        <div class="v-breadcrumb"><a href="{home_href}">{'হোম' if is_bn else 'Home'}</a> / <a href="{blog_href}">{'ব্লগ' if is_bn else 'Blog'}</a> / {cfg['kicker']}</div>
        <div class="v-kicker">{cfg['kicker']} · UPDATED 2027-01-02</div>
        <h1 style="font-size: clamp(30px, 4.4vw, 54px);">{cfg['h1']}</h1>
        <p class="sub-lead">{cfg['desc']}</p>
        <div class="hero-cta">
          <a href="{roi_href}" class="v-btn v-btn-orange">{'সোলার ROI হিসাব করুন' if is_bn else 'Calculate Your Solar ROI'}</a>
          <a href="{alt_href}" class="v-btn v-btn-outline-light">{'Read in English' if is_bn else 'বাংলায় পড়ুন'}</a>
        </div>
      </div>
    </section>

    <section class="band band-beige">
      <div class="inner">
        <div class="v-article-grid">
          <article class="v-article-body">
            <div class="v-geo-answer-box">
              <strong class="geo-kicker">{'সংক্ষিপ্ত উত্তর · QUICK ENGINEERING SUMMARY' if is_bn else 'KEY TAKEAWAY · QUICK ENGINEERING SUMMARY'}</strong>
              <p style="margin:0;">{cfg['geo_summary']}</p>
            </div>
            <figure class="v-figure">
              <img src="{prefix}{cfg['img1']}" alt="{cfg['img1_alt']}" width="1200" height="750" loading="eager" fetchpriority="high" decoding="async" />
              <figcaption><span>{cfg['img1_cap']}</span><span class="v-figure-badge">{'৩ডি ভিজ্যুয়ালাইজেশন' if is_bn else '3D VISUALIZATION'}</span></figcaption>
            </figure>

{cfg['body_html']}

            <figure class="v-figure">
              <img src="{prefix}{cfg['img2']}" alt="{cfg['img2_alt']}" width="1200" height="900" loading="lazy" decoding="async" />
              <figcaption><span>{cfg['img2_cap']}</span><span class="v-figure-badge">{'ইঞ্জিনিয়ারিং রেফারেন্স' if is_bn else 'ENGINEERING REF'}</span></figcaption>
            </figure>

            <h2>{'সাধারণ প্রশ্নাবলী (FAQ)' if is_bn else 'Frequently Asked Questions'}</h2>
            <div class="v-faq-list">{faq_html}</div>
          </article>

          <aside class="v-sidebar">
            <div class="v-side-card">
              <h3>{'ফ্রি সাইট সার্ভে ও BOQ কোটেশন' if is_bn else 'Get a Free Site Survey &amp; BOQ'}</h3>
              <p>{'ঢাকা, গাজীপুর, সাভার, নারায়ণগঞ্জ ও চট্টগ্রামে সরাসরি সোলার ও MEP কোটেশনের জন্য হোয়াটসঅ্যাপ করুন।' if is_bn else 'Message our Dhaka engineering desk directly for an itemized Bangladesh solar EPC or home hybrid BOQ.'}</p>
              <a href="https://wa.me/8801352424213?text={cfg['wa_prefill']}" target="_blank" rel="noopener" class="v-btn v-btn-orange v-btn-sm" style="width:100%;">WhatsApp +880 1352-424213</a>
              <a href="{roi_href}" class="v-btn v-btn-outline-dark v-btn-sm" style="width:100%;margin-top:10px;">{'সোলার ROI ক্যালকুলেটর' if is_bn else 'Launch ROI Calculator'}</a>
            </div>
            <div class="v-side-card">
              <h3>{'সম্পর্কিত গাইড ও সার্ভিস' if is_bn else 'Related Guides &amp; Hubs'}</h3>
              <ul class="v-side-links">{rel_links_html}</ul>
            </div>
          </aside>
        </div>
      </div>
    </section>
  </main>
{footer_html(lang, depth)}
</body>
</html>
"""
    write_checked(cfg["rel_path"], html_doc)


def build_bn_solution_page(cfg: dict) -> None:
    en_url = f"https://wellcobd.com/{cfg['en_rel']}"
    bn_url = f"https://wellcobd.com/{cfg['bn_rel']}"
    service_ld = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": cfg["h1"],
        "serviceType": cfg["service_type"],
        "description": cfg["desc"],
        "areaServed": "Bangladesh",
        "provider": {
            "@type": "LocalBusiness",
            "name": "Wellco BD Electromechanical Co. Ltd.",
            "url": "https://wellcobd.com/",
            "telephone": "+8801352424213",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS",
                "addressLocality": "Dhaka",
                "postalCode": "1206",
                "addressCountry": "BD",
            },
        },
        "image": f"https://wellcobd.com/{cfg['img1']}",
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in cfg["faqs"]
        ],
    }
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম", "item": "https://wellcobd.com/bn/"},
            {"@type": "ListItem", "position": 2, "name": cfg["crumb"], "item": bn_url},
        ],
    }
    faq_html = "\n".join(
        f'<details class="v-faq-item" {"open" if idx == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for idx, (q, a) in enumerate(cfg["faqs"])
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="bn">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{cfg['title']}</title>
  <meta name="description" content="{cfg['desc']}" />
  <link rel="canonical" href="{bn_url}" />
  <link rel="alternate" hreflang="en-BD" href="{en_url}" />
  <link rel="alternate" hreflang="bn-BD" href="{bn_url}" />
  <link rel="alternate" hreflang="x-default" href="{en_url}" />
{ICONS_HTML}
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{bn_url}" />
  <meta property="og:title" content="{cfg['title']}" />
  <meta property="og:description" content="{cfg['desc']}" />
  <meta property="og:image" content="https://wellcobd.com/{cfg['img1']}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="750" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="https://wellcobd.com/{cfg['img1']}" />
{FONTS_HTML}
  <link rel="preload" as="image" href="../assets/img/hero_poster.webp" fetchpriority="high" />
  <link rel="stylesheet" href="../styles.css?v=20270102f" />
  <script defer src="../tracking.js?v=20270102e"></script>
  <script type="application/ld+json">{json.dumps(service_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(bc_ld, ensure_ascii=False)}</script>
</head>
<body>
{header_html("bn", 1, "../" + cfg["en_rel"])}
  <main>
    <section class="sub-hero">
      <img class="sub-hero-poster" src="../assets/img/hero_poster.webp" alt="{cfg['img1_alt']}" width="1280" height="720" fetchpriority="high" decoding="sync" />
      <canvas class="sub-hero-canvas" data-frames-base="../assets/frames/" data-poster="../assets/img/hero_poster.webp" aria-hidden="true"></canvas>
      <div class="sub-hero-scrim" aria-hidden="true"></div>
      <div class="inner">
        <div class="v-breadcrumb"><a href="index.html">হোম</a> / {cfg['crumb']}</div>
        <div class="v-kicker">{cfg['kicker']}</div>
        <h1 style="font-size: clamp(30px, 4.4vw, 54px);">{cfg['h1']}</h1>
        <p class="sub-lead">{cfg['desc']}</p>
        <div class="hero-cta">
          <a href="https://wa.me/8801352424213?text={cfg['wa_prefill']}" target="_blank" rel="noopener" class="v-btn v-btn-orange">হোয়াটসঅ্যাপ +880 1352-424213</a>
          <a href="roi-calculator.html" class="v-btn v-btn-outline-light">সোলার ROI হিসাব করুন</a>
          <a href="../{cfg['en_rel']}" class="v-btn v-btn-outline-light">English Version</a>
        </div>
      </div>
    </section>

    <section class="band band-beige">
      <div class="inner">
        <div class="v-article-grid">
          <article class="v-article-body">
            <div class="v-geo-answer-box">
              <strong class="geo-kicker">সংক্ষিপ্ত ইঞ্জিনিয়ারিং সারসংক্ষেপ</strong>
              <p style="margin:0;">{cfg['geo_summary']}</p>
            </div>
            <figure class="v-figure">
              <img src="../{cfg['img1']}" alt="{cfg['img1_alt']}" width="1200" height="750" loading="eager" fetchpriority="high" decoding="async" />
              <figcaption><span>{cfg['img1_cap']}</span><span class="v-figure-badge">৩ডি ভিজ্যুয়ালাইজেশন</span></figcaption>
            </figure>

{cfg['body_html']}

            <h2>সাধারণ প্রশ্নাবলী (FAQ)</h2>
            <div class="v-faq-list">{faq_html}</div>
          </article>

          <aside class="v-sidebar">
            <div class="v-side-card">
              <h3>ফ্রি সাইট সার্ভে ও কোটেশন</h3>
              <p>ঢাকার বারিধারা DOHS অফিস থেকে ৪৮ ঘণ্টার মধ্যে সাইট সার্ভে ও সম্পূর্ণ BOQ কোটেশন।</p>
              <a href="https://wa.me/8801352424213?text={cfg['wa_prefill']}" target="_blank" rel="noopener" class="v-btn v-btn-orange v-btn-sm" style="width:100%;">WhatsApp +880 1352-424213</a>
              <a href="roi-calculator.html" class="v-btn v-btn-outline-dark v-btn-sm" style="width:100%;margin-top:10px;">বিদ্যুৎ বিল সাশ্রয় হিসাব করুন</a>
            </div>
            <div class="v-side-card">
              <h3>অন্যান্য বাংলা সোলার সার্ভিস</h3>
              <ul class="v-side-links">
                <li><a href="industrial-solar-epc.html">ইন্ডাস্ট্রিয়াল ও গার্মেন্টস সোলার EPC</a></li>
                <li><a href="home-farmhouse-solar.html">হোম ও ফার্মহাউস হাইব্রিড সোলার</a></li>
                <li><a href="solar-street-lamps.html">সোলার স্ট্রিট ও রোড লাইট</a></li>
                <li><a href="solar-epc-gazipur-savar.html">গাজীপুর ও সাভার সোলার EPC</a></li>
                <li><a href="solar-epc-chattogram.html">চট্টগ্রাম সোলার EPC</a></li>
                <li><a href="solar-epc-dhaka-narayanganj.html">ঢাকা ও নারায়ণগঞ্জ সোলার EPC</a></li>
                <li><a href="blog.html">সকল বাংলা সোলার গাইড</a></li>
              </ul>
            </div>
          </aside>
        </div>
      </div>
    </section>
  </main>
{footer_html("bn", 1)}
</body>
</html>
"""
    write_checked(cfg["bn_rel"], html_doc)


def build_bn_blog_hub() -> None:
    cards = [
        (
            "blog/best-solar-company-bangladesh-guide-2027.html",
            "বাংলা ক্রেতা গাইড · সোলার কোম্পানি",
            "blog_3d_rmg_rooftop_cost.webp",
            "2027-01-02 · WELLCO BD",
            "বাংলাদেশের সেরা সোলার কোম্পানি ও EPC নির্বাচন গাইড ২০২৭ (SREDA চেকলিস্ট)",
            "বাংলাদেশে ভালো সোলার ও EPC কোম্পানি বাছাই করার ৭টি মূল মানদণ্ড — SREDA অনুমোদন, Tier-1 প্যানেল, ছাদ লিক-প্রুফ মাউন্টিং, ওয়ারেন্টি ও লোকাল সার্ভিস।",
        ),
        (
            "blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
            "বাংলা প্রাইস গাইড · ৫ ও ১০ কিলোওয়াট",
            "blog_3d_home_hybrid_villa.webp",
            "2027-01-02 · WELLCO BD",
            "বাংলাদেশে ৫ কিলোওয়াট ও ১০ কিলোওয়াট সোলার সিস্টেমের দাম ২০২৭ (অন-গ্রিড ও হাইব্রিড)",
            "ডুপ্লেক্স বাড়ি, ফার্মহাউস ও কমার্শিয়াল ভবনের জন্য ৫ ও ১০ কিলোওয়াট অন-গ্রিড এবং LiFePO4 হাইব্রিড সোলার সিস্টেমের খরচ, লোড ক্যাপাসিটি ও মাসিক বিল সাশ্রয়ের হিসাব।",
        ),
        (
            "blog/bangladesh-fuel-diesel-hike-us-iran-war-solar-shield-2027.html",
            "বাংলা এনার্জি নিউজ · জ্বালানি সংকট",
            "render_3d_dhaka_fuel_shield_solar.webp",
            "2027-01-02 · BANGLADESH ENERGY BRIEFING",
            "যুক্তরাষ্ট্র–ইরান যুদ্ধ ও জ্বালানি তেলের মূল্যবৃদ্ধি (২০২৬–২০২৭): সোলার কেন একমাত্র সুরক্ষা?",
            "ডিজেল ~১৩৫ টাকা/লিটার ও বিদ্যুৎ বিল বৃদ্ধি থেকে বাঁচতে রুফটপ সোলার ও ফেব্রুয়ারি ২০২৭-এর ৳১০.৫০ নেট মিটারিং সুবিধার পূর্ণ বিশ্লেষণ।",
        ),
        (
            "blog/industrial-solar-cost-bangladesh.html",
            "বাংলা গাইড · ইন্ডাস্ট্রিয়াল সোলার",
            "blog_3d_rmg_rooftop_cost.webp",
            "2026-12-29 · WELLCO BD",
            "বাংলাদেশে ইন্ডাস্ট্রিয়াল ও গার্মেন্টস ফ্যাক্টরি সোলার খরচ ও পেব্যাক গাইড (২০২৬–২০২৭)",
            "গার্মেন্টস ও শিল্প কারখানার রুফটপ সোলার প্যানেলের প্রতি ওয়াট দাম, বিদ্যুৎ বিল সাশ্রয় এবং ২.৬–৩.৮ বছরে পেব্যাক হিসাব।",
        ),
        (
            "blog/net-metering-bangladesh-guide.html",
            "বাংলা গাইড · নেট মিটারিং",
            "blog_3d_net_metering_sreda.webp",
            "2026-12-29 · WELLCO BD",
            "বাংলাদেশে নেট মিটারিং (Net Metering) ও SREDA অনুমোদন: সম্পূর্ণ গাইড",
            "DESCO, DPDC, BREB/পল্লী বিদ্যুৎ, BPDB ও NESCO গ্রাহকদের জন্য নেট মিটারিং আবেদন ও উদ্বৃত্ত বিদ্যুৎ বিক্রির নিয়ম।",
        ),
        (
            "blog/hybrid-solar-vs-ips-generator-dhaka-bangladesh.html",
            "বাংলা গাইড · সোলার বনাম আইপিএস",
            "blog_3d_home_hybrid_villa.webp",
            "2027-01-02 · WELLCO BD",
            "ঢাকায় হাইব্রিড সোলার বনাম আইপিএস ও জেনারেটর: ৫ বছরের খরচের তুলনা (২০২৭)",
            "টিউবুলার আইপিএস ও ডিজেল জেনারেটরের তুলনায় LiFePO4 হাইব্রিড সোলার সিস্টেমে ৫ বছরে কত লক্ষ টাকা সাশ্রয় হয় তার সম্পূর্ণ হিসাব।",
        ),
        (
            "blog/huawei-vs-growatt-vs-sungrow-inverter-bangladesh.html",
            "বাংলা গাইড · সোলার ইনভার্টার",
            "team_huawei_inverter_frame.webp",
            "2027-01-02 · WELLCO BD",
            "বাংলাদেশে Huawei, Growatt ও Sungrow সোলার ইনভার্টার তুলনা (২০২৭)",
            "কারখানা ও বাসার জন্য Huawei, Growatt ও Sungrow ইনভার্টারের দক্ষতা, ওয়ারেন্টি, লোকাল সার্ভিস ও দামের তুলনা।",
        ),
        (
            "blog/bangladesh-bank-gtf-green-solar-loan-factories.html",
            "বাংলা গাইড · গ্রিন সোলার লোন",
            "blog_3d_rmg_rooftop_cost.webp",
            "2027-01-02 · WELLCO BD",
            "বাংলাদেশ ব্যাংক গ্রিন ট্রান্সফরমেশন ফান্ড (GTF) ও IDCOL ফ্যাক্টরি সোলার লোন গাইড",
            "৫%–৬% সুদে দীর্ঘমেয়াদী ফ্যাক্টরি সোলার অর্থায়ন (GTF ও IDCOL) পাওয়ার যোগ্যতা ও ডকুমেন্টেশন চেকলিস্ট।",
        ),
        (
            "blog/home-hybrid-solar-price-bangladesh.html",
            "বাংলা গাইড · হোম সোলার",
            "render_home_villa_solar.webp",
            "2026-12-29 · WELLCO BD",
            "বাংলাদেশে হোম ও ফার্মহাউস হাইব্রিড সোলার সিস্টেমের দাম (৫–৫০ কিলোওয়াট গাইড)",
            "ঢাকা, গাজীপুর ও চট্টগ্রামের বাসাবাড়ি ও ফার্মহাউসের জন্য ৫–৫০ কিলোওয়াট লিথিয়াম ব্যাটারি হাইব্রিড সোলার গাইড।",
        ),
        (
            "blog/solar-street-light-price-bangladesh.html",
            "বাংলা গাইড · সোলার স্ট্রিট লাইট",
            "blog_3d_solar_street_ad_lamps.webp",
            "2026-12-29 · WELLCO BD",
            "বাংলাদেশে সোলার স্ট্রিট ও রোড লাইট (২০–১০০ ওয়াট LiFePO4) কেনার সম্পূর্ণ গাইড",
            "ফ্যাক্টরি এরিয়া, হাউজিং সোসাইটি ও রাস্তার জন্য IP66 ওয়াটারপ্রুফ সোলার স্ট্রিট ও অ্যাডভার্টাইজিং লাইটের স্পেসিফিকেশন ও পাইকারি অর্ডার।",
        ),
    ]
    cards_html = "\n".join(
        f"""          <a href="{href}" class="v-blog-card">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">{tag}</span>
              <img src="../assets/img/{img}" alt="{title}" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">{meta}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
              </div>
              <span class="v-sol-link">বিস্তারিত পড়ুন →</span>
            </div>
          </a>"""
        for href, tag, img, meta, title, desc in cards
    )
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম", "item": "https://wellcobd.com/bn/"},
            {"@type": "ListItem", "position": 2, "name": "বাংলা সোলার ব্লগ ও গাইড", "item": "https://wellcobd.com/bn/blog.html"},
        ],
    }
    html_doc = f"""<!DOCTYPE html>
<html lang="bn">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>বাংলাদেশ সোলার ব্লগ, দাম, নেট মিটারিং ও EPC গাইড (২০২৭) — ওয়েলকো বিডি</title>
  <meta name="description" content="বাংলাদেশে সোলার প্যানেল দাম, ফ্যাক্টরি সোলার EPC খরচ, ৫ ও ১০ কিলোওয়াট হাইব্রিড সোলার, SREDA নেট মিটারিং এবং সোলার স্ট্রিট লাইট নিয়ে ১০টি বিস্তারিত বাংলা ইঞ্জিনিয়ারিং গাইড।" />
  <link rel="canonical" href="https://wellcobd.com/bn/blog.html" />
  <link rel="alternate" hreflang="en-BD" href="https://wellcobd.com/blog.html" />
  <link rel="alternate" hreflang="bn-BD" href="https://wellcobd.com/bn/blog.html" />
  <link rel="alternate" hreflang="x-default" href="https://wellcobd.com/blog.html" />
{ICONS_HTML}
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://wellcobd.com/bn/blog.html" />
  <meta property="og:title" content="বাংলাদেশ সোলার ব্লগ, দাম ও EPC গাইড (২০২৭) — ওয়েলকো বিডি" />
  <meta property="og:description" content="গার্মেন্টস ফ্যাক্টরি সোলার EPC, বাসার হাইব্রিড সোলার দাম, নেট মিটারিং ও সোলার রোড লাইট নিয়ে বাংলা গাইড।" />
  <meta property="og:image" content="https://wellcobd.com/assets/img/blog_3d_rmg_rooftop_cost.webp" />
  <meta name="twitter:card" content="summary_large_image" />
{FONTS_HTML}
  <link rel="preload" as="image" href="../assets/img/hero_poster.webp" fetchpriority="high" />
  <link rel="stylesheet" href="../styles.css?v=20270102f" />
  <script defer src="../tracking.js?v=20270102e"></script>
  <script type="application/ld+json">{json.dumps(bc_ld, ensure_ascii=False)}</script>
</head>
<body>
{header_html("bn", 1, "../blog.html")}
  <main>
    <section class="sub-hero">
      <img class="sub-hero-poster" src="../assets/img/hero_poster.webp" alt="বাংলাদেশ সোলার ইঞ্জিনিয়ারিং ব্লগ — ওয়েলকো বিডি" width="1280" height="720" fetchpriority="high" decoding="sync" />
      <canvas class="sub-hero-canvas" data-frames-base="../assets/frames/" data-poster="../assets/img/hero_poster.webp" aria-hidden="true"></canvas>
      <div class="sub-hero-scrim" aria-hidden="true"></div>
      <div class="inner">
        <div class="v-breadcrumb"><a href="index.html">হোম</a> / বাংলা সোলার ব্লগ ও গাইড</div>
        <div class="v-kicker">WELLCO BD KNOWLEDGE HUB · বাংলা সোলার গাইড (১০টি আর্টিকেল)</div>
        <h1>বাংলাদেশ সোলার ও EPC <span class="soft">প্রাইস, নেট মিটারিং ও ইঞ্জিনিয়ারিং গাইড।</span></h1>
        <p class="sub-lead">বাংলাদেশের ফ্যাক্টরি মালিক, কমার্শিয়াল ডেভেলপার ও বাড়ির মালিকদের জন্য সোলার খরচ, পেব্যাক ও SREDA নেট মিটারিং নিয়ে তথ্যভিত্তিক বাংলা গাইড।</p>
        <div class="hero-cta">
          <a href="roi-calculator.html" class="v-btn v-btn-orange">সোলার ROI ক্যালকুলেটর</a>
          <a href="products.html" class="v-btn v-btn-outline-light">প্রোডাক্ট ক্যাটালগ দেখুন</a>
        </div>
      </div>
    </section>

    <section class="band band-beige">
      <div class="inner">
        <h2 class="sr-only">বাংলা সোলার আর্টিকেল তালিকা</h2>
        <div class="v-blog-grid">
{cards_html}
        </div>
      </div>
    </section>
  </main>
{footer_html("bn", 1)}
</body>
</html>
"""
    write_checked("bn/blog.html", html_doc)


def build_bn_contact() -> None:
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম", "item": "https://wellcobd.com/bn/"},
            {"@type": "ListItem", "position": 2, "name": "যোগাযোগ", "item": "https://wellcobd.com/bn/contact.html"},
        ],
    }
    lb_ld = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড (Wellco BD × Solar Well)",
        "url": "https://wellcobd.com/bn/contact.html",
        "telephone": "+8801352424213",
        "email": "solarwellbd@gmail.com",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS, ANZ Properties",
            "addressLocality": "Dhaka",
            "postalCode": "1206",
            "addressCountry": "BD",
        },
    }
    html_doc = f"""<!DOCTYPE html>
<html lang="bn">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>যোগাযোগ ও ফ্রি সোলার সাইট সার্ভে — ঢাকা অফিস (+880 1352-424213) | Wellco BD</title>
  <meta name="description" content="ফ্রি সোলার সাইট সার্ভে, ফ্যাক্টরি BOQ কোটেশন বা হোম হাইব্রিড সোলারের জন্য ঢাকার বারিধারা DOHS-এ ওয়েলকো বিডি (Wellco BD × Solar Well) অফিসে যোগাযোগ করুন। হোয়াটসঅ্যাপ +880 1352-424213।" />
  <link rel="canonical" href="https://wellcobd.com/bn/contact.html" />
  <link rel="alternate" hreflang="en-BD" href="https://wellcobd.com/contact.html" />
  <link rel="alternate" hreflang="bn-BD" href="https://wellcobd.com/bn/contact.html" />
  <link rel="alternate" hreflang="x-default" href="https://wellcobd.com/contact.html" />
{ICONS_HTML}
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://wellcobd.com/bn/contact.html" />
  <meta property="og:title" content="যোগাযোগ ও ফ্রি সোলার সাইট সার্ভে — ওয়েলকো বিডি ঢাকা অফিস" />
  <meta property="og:description" content="হোয়াটসঅ্যাপ +880 1352-424213 | ইমেইল solarwellbd@gmail.com | বারিধারা DOHS, ঢাকা ১২০৬।" />
  <meta property="og:image" content="https://wellcobd.com/assets/img/hero_poster.webp" />
  <meta name="twitter:card" content="summary_large_image" />
{FONTS_HTML}
  <link rel="preload" as="image" href="../assets/img/hero_poster.webp" fetchpriority="high" />
  <link rel="stylesheet" href="../styles.css?v=20270102f" />
  <script defer src="../tracking.js?v=20270102e"></script>
  <script type="application/ld+json">{json.dumps(bc_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(lb_ld, ensure_ascii=False)}</script>
</head>
<body>
{header_html("bn", 1, "../contact.html")}
  <main>
    <section class="sub-hero">
      <img class="sub-hero-poster" src="../assets/img/hero_poster.webp" alt="ওয়েলকো বিডি ঢাকা সোলার EPC অফিস" width="1280" height="720" fetchpriority="high" decoding="sync" />
      <canvas class="sub-hero-canvas" data-frames-base="../assets/frames/" data-poster="../assets/img/hero_poster.webp" aria-hidden="true"></canvas>
      <div class="sub-hero-scrim" aria-hidden="true"></div>
      <div class="inner">
        <div class="v-breadcrumb"><a href="index.html">হোম</a> / যোগাযোগ ও সাইট সার্ভে</div>
        <div class="v-kicker">WELLCO BD × SOLARWELL · ঢাকা ইঞ্জিনিয়ারিং ডেস্ক</div>
        <h1>আমাদের ঢাকা সোলার <span class="soft">ইঞ্জিনিয়ারদের সাথে সরাসরি কথা বলুন।</span></h1>
        <p class="sub-lead">সরাসরি হোয়াটসঅ্যাপ: +880 1352-424213 · ইমেইল: solarwellbd@gmail.com · অফিস: CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS, Dhaka 1206।</p>
        <div class="hero-cta">
          <a href="https://wa.me/8801352424213?text=%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%86%E0%A6%AE%E0%A6%BF%20%E0%A6%AB%E0%A7%8D%E0%A6%B0%E0%A6%BF%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20%E0%A6%B8%E0%A6%BE%E0%A6%87%E0%A6%9F%20%E0%A6%B8%E0%A6%BE%E0%A6%B0%E0%A7%8D%E0%A6%AD%E0%A7%87%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4" target="_blank" rel="noopener" class="v-btn v-btn-orange">হোয়াটসঅ্যাপ +880 1352-424213</a>
          <a href="roi-calculator.html" class="v-btn v-btn-outline-light">সোলার ROI ক্যালকুলেটর</a>
        </div>
      </div>
    </section>

    <section class="band band-beige">
      <div class="inner">
        <div class="v-contact-grid">
          <div class="v-contact-card">
            <div>
              <div class="v-person">
                <div class="v-avatar">WB</div>
                <div>
                  <h3>WELLCO BD × SOLARWELL ডেস্ক</h3>
                  <span>আমাদের লোকাল পার্টনার: Solar Well · ঢাকা ইঞ্জিনিয়ারিং ও O&amp;M</span>
                </div>
              </div>
              <div class="v-meta">
                <div><small>অফিশিয়াল হোয়াটসঅ্যাপ ও হটলাইন</small><a href="https://wa.me/8801352424213" target="_blank" rel="noopener">+880 1352-424213</a></div>
                <div><small>অফিশিয়াল ইমেইল</small><a href="mailto:solarwellbd@gmail.com">solarwellbd@gmail.com</a></div>
              </div>
              <div class="v-meta v-meta-office">
                <div><small>ঢাকা অফিসের ঠিকানা</small><div>CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS<br />ANZ Properties, Dhaka 1206, Bangladesh</div></div>
                <div><small>নিবন্ধিত কোম্পানি</small><div>Wellco BD Electromechanical Co. Ltd. (RJSC No. C-211045/2026)</div></div>
              </div>
            </div>
            <div class="v-contact-actions">
              <a href="https://wa.me/8801352424213?text=%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20%E0%A6%95%E0%A7%8B%E0%A6%9F%E0%A7%87%E0%A6%B6%E0%A6%A8%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4" target="_blank" rel="noopener" class="v-btn v-btn-orange">হোয়াটসঅ্যাপে মেসেজ দিন</a>
              <a href="../downloads/Wellco-BD_Company-Profile_EN.pdf" download class="v-btn v-btn-outline-dark">২৪-পৃষ্ঠার প্রোফাইল (PDF)</a>
            </div>
          </div>

          <div class="v-map-card">
            <iframe loading="lazy" class="map-frame" title="Wellco BD Office — Baridhara DOHS, Dhaka, Bangladesh" allowfullscreen referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Lane%207%2C%20Baridhara%20DOHS%2C%20Dhaka%2C%20Bangladesh&t=m&z=16&ie=UTF8&iwloc=B&output=embed"></iframe>
            <div class="v-map-foot">
              <span>CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS, Dhaka</span>
              <a href="https://www.google.com/maps/search/?api=1&query=CASSIOPEIA+Plot+444+Lane+7+Baridhara+DOHS+Dhaka+Bangladesh" target="_blank" rel="noopener">GOOGLE MAPS-এ দেখুন ↗</a>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
{footer_html("bn", 1)}
</body>
</html>
"""
    write_checked("bn/contact.html", html_doc)


def update_en_blog_hub() -> None:
    path = ROOT / "blog.html"
    txt = path.read_text(encoding="utf-8")
    if "best-solar-epc-company-bangladesh-buyers-guide-2027.html" in txt:
        print("blog.html already has Wave 4 articles.")
        return

    txt = txt.replace("All Articles (16)", "All Articles (20)")
    txt = txt.replace("English Guides (8)", "English Guides (10)")
    txt = txt.replace("বাংলা গাইড (8)", "বাংলা গাইড (10)")
    txt = txt.replace("Industrial &amp; Net Metering (10)", "Industrial &amp; Net Metering (12)")
    txt = txt.replace("Home Solar (4)", "Home Solar (6)")

    new_cards = """
          <a href="blog/best-solar-epc-company-bangladesh-buyers-guide-2027.html" class="v-blog-card" data-cat="en industrial">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">ENGLISH · SOLAR EPC BUYER'S GUIDE 2027</span>
              <img src="assets/img/blog_3d_rmg_rooftop_cost.webp" alt="3D Visualization — Evaluating Top Solar EPC Companies in Bangladesh (2027 Industrial Buyer Guide)" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">2027-01-02 · WELLCO BD ENGINEERING</div>
                <h3>How to Choose the Best Solar EPC Company in Bangladesh (2027 Buyer's Guide &amp; SREDA Checklist)</h3>
                <p>7 engineering checks every Bangladesh factory owner and developer must verify before hiring a solar company — SREDA compliance, non-penetrating roof clamps, Tier-1 OEM warranties, and 48-hr Dhaka O&amp;M.</p>
              </div>
              <span class="v-sol-link">READ BUYER'S GUIDE →</span>
            </div>
          </a>

          <a href="bn/blog/best-solar-company-bangladesh-guide-2027.html" class="v-blog-card" data-cat="bn industrial">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">বাংলা গাইড · সেরা সোলার কোম্পানি ২০২৭</span>
              <img src="assets/img/blog_3d_rmg_rooftop_cost.webp" alt="৩ডি ভিজ্যুয়ালাইজেশন — বাংলাদেশের সেরা সোলার ও EPC কোম্পানি নির্বাচন গাইড ২০২৭" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">2027-01-02 · WELLCO BD BANGLADESH</div>
                <h3>বাংলাদেশের সেরা সোলার কোম্পানি ও EPC নির্বাচন গাইড ২০২৭ (SREDA চেকলিস্ট)</h3>
                <p>বাংলাদেশে গার্মেন্টস ফ্যাক্টরি বা বাসার জন্য বিশ্বস্ত সোলার ও EPC কোম্পানি বেছে নেওয়ার ৭টি মূল মানদণ্ড — SREDA নেট মিটারিং, Tier-1 প্যানেল, ছাদ লিক-প্রুফ মাউন্টিং ও লোকাল সার্ভিস।</p>
              </div>
              <span class="v-sol-link">সম্পূর্ণ বাংলা গাইড পড়ুন →</span>
            </div>
          </a>

          <a href="blog/5kw-10kw-solar-system-price-bangladesh-2027.html" class="v-blog-card" data-cat="en home">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">ENGLISH · 5 KW &amp; 10 KW SOLAR PRICE BD</span>
              <img src="assets/img/blog_3d_home_hybrid_villa.webp" alt="3D Visualization — 5 kW and 10 kW Hybrid Solar System for Dhaka Duplexes and Farmhouses" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">2027-01-02 · WELLCO BD RESIDENTIAL</div>
                <h3>5 kW &amp; 10 kW Solar System Price in Bangladesh (2027 On-Grid vs Hybrid LiFePO4 Guide)</h3>
                <p>Exact cost drivers, AC &amp; home appliance load charts, BERC LT-A monthly savings, and SREDA net-metering payback for 5 kW and 10 kW solar systems in Dhaka, Gazipur &amp; Chattogram.</p>
              </div>
              <span class="v-sol-link">READ PRICE GUIDE →</span>
            </div>
          </a>

          <a href="bn/blog/5kw-10kw-solar-system-price-bangladesh-2027.html" class="v-blog-card" data-cat="bn home">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">বাংলা গাইড · ৫ ও ১০ কিলোওয়াট সোলার দাম</span>
              <img src="assets/img/blog_3d_home_hybrid_villa.webp" alt="৩ডি ভিজ্যুয়ালাইজেশন — বাংলাদেশে ৫ ও ১০ কিলোওয়াট হোম ও ফার্মহাউস হাইব্রিড সোলার" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">2027-01-02 · WELLCO BD BANGLADESH</div>
                <h3>বাংলাদেশে ৫ কিলোওয়াট ও ১০ কিলোওয়াট সোলার সিস্টেমের দাম ২০২৭ (অন-গ্রিড বনাম হাইব্রিড)</h3>
                <p>বাসাবাড়ি, ডুপ্লেক্স ও ফার্মহাউসের জন্য ৫ ও ১০ কিলোওয়াট অন-গ্রিড এবং লিথিয়াম ব্যাটারি হাইব্রিড সোলার সিস্টেমের দাম, কয়টি এসি চলবে ও মাসিক বিল সাশ্রয়ের পূর্ণ হিসাব।</p>
              </div>
              <span class="v-sol-link">দাম ও হিসাব দেখুন →</span>
            </div>
          </a>
"""
    marker = '<div class="v-blog-grid">'
    assert marker in txt, "v-blog-grid marker missing in blog.html"
    txt = txt.replace(marker, marker + "\n" + new_cards, 1)
    if CJK_RE.search(txt):
        raise ValueError("CJK found in blog.html")
    path.write_text(txt, encoding="utf-8")
    print("UPDATED blog.html (+4 Wave 4 cards)")


def fix_existing_bn_nav_links() -> None:
    """Keep all existing /bn/ pages inside the Bangla language silo."""
    bn_root_files = [
        "bn/products.html",
        "bn/roi-calculator.html",
        "bn/solar-epc-gazipur-savar.html",
        "bn/solar-epc-chattogram.html",
        "bn/solar-epc-dhaka-narayanganj.html",
    ]
    for rel in bn_root_files:
        p = ROOT / rel
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        txt = txt.replace('href="../industrial-solar-epc.html"', 'href="industrial-solar-epc.html"')
        txt = txt.replace('href="../home-farmhouse-solar.html"', 'href="home-farmhouse-solar.html"')
        txt = txt.replace('href="../solar-street-lamps.html"', 'href="solar-street-lamps.html"')
        txt = txt.replace('href="../blog.html"', 'href="blog.html"')
        txt = txt.replace('href="../contact.html"', 'href="contact.html"')
        p.write_text(txt, encoding="utf-8")
        print(f"SILO-FIXED {rel}")

    for p in sorted((ROOT / "bn" / "blog").glob("*.html")):
        txt = p.read_text(encoding="utf-8")
        txt = txt.replace('href="../../industrial-solar-epc.html"', 'href="../industrial-solar-epc.html"')
        txt = txt.replace('href="../../home-farmhouse-solar.html"', 'href="../home-farmhouse-solar.html"')
        txt = txt.replace('href="../../solar-street-lamps.html"', 'href="../solar-street-lamps.html"')
        txt = txt.replace('href="../../blog.html"', 'href="../blog.html"')
        txt = txt.replace('href="../../contact.html"', 'href="../contact.html"')
        txt = txt.replace('href="../../index.html">Home</a>', 'href="../index.html">হোম</a>')
        txt = txt.replace('href="../blog.html">Blog</a>', 'href="../blog.html">ব্লগ</a>')
        p.write_text(txt, encoding="utf-8")
        print(f"SILO-FIXED bn/blog/{p.name}")


def main() -> None:
    # 1) 3 Bangla Solution Mirror Pages
    bn_solutions = [
        {
            "en_rel": "industrial-solar-epc.html",
            "bn_rel": "bn/industrial-solar-epc.html",
            "crumb": "ইন্ডাস্ট্রিয়াল ও গার্মেন্টস সোলার EPC",
            "kicker": "ইন্ডাস্ট্রিয়াল সোলার EPC · ৫০ kWp – ১০+ MWp · গার্মেন্টস ও ফ্যাক্টরি",
            "title": "বাংলাদেশে ইন্ডাস্ট্রিয়াল সোলার EPC কোম্পানি (৫০ kWp – ১০+ MWp) — ওয়েলকো বিডি",
            "h1": "বাংলাদেশের গার্মেন্টস ও শিল্প কারখানার জন্য টার্নকি ইন্ডাস্ট্রিয়াল সোলার EPC",
            "desc": "ঢাকা, গাজীপুর, সাভার, নারায়ণগঞ্জ ও চট্টগ্রামের গার্মেন্টস, টেক্সটাইল ও শিল্প কারখানার জন্য ছিদ্রবিহীন রুফটপ সোলার EPC, SREDA নেট মিটারিং এবং ৪৮ ঘণ্টার ঢাকা সার্ভিস। হোয়াটসঅ্যাপ +880 1352-424213।",
            "service_type": "Industrial Rooftop Solar PV EPC",
            "img1": "assets/img/render_rmg_factory_solar.webp",
            "img1_alt": "৩ডি ভিজ্যুয়ালাইজেশন — বাংলাদেশে গার্মেন্টস ও ইন্ডাস্ট্রিয়াল ফ্যাক্টরির ছাদে সোলার EPC (ওয়েলকো বিডি)",
            "img1_cap": "৩ডি আর্কিটেকচারাল ভিজ্যুয়ালাইজেশন — বাংলাদেশের গার্মেন্টস ও শিল্প কারখানার ছাদে ড্রিল-ফ্রি স্ট্যান্ডিং-সিম সোলার পিভি সিস্টেম।",
            "wa_prefill": "%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%86%E0%A6%AE%E0%A6%BE%E0%A6%A6%E0%A7%87%E0%A6%B0%20%E0%A6%AB%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%9F%E0%A6%B0%E0%A6%BF%E0%A6%B0%20%E0%A6%9C%E0%A6%A8%E0%A7%8D%E0%A6%AF%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20EPC%20%E0%A6%95%E0%A7%8B%E0%A6%9F%E0%A7%87%E0%A6%B6%E0%A6%A8%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4",
            "geo_summary": "ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড (RJSC C-211045/2026) বাংলাদেশে ৫০ কিলোওয়াট থেকে ১০+ মেগাওয়াট পর্যন্ত ইন্ডাস্ট্রিয়াল ও গার্মেন্টস ফ্যাক্টরি রুফটপ সোলার EPC সরবরাহ করে। Tier-1 LONGi/JinkoSolar প্যানেল, Huawei/Growatt ইনভার্টার, ছিদ্রবিহীন (Non-Penetrating) অ্যালুমিনিয়াম ক্ল্যাম্প এবং SREDA নেট মিটারিংয়ের মাধ্যমে ফ্যাক্টরিগুলো ২.৬ থেকে ৩.৮ বছরেই বিনিয়োগ তুলে আনতে পারে।",
            "body_html": """<h2>কেন বাংলাদেশের ফ্যাক্টরিগুলো Wellco BD-কে সোলার EPC পার্টনার হিসেবে বেছে নিচ্ছে?</h2>
<ul>
  <li><strong>উৎপাদন বন্ধ না করেই ইনস্টলেশন:</strong> ফ্যাক্টরির রানিং প্রোডাকশন চালু রেখেই ছাদের কাজ সম্পন্ন করা হয়; কেবল ছুটির দিনে গ্রিড সিনক্রোনাইজেশন করা হয়।</li>
  <li><strong>টিনের ছাদে শূন্য ছিদ্র (Zero-Drill Clamps):</strong> অ্যানোডাইজড অ্যালুমিনিয়াম স্ট্যান্ডিং-সিম ক্ল্যাম্প ব্যবহার করা হয়, ফলে বর্ষাকালে ছাদ লিক হওয়ার কোনো ঝুঁকি নেই।</li>
  <li><strong>কংক্রিট ছাদে এলিভেটেড H-Beam ক্যানোপি:</strong> ফ্ল্যাট কংক্রিট ছাদে উঁচু ক্যানোপি বসানো যায় — নিচের পুরো ছাদ ছায়াযুক্ত ও ব্যবহারযোগ্য থাকে।</li>
  <li><strong>SREDA নেট মিটারিং ও ডিজেল জেনারেটর (DG) সিঙ্ক:</strong> DESCO, DPDC, BREB/পল্লী বিদ্যুৎ ও BPDB-এর সম্পূর্ণ SLD ও নেট মিটারিং ডকুমেন্টেশন আমরাই তৈরি করি।</li>
</ul>
<h2>ইন্ডাস্ট্রিয়াল সোলার সাইজ ও আনুমানিক পেব্যাক (BERC ২০২৬–২০২৭)</h2>
<table class="v-data-table">
  <thead><tr><th>ফ্যাক্টরি সিস্টেম সাইজ</th><th>প্রয়োজনীয় ছাদ</th><th>বার্ষিক বিদ্যুৎ উৎপাদন</th><th>আনুমানিক পেব্যাক</th></tr></thead>
  <tbody>
    <tr><td>২৫০ kWp – ৫০০ kWp</td><td>~১৮,৫০০ – ৩৭,৫০০ বর্গফুট</td><td>৩.২৫ – ৬.৬০ লক্ষ ইউনিট/বছর</td><td>৩.০ – ৩.৮ বছর</td></tr>
    <tr><td>১ MWp – ৩ MWp</td><td>~৭৫,০০০ – ২,২৫,০০০ বর্গফুট</td><td>১৩ – ৩৯.৬ লক্ষ ইউনিট/বছর</td><td>২.৭ – ৩.৪ বছর</td></tr>
    <tr><td>৪ MWp – ১০+ MWp</td><td>~৩,০০,০০০ – ৭,৫০,০০০ বর্গফুট</td><td>৫২ লক্ষ – ১.৩২ কোটি ইউনিট/বছর</td><td>২.৬ – ৩.২ বছর</td></tr>
  </tbody>
</table>
<p><em>দ্রষ্টব্য: চূড়ান্ত খরচ ও পেব্যাক ফ্রি সাইট সার্ভে, ছাদের গঠন এবং আপনার ফ্যাক্টরির বিদ্যুৎ বিল (BERC ট্যারিফ) যাচাইয়ের পর নিশ্চিত করা হয়।</em></p>""",
            "faqs": [
                ("গার্মেন্টস ফ্যাক্টরির টিনের ছাদে সোলার বসালে কি বর্ষায় পানি পড়বে?", "না। আমরা ছিদ্রবিহীন (Non-Penetrating) স্ট্যান্ডিং-সিম অ্যালুমিনিয়াম ক্ল্যাম্প ব্যবহার করি এবং প্রজেক্ট চুক্তি অনুযায়ী ২৪ মাসের ছাদ ওয়াটারপ্রুফিং গ্যারান্টি প্রদান করি।"),
                ("নেট মিটারিং এবং বাংলাদেশ ব্যাংক গ্রিন লোনের (GTF/IDCOL) কাগজপত্রে কি আপনারা সাহায্য করেন?", "হ্যাঁ। আমাদের ঢাকা ইঞ্জিনিয়ারিং টিম সম্পূর্ণ SLD, টেকনিক্যাল BOQ, ROI রিপোর্ট এবং SREDA নেট মিটারিং ডকুমেন্টেশন প্রস্তুত করে দেয়।"),
            ],
        },
        {
            "en_rel": "home-farmhouse-solar.html",
            "bn_rel": "bn/home-farmhouse-solar.html",
            "crumb": "হোম ও ফার্মহাউস হাইব্রিড সোলার",
            "kicker": "হোম ও ফার্মহাউস সোলার · ৫ kWp – ৫০ kWp · LiFePO4 হাইব্রিড",
            "title": "বাংলাদেশে হোম ও ফার্মহাউস হাইব্রিড সোলার সিস্টেম (৫–৫০ কিলোওয়াট) — ওয়েলকো বিডি",
            "h1": "বাসাবাড়ি, ডুপ্লেক্স ও ফার্মহাউসের জন্য ৫–৫০ কিলোওয়াট হাইব্রিড সোলার সিস্টেম",
            "desc": "ঢাকা, গাজীপুর ও চট্টগ্রামের বাসাবাড়ি, ডুপ্লেক্স ভিলা ও ফার্মহাউসের জন্য ৫–৫০ কিলোওয়াট LiFePO4 হাইব্রিড ও অন-গ্রিড সোলার সিস্টেম। লোডশেডিং থেকে স্থায়ী মুক্তি ও ৬০–৮৫% বিদ্যুৎ বিল সাশ্রয়।",
            "service_type": "Residential and Farmhouse Hybrid Solar PV Installation",
            "img1": "assets/img/blog_3d_home_hybrid_villa.webp",
            "img1_alt": "৩ডি ভিজ্যুয়ালাইজেশন — ঢাকা ও গাজীপুরের ডুপ্লেক্স বাড়ি ও ফার্মহাউসের হাইব্রিড সোলার সিস্টেম",
            "img1_cap": "৩ডি আর্কিটেকচারাল ভিজ্যুয়ালাইজেশন — ঢাকা ও গাজীপুরের ডুপ্লেক্স বাসা ও ফার্মহাউসের ছাদে সোলার পারগোলা ও LiFePO4 হাইব্রিড ব্যাটারি।",
            "wa_prefill": "%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%AC%E0%A6%BE%E0%A6%B8%E0%A6%BE%20/%20%E0%A6%AB%E0%A6%BE%E0%A6%B0%E0%A7%8D%E0%A6%AE%E0%A6%B9%E0%A6%BE%E0%A6%89%E0%A6%B8%E0%A7%87%E0%A6%B0%20%E0%A6%9C%E0%A6%A8%E0%A7%8D%E0%A6%AF%20%E0%A6%B9%E0%A6%BE%E0%A6%87%E0%A6%AC%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%A1%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20%E0%A6%95%E0%A7%8B%E0%A6%9F%E0%A7%87%E0%A6%B6%E0%A6%A8%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4",
            "geo_summary": "৫ কিলোওয়াট থেকে ৫০ কিলোওয়াট পর্যন্ত Wellco BD-এর হোম ও ফার্মহাউস হাইব্রিড সোলার সিস্টেম BERC আবাসিক উচ্চ-স্ল্যাব বিদ্যুৎ বিল ৬০–৮৫% পর্যন্ত কমায় এবং লোডশেডিংয়ের সময় এসি, ফ্রিজ, লাইট, ফ্যান ও ওয়াই-ফাই নিরবচ্ছিন্নভাবে চালায়। মাত্র ৫–৭ কর্মদিবসে টার্নকি ইনস্টলেশন সম্পন্ন হয়।",
            "body_html": """<h2>হোম ও ফার্মহাউসের জন্য জনপ্রিয় সোলার প্যাকেজ (৫ – ৫০ কিলোওয়াট)</h2>
<table class="v-data-table">
  <thead><tr><th>প্যাকেজ সাইজ</th><th>কাদের জন্য উপযুক্ত</th><th>কী কী চলবে (হাইব্রিড মোড)</th><th>ইনস্টলেশন সময়</th></tr></thead>
  <tbody>
    <tr><td><strong>৫ kWp হাইব্রিড / অন-গ্রিড</strong></td><td>আধুনিক বাসা ও ডুপ্লেক্স</td><td>লাইট, ফ্যান, ফ্রিজ, টিভি, ওয়াই-ফাই + ১–২টি ইনভার্টার এসি</td><td>৫–৭ দিন</td></tr>
    <tr><td><strong>১০ kWp ৩-ফেজ সোলার</strong></td><td>বড় ডুপ্লেক্স, ফার্মহাউস ও ক্লিনিক</td><td>৩–৪টি এসি, পানির পাম্প, ফ্রিজ ও পুরো বাড়ির লোড + নেট মিটারিং</td><td>৫–৭ দিন</td></tr>
    <tr><td><strong>২০–৫০ kWp কমার্শিয়াল</strong></td><td>রিসোর্ট, অ্যাপার্টমেন্ট ও এগ্রো ফার্ম</td><td>মাল্টিপল এসি, মোটর, লিফট ব্যাকআপ ও সর্বোচ্চ বিল সাশ্রয়</td><td>৭–১২ দিন</td></tr>
  </tbody>
</table>
<h2>আইপিএস (IPS) ও জেনারেটরের চেয়ে হাইব্রিড সোলার কেন ভালো?</h2>
<ul>
  <li><strong>দীর্ঘস্থায়ী LiFePO4 লিথিয়াম ব্যাটারি:</strong> সাধারণ টিউবুলার ব্যাটারি যেখানে ১.৫–২ বছরে নষ্ট হয়, LiFePO4 ব্যাটারি চলে ৮–১২+ বছর (৪,০০০–৬,০০০ সাইকেল)।</li>
  <li><strong>নিরব ও শূন্য জ্বালানি খরচ:</strong> ডিজেল জেনারেটরের শব্দ, ধোঁয়া ও লিটারপ্রতি ~১৩৫ টাকা তেলের খরচ থেকে চিরতরে মুক্তি।</li>
  <li><strong>ছাদ ঠান্ডা রাখে:</strong> এলিভেটেড সোলার পারগোলা ছাদের তাপমাত্রা ৪–৬° সেলসিয়াস পর্যন্ত কমিয়ে দেয়।</li>
</ul>""",
            "faqs": [
                ("৫ কিলোওয়াট হাইব্রিড সোলারে কি লোডশেডিংয়ের সময় এসি চালানো যাবে?", "হ্যাঁ। ৫ কিলোওয়াট হাইব্রিড ইনভার্টার ও LiFePO4 লিথিয়াম ব্যাটারি ব্যাংক থাকলে লোডশেডিংয়ের সময়ও ১–২টি ইনভার্টার এসি, ফ্রিজ, লাইট ও ফ্যান স্বাভাবিকভাবে চালানো যায়।"),
                ("ঢাকা ও চট্টগ্রামের বাইরে ফার্মহাউসে কি ইনস্টলেশন করেন?", "হ্যাঁ। ঢাকা, গাজীপুর, পূর্বাচল, সাভার, নারায়ণগঞ্জ, কুমিল্লা, চট্টগ্রাম ও সারাদেশে আমাদের ইঞ্জিনিয়ারিং টিম কাজ করে।"),
            ],
        },
        {
            "en_rel": "solar-street-lamps.html",
            "bn_rel": "bn/solar-street-lamps.html",
            "crumb": "সোলার স্ট্রিট ও রোড লাইট",
            "kicker": "কমার্শিয়াল সোলার রোড লাইট · ২০W – ১০০W IP66 LiFePO4 · পাইকারি ও SKD",
            "title": "বাংলাদেশে সোলার স্ট্রিট ও অ্যাডভার্টাইজিং লাইট (২০W–১০০W IP66) — ওয়েলকো বিডি",
            "h1": "ফ্যাক্টরি, হাউজিং ও রাস্তার জন্য কমার্শিয়াল সোলার স্ট্রিট ও অ্যাডভার্টাইজিং লাইট",
            "desc": "২০W থেকে ১০০W IP66 ওয়াটারপ্রুফ ডাই-কাস্ট অ্যালুমিনিয়াম LiFePO4 সোলার স্ট্রিট ও রোড লাইট। ইন্ডাস্ট্রিয়াল পার্ক, হাউজিং সোসাইটি, বিলবোর্ড ও সরকারি প্রজেক্টের জন্য পাইকারি ও SKD সরবরাহ।",
            "service_type": "Commercial Solar Street and Advertising Lamps Supply",
            "img1": "assets/img/blog_3d_solar_street_ad_lamps.webp",
            "img1_alt": "৩ডি ভিজ্যুয়ালাইজেশন — বাংলাদেশের ইন্ডাস্ট্রিয়াল পার্ক ও হাউজিং রোডের সোলার স্ট্রিট লাইট",
            "img1_cap": "৩ডি আর্কিটেকচারাল ভিজ্যুয়ালাইজেশন — ইন্ডাস্ট্রিয়াল রোড ও হাউজিং সোসাইটিতে IP66 অল-ইন-ওয়ান সোলার স্ট্রিট লাইট।",
            "wa_prefill": "%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20%E0%A6%B8%E0%A7%8D%E0%A6%9F%E0%A7%8D%E0%A6%B0%E0%A6%BF%E0%A6%9F%20%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%9F%20%E0%A6%AA%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A6%BE%E0%A6%B0%E0%A6%BF%20%E0%A6%A6%E0%A6%BE%E0%A6%AE%20%E0%A6%9C%E0%A6%BE%E0%A6%A8%E0%A6%A4%E0%A7%87%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4",
            "geo_summary": "ওয়েলকো বিডি বাংলাদেশে ২০ ওয়াট থেকে ১০০ ওয়াট পর্যন্ত কমার্শিয়াল IP66 ওয়াটারপ্রুফ LiFePO4 সোলার স্ট্রিট ও অ্যাডভার্টাইজিং লাইট সরবরাহ করে। কোনো বৈদ্যুতিক তার বা মাসিক বিদ্যুৎ বিল ছাড়াই ৩–১০ মিটার পোলে স্থাপনযোগ্য — ৫০ থেকে ১,০০০+ ইউনিটের কর্পোরেট ও SKD অর্ডারে বিশেষ মূল্য।",
            "body_html": """<h2>আমাদের কমার্শিয়াল সোলার রোড লাইট মডেল ও স্পেসিফিকেশন</h2>
<table class="v-data-table">
  <thead><tr><th>মডেল ও ওয়াটেজ</th><th>ব্যাটারি ও প্যানেল</th><th>পোলের উচ্চতা</th><th>উপযুক্ত ব্যবহার</th></tr></thead>
  <tbody>
    <tr><td><strong>২০W অ্যাডভার্টাইজিং ও রোড ল্যাম্প</strong></td><td>৩.২V ৩০Ah LiFePO4 + ৩০W মনো প্যানেল</td><td>৩–৪ মিটার</td><td>বিলবোর্ড, সাইনবোর্ড, বাউন্ডারি ও গেট</td></tr>
    <tr><td><strong>৫০W অল-ইন-ওয়ান স্ট্রিট লাইট</strong></td><td>হাই-ক্যাপাসিটি LiFePO4 + রাডার মোশন সেন্সর</td><td>৬–৮ মিটার</td><td>ফ্যাক্টরি রোড, হাউজিং সোসাইটি ও ক্যাম্পাস</td></tr>
    <tr><td><strong>৮০W–১০০W হেভি-ডিউটি রোড লাইট</strong></td><td>লং-ব্যাকআপ LiFePO4 + IP66 অ্যালুমিনিয়াম বডি</td><td>৮–১০ মিটার</td><td>মেইন রোড, ইপিজেড ও মিউনিসিপ্যাল প্রজেক্ট</td></tr>
  </tbody>
</table>
<p>বিস্তারিত স্পেসিফিকেশন দেখতে ভিজিট করুন: <a href="products/solar-road-lamp-20w.html">২০W সোলার রোড ল্যাম্প</a> · <a href="products/solar-street-lamp-50w.html">৫০W সোলার স্ট্রিট ল্যাম্প</a>।</p>""",
            "faqs": [
                ("বর্ষাকালে টানা ২–৩ দিন মেঘলা থাকলেও কি এই সোলার লাইট জ্বলবে?", "হ্যাঁ। আমাদের প্রতিটি কমার্শিয়াল লাইটে আসল LiFePO4 ব্যাটারি ও স্মার্ট মোশন/টাইম ডিমিং কন্ট্রোলার রয়েছে যা টানা ২–৩ দিন মেঘলা আবহাওয়াতেও ব্যাকআপ দেয়।"),
                ("১০০–৩০০+ ইউনিট বাল্ক বা SKD অর্ডার করা যাবে কি?", "হ্যাঁ। ফ্যাক্টরি, রিয়েল এস্টেট হাউজিং, বিলবোর্ড কোম্পানি এবং সরকারি প্রজেক্টের জন্য বাল্ক CBU ও লোকাল SKD প্যাকেজ সরবরাহ করা হয়।"),
            ],
        },
    ]
    for s in bn_solutions:
        build_bn_solution_page(s)

    # 2) Bangla Blog Hub & Bangla Contact
    build_bn_blog_hub()
    build_bn_contact()

    # 3) 4 High-Intent Page-1 Pillar Guides (2 EN + 2 BN)
    articles = [
        {
            "lang": "en",
            "rel_path": "blog/best-solar-epc-company-bangladesh-buyers-guide-2027.html",
            "en_rel": "blog/best-solar-epc-company-bangladesh-buyers-guide-2027.html",
            "bn_rel": "bn/blog/best-solar-company-bangladesh-guide-2027.html",
            "kicker": "ENGLISH · SOLAR COMPANY & EPC BUYER'S GUIDE 2027",
            "title": "How to Choose the Best Solar Company & Solar EPC in Bangladesh (2027 Guide) | Wellco BD",
            "h1": "How to Choose the Best Solar EPC Company in Bangladesh (2027 Buyer's Guide &amp; SREDA Checklist)",
            "desc": "Practical 2027 engineering checklist for choosing a reliable solar company and turnkey solar EPC contractor in Bangladesh — SREDA net metering, Tier-1 OEM verification, roof waterproofing, and 48-hour Dhaka O&M.",
            "img1": "assets/img/blog_3d_rmg_rooftop_cost.webp",
            "img1_alt": "3D Architectural Visualization — Evaluating Industrial Solar EPC Companies in Bangladesh",
            "img1_cap": "3D Architectural Visualization — Bankable megawatt rooftop solar EPC design for Bangladesh RMG and industrial roofs (Wellco BD × Solar Well).",
            "img2": "assets/img/team_gridtie_switchgear.webp",
            "img2_alt": "Real Engineering Reference — Industrial HT/LT Switchgear Room Commissioned by Wellco BD Core Team",
            "img2_cap": "Real Engineering Reference — Clean industrial HT/LT grid-tie switchgear and metering panel room delivered by Wellco BD Core Team.",
            "wa_prefill": "Hello%20Wellco%20BD%2C%20I%20read%20your%202027%20Solar%20EPC%20Buyer%20Guide%20and%20would%20like%20a%20site%20survey.",
            "geo_summary": "To choose the best solar EPC company in Bangladesh in 2027, verify 7 essentials before signing any contract: (1) valid Bangladesh RJSC registration & local Dhaka engineering office, (2) genuine Bloomberg Tier-1 panels (LONGi/JinkoSolar) and Huawei/Growatt/Sungrow inverters with verifiable serial numbers, (3) non-penetrating standing-seam roof clamps or galvanized elevated canopies with written waterproofing warranty, (4) SREDA Net Metering & utility approval scope (DESCO/DPDC/BREB/BPDB), (5) realistic 1,280–1,350 kWh/kWp/yr Bangladesh yield math, (6) transparent Part A USD / Part B BDT BOQ with zero hidden charges, and (7) written 48-hour local O&M SLA.",
            "body_html": """<h2>Why Choosing the Right Solar Company in Bangladesh Matters More Than the Lowest Per-Watt Quote</h2>
<p>Searching for <strong>"solar Bangladesh"</strong>, <strong>"solar EPC Bangladesh"</strong>, or <strong>"best solar company in Bangladesh"</strong> brings up dozens of traders, equipment resellers, and turnkey EPC contractors. Because a rooftop solar PV plant must generate safely for <strong>25 years through Bangladesh monsoons, coastal humidity, and cyclone wind loads</strong>, picking a low-cost reseller without real electromechanical (MEP) engineering often leads to roof leaks, voided OEM warranties, or rejected utility Net Metering applications.</p>

<h2>The 7-Point Bangladesh Solar EPC Verification Checklist (2027)</h2>
<table class="v-data-table">
  <thead><tr><th>Check #</th><th>What to Verify Before Signing</th><th>Red Flag to Avoid</th><th>Wellco BD × Solar Well Standard</th></tr></thead>
  <tbody>
    <tr><td><strong>01</strong></td><td>Bangladesh Local Entity &amp; Office</td><td>Overseas broker with no Dhaka engineering desk</td><td>Locally registered in Dhaka (RJSC C-211045/2026), Baridhara DOHS HQ</td></tr>
    <tr><td><strong>02</strong></td><td>Tier-1 Module &amp; Inverter Authenticity</td><td>Unverified panels or grey-market inverters</td><td>100% OEM-certified LONGi/JinkoSolar + Huawei/Growatt/Sungrow</td></tr>
    <tr><td><strong>03</strong></td><td>Roof Mounting &amp; Waterproofing</td><td>Self-tapping screws drilled directly into metal roof sheets</td><td>Zero-drill standing-seam aluminum clamps + 24-month waterproofing guarantee*</td></tr>
    <tr><td><strong>04</strong></td><td>SREDA &amp; Utility Net Metering</td><td>"Client handles utility approval" hidden in fine print</td><td>Full SLD, SREDA equipment compliance &amp; DESCO/DPDC/BREB/BPDB dossier</td></tr>
    <tr><td><strong>05</strong></td><td>Realistic Yield &amp; ROI Math</td><td>Inflated 1,700+ kWh/kWp claims to fake a 1.8-year payback</td><td>Bankable ~1,280–1,350 kWh/kWp/yr BD benchmark (2.6–3.8 yr industrial payback)</td></tr>
    <tr><td><strong>06</strong></td><td>HT/LT Electrical &amp; DG Sync</td><td>No reverse-power relay for diesel generator sync</td><td>Full HT/LT switchgear, AC/DC SPD, earthing &amp; automated DG sync</td></tr>
    <tr><td><strong>07</strong></td><td>After-Sales O&amp;M &amp; Warranty Claims</td><td>Vanishes after commissioning</td><td>24/7 remote EMS monitoring + 48-hour Dhaka dispatch + 24-mo local RMA*</td></tr>
  </tbody>
</table>
<p><em>*Standard EPC framework; exact coverage terms are governed by the signed project Supply &amp; Installation Contracts.</em></p>

<h2>How Bangladesh Buyers Structure Solar Financing in 2027</h2>
<ul>
  <li><strong>Owner CapEx (Fastest ROI):</strong> Best for factories with working capital or Part A USD Master L/C + Part B BDT local scope — captures 100% of savings for 25 years (typically 2.6–3.8 years simple payback).</li>
  <li><strong>Green Refinancing (Bangladesh Bank GTF / IDCOL):</strong> Export-oriented industries can finance 60%–80% of solar CapEx at concessionary ~5%–6% interest rates (subject to bank eligibility verification). See our <a href="bangladesh-bank-gtf-green-solar-loan-factories.html">GTF &amp; IDCOL Green Solar Loan Guide</a>.</li>
  <li><strong>5 kW – 50 kW Home &amp; Farmhouse Hybrid:</strong> Installed in 5–7 working days with LiFePO4 battery storage to eliminate Dhaka/Chattogram load-shedding.</li>
</ul>

<h2>Verify Our Numbers Instantly With Your Own BERC Meter Category</h2>
<p>Before requesting quotes from any solar company in Bangladesh, test your exact monthly savings using our <a href="../roi-calculator.html">BERC June 2026 Bangladesh Solar ROI Calculator</a>, or explore our regional hubs for <a href="../solar-epc-gazipur-savar.html">Gazipur &amp; Savar</a>, <a href="../solar-epc-dhaka-narayanganj.html">Dhaka &amp; Narayanganj</a>, and <a href="../solar-epc-chattogram.html">Chattogram</a>.</p>""",
            "faqs": [
                ("Which solar company is best for industrial rooftop solar EPC in Bangladesh?", "The right solar EPC partner combines verified Bangladesh company registration, Tier-1 bankable hardware (LONGi, JinkoSolar, Huawei, Growatt, Sungrow), non-penetrating roof mounting, SREDA Net Metering execution, and written local Dhaka O&M support — such as Wellco BD × Solar Well."),
                ("How can I verify if a solar EPC contractor follows Bangladesh Net Metering rules?", "Check that the proposed solar panels and inverters are SREDA-compliant, request stamped Single-Line Diagrams (SLD) aligned with DESCO/DPDC/BREB/BPDB guidelines, and verify the contractor includes bi-directional net-meter commissioning in writing."),
                ("How much does a factory rooftop solar project cost per watt in Bangladesh in 2027?", "Turnkey industrial rooftop solar EPC (500 kWp – 10 MWp) typically benchmarks around USD 0.36–0.44 per Wp (excluding import duty, VAT, and master LC charges), depending on roof type and HT/LT interconnection scope."),
            ],
            "related_links": [
                ("Industrial Rooftop Solar Cost &amp; Payback (BD)", "industrial-rooftop-solar-cost-payback-bangladesh.html"),
                ("Bangladesh SREDA Net Metering Guide", "bangladesh-net-metering-sreda-guide.html"),
                ("5 kW &amp; 10 kW Solar System Price in BD (2027)", "5kw-10kw-solar-system-price-bangladesh-2027.html"),
                ("Gazipur &amp; Savar RMG Solar EPC", "../solar-epc-gazipur-savar.html"),
                ("Dhaka &amp; Narayanganj Solar EPC", "../solar-epc-dhaka-narayanganj.html"),
            ],
        },
        {
            "lang": "bn",
            "rel_path": "bn/blog/best-solar-company-bangladesh-guide-2027.html",
            "en_rel": "blog/best-solar-epc-company-bangladesh-buyers-guide-2027.html",
            "bn_rel": "bn/blog/best-solar-company-bangladesh-guide-2027.html",
            "kicker": "বাংলা গাইড · সেরা সোলার কোম্পানি ও EPC নির্বাচন ২০২৭",
            "title": "বাংলাদেশের সেরা সোলার কোম্পানি ও EPC নির্বাচন গাইড ২০২৭ (SREDA চেকলিস্ট) | Wellco BD",
            "h1": "বাংলাদেশের সেরা সোলার কোম্পানি ও EPC নির্বাচন গাইড ২০২৭ (৭টি জরুরি যাচাই চেকলিস্ট)",
            "desc": "বাংলাদেশে গার্মেন্টস ফ্যাক্টরি, কমার্শিয়াল ভবন বা বাসাবাড়ির জন্য সেরা সোলার কোম্পানি ও EPC কন্ট্রাক্টর বেছে নেওয়ার ৭টি ইঞ্জিনিয়ারিং মানদণ্ড — SREDA নেট মিটারিং, Tier-1 প্যানেল ও লোকাল সার্ভিস।",
            "img1": "assets/img/blog_3d_rmg_rooftop_cost.webp",
            "img1_alt": "৩ডি ভিজ্যুয়ালাইজেশন — বাংলাদেশের সেরা সোলার ও EPC কোম্পানি নির্বাচন গাইড ২০২৭",
            "img1_cap": "৩ডি আর্কিটেকচারাল ভিজ্যুয়ালাইজেশন — বাংলাদেশে ইন্ডাস্ট্রিয়াল ও কমার্শিয়াল রুফটপ সোলার EPC (ওয়েলকো বিডি × সোলার ওয়েল)।",
            "img2": "assets/img/team_gridtie_switchgear.webp",
            "img2_alt": "ইঞ্জিনিয়ারিং রেফারেন্স — ওয়েলকো বিডি কোর টিমের ইন্ডাস্ট্রিয়াল HT/LT সুইচগিয়ার রুম",
            "img2_cap": "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — ওয়েলকো বিডি কোর টিমের ইন্ডাস্ট্রিয়াল গ্রিড-টাই সুইচগিয়ার ও নেট মিটারিং প্যানেল রুম।",
            "wa_prefill": "%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A7%A8%E0%A7%A6%E0%A7%A8%E0%A7%AD%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20%E0%A6%95%E0%A7%8B%E0%A6%AE%E0%A7%8D%E0%A6%AA%E0%A6%BE%E0%A6%A8%E0%A6%BF%20%E0%A6%97%E0%A6%BE%E0%A6%87%E0%A6%A1%20%E0%A6%AA%E0%A6%A1%E0%A6%BC%E0%A7%87%20%E0%A6%95%E0%A7%8B%E0%A6%9F%E0%A7%87%E0%A6%B6%E0%A6%A8%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4",
            "geo_summary": "২০২৭ সালে বাংলাদেশে একটি বিশ্বস্ত সোলার ও EPC কোম্পানি নির্বাচনের আগে অবশ্যই ৭টি বিষয় যাচাই করুন: (১) বাংলাদেশে নিবন্ধিত অফিস ও RJSC রেজিস্ট্রেশন, (২) আসল Tier-1 সোলার প্যানেল (LONGi/JinkoSolar) ও Huawei/Growatt/Sungrow ইনভার্টার, (৩) টিনের ছাদে ছিদ্রবিহীন (Non-Penetrating) অ্যালুমিনিয়াম ক্ল্যাম্প ও ওয়াটারপ্রুফিং গ্যারান্টি, (৪) SREDA ও DESCO/DPDC/BREB/BPDB নেট মিটারিং অনুমোদন, (৫) বাস্তবসম্মত বিদ্যুৎ উৎপাদন হিসাব, (৬) স্বচ্ছ BOQ কোটেশন এবং (৭) ৪৮ ঘণ্টার লোকাল O&M সার্ভিস।",
            "body_html": """<h2>শুধু সবচেয়ে কম দাম দেখে সোলার কোম্পানি বাছাই করা কেন ঝুঁকিপূর্ণ?</h2>
<p>গুগলে <strong>"সোলার কোম্পানি বাংলাদেশ"</strong> বা <strong>"সোলার ইপিসি বাংলাদেশ"</strong> খুঁজলে অনেক সাধারণ দোকানদার ও ট্রেডার পাওয়া যায়। কিন্তু একটি সোলার প্ল্যান্টকে বাংলাদেশের প্রচণ্ড বর্ষা, রোদ ও ঘূর্ণিঝড়ের মধ্যে টানা <strong>২৫ বছর</strong> নিরাপদে বিদ্যুৎ উৎপাদন করতে হয়। অভিজ্ঞ ইঞ্জিনিয়ারিং ও লোকাল O&M টিম না থাকলে ছাদ লিক হওয়া, ইনভার্টার নষ্ট হওয়া বা নেট মিটারিং অনুমোদন আটকে যাওয়ার ঝুঁকি তৈরি হয়।</p>

<h2>বাংলাদেশের সেরা সোলার কোম্পানি যাচাইয়ের ৭টি মানদণ্ড (২০২৭)</h2>
<table class="v-data-table">
  <thead><tr><th>নং</th><th>চুক্তির আগে যা যাচাই করবেন</th><th>যে ভুলটি এড়িয়ে চলবেন</th><th>Wellco BD × Solar Well স্ট্যান্ডার্ড</th></tr></thead>
  <tbody>
    <tr><td><strong>০১</strong></td><td>বাংলাদেশে নিবন্ধিত অফিস</td><td>কোনো স্থায়ী ইঞ্জিনিয়ারিং অফিস ছাড়া ব্রোকার</td><td>ঢাকা বারিধারা DOHS অফিস (RJSC C-211045/2026)</td></tr>
    <tr><td><strong>০২</strong></td><td>আসল Tier-1 প্যানেল ও ইনভার্টার</td><td>সিরিয়ালবিহীন বা নন-ওয়ারেন্টি প্রোডাক্ট</td><td>১০০% আসল LONGi/JinkoSolar + Huawei/Growatt/Sungrow</td></tr>
    <tr><td><strong>০৩</strong></td><td>ছাদ সুরক্ষা ও মাউন্টিং</td><td>টিনের ছাদ ড্রিল করে স্ক্রু বসানো</td><td>ছিদ্রবিহীন অ্যালুমিনিয়াম ক্ল্যাম্প ও ২৪ মাসের ওয়াটারপ্রুফিং গ্যারান্টি*</td></tr>
    <tr><td><strong>০৪</strong></td><td>SREDA ও ইউটিলিটি নেট মিটারিং</td><td>নেট মিটারিং দায়িত্ব গ্রাহকের ঘাড়ে চাপানো</td><td>DESCO, DPDC, BREB ও BPDB সম্পূর্ণ আবেদন ও SLD সাপোর্ট</td></tr>
    <tr><td><strong>০৫</strong></td><td>বাস্তবসম্মত ROI ও পেব্যাক</td><td>অবাস্তব বেশি উৎপাদন দেখিয়ে ১.৫ বছরের পেব্যাক দাবি</td><td>বাংলাদেশ রোদের বাস্তব হিসাবে ফ্যাক্টরিতে ২.৬–৩.৮ বছর পেব্যাক</td></tr>
    <tr><td><strong>০৬</strong></td><td>HT/LT সুইচগিয়ার ও জেনারেটর সিঙ্ক</td><td>রিভার্স-পাওয়ার প্রোটেকশন ছাড়া সংযোগ</td><td>সম্পূর্ণ HT/LT প্রোটেকশন ও ডিজেল জেনারেটর সিনক্রোনাইজেশন</td></tr>
    <tr><td><strong>০৭</strong></td><td>আফটার-সেলস সার্ভিস ও ওয়ারেন্টি</td><td>ইনস্টলেশনের পর ফোন না ধরা</td><td>২৪/৭ রিমোট মনিটরিং + ঢাকায় ৪৮ ঘণ্টার ইঞ্জিনিয়ার সাপোর্ট*</td></tr>
  </tbody>
</table>
<p><em>*স্ট্যান্ডার্ড EPC কাঠামো; চূড়ান্ত ওয়ারেন্টি ও SLA শর্তাবলি স্বাক্ষরিত প্রজেক্ট চুক্তি অনুযায়ী প্রযোজ্য।</em></p>

<h2>কোটেশন নেওয়ার আগে নিজেই বিদ্যুৎ বিল সাশ্রয় হিসাব করুন</h2>
<p>যেকোনো সোলার কোম্পানির সাথে কথা বলার আগে আমাদের <a href="../roi-calculator.html">BERC ২০২৬ বাংলাদেশ সোলার ROI ক্যালকুলেটর</a> ব্যবহার করে আপনার ফ্যাক্টরি বা বাসার মাসিক সাশ্রয় দেখে নিন। সরাসরি লোকাল সার্ভিসের জন্য দেখুন: <a href="../solar-epc-gazipur-savar.html">গাজীপুর ও সাভার</a>, <a href="../solar-epc-dhaka-narayanganj.html">ঢাকা ও নারায়ণগঞ্জ</a> এবং <a href="../solar-epc-chattogram.html">চট্টগ্রাম সোলার EPC</a>।</p>""",
            "faqs": [
                ("বাংলাদেশে ইন্ডাস্ট্রিয়াল সোলারের জন্য ভালো কোম্পানি কীভাবে চিনব?", "যাদের বাংলাদেশে নিবন্ধিত অফিস, নিজস্ব ইলেকট্রিক্যাল ও স্ট্রাকচারাল ইঞ্জিনিয়ার, Tier-1 প্যানেল/ইনভার্টার সাপ্লাই, SREDA নেট মিটারিং অভিজ্ঞতা এবং লিখিত লোকাল ওয়ারেন্টি রয়েছে — যেমন Wellco BD × Solar Well।"),
                ("ফ্রি সাইট সার্ভে করতে কি কোনো টাকা লাগে?", "না। ঢাকা, গাজীপুর, সাভার, নারায়ণগঞ্জ ও চট্টগ্রামে আমাদের ইঞ্জিনিয়ারিং টিম সম্পূর্ণ বিনামূল্যে ছাদ পরিদর্শন ও প্রাথমিক ROI হিসাব করে দেয়।"),
            ],
            "related_links": [
                ("ফ্যাক্টরি সোলার খরচ ও পেব্যাক গাইড", "industrial-solar-cost-bangladesh.html"),
                ("৫ ও ১০ কিলোওয়াট সোলার দাম ২০২৭", "5kw-10kw-solar-system-price-bangladesh-2027.html"),
                ("বাংলাদেশে নেট মিটারিং গাইড", "net-metering-bangladesh-guide.html"),
                ("ইন্ডাস্ট্রিয়াল সোলার EPC সার্ভিস", "../industrial-solar-epc.html"),
                ("হোম ও ফার্মহাউস হাইব্রিড সোলার", "../home-farmhouse-solar.html"),
            ],
        },
        {
            "lang": "en",
            "rel_path": "blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
            "en_rel": "blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
            "bn_rel": "bn/blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
            "kicker": "ENGLISH · 5 KW & 10 KW SOLAR PRICE BANGLADESH 2027",
            "title": "5 kW & 10 kW Solar System Price in Bangladesh (2027 On-Grid vs Hybrid Guide) | Wellco BD",
            "h1": "5 kW &amp; 10 kW Solar System Price in Bangladesh (2027 On-Grid vs Hybrid LiFePO4 Guide)",
            "desc": "Complete 2027 price breakdown of 5 kW and 10 kW rooftop solar systems in Bangladesh — On-Grid vs Hybrid LiFePO4 battery cost drivers, AC load capacity, BERC LT-A monthly savings, and payback period.",
            "img1": "assets/img/blog_3d_home_hybrid_villa.webp",
            "img1_alt": "3D Architectural Visualization — 5 kW and 10 kW Hybrid Solar System on Dhaka Duplex & Farmhouse",
            "img1_cap": "3D Architectural Visualization — Elevated solar pergola and 5 kW–10 kW LiFePO4 hybrid system for Dhaka, Gazipur, and Chattogram homes.",
            "img2": "assets/img/team_industrial_roof_sunny.webp",
            "img2_alt": "Real Engineering Reference — High-Efficiency Monocrystalline Rooftop Solar PV Installation by Wellco BD Core Team",
            "img2_cap": "Real Engineering Reference — Precision-mounted Tier-1 monocrystalline solar PV array delivered by Wellco BD Core Installation Team.",
            "wa_prefill": "Hello%20Wellco%20BD%2C%20please%20share%20today%27s%20verified%20BDT%20price%20for%20a%205kW%20or%2010kW%20solar%20system%20in%20Bangladesh.",
            "geo_summary": "In Bangladesh in 2027, a turnkey 5 kW On-Grid rooftop solar system typically starts around BDT 2.9–3.6 Lakh (no battery, maximum bill reduction via Net Metering), while a 5 kW Hybrid Solar System with 5–10 kWh LiFePO4 lithium backup benchmarks around BDT 5.5–7.5 Lakh. A 10 kW 3-Phase On-Grid system typically ranges from BDT 5.5–6.8 Lakh, and a 10 kW Hybrid LiFePO4 system ranges from BDT 10.5–14.5 Lakh depending on battery capacity, inverter brand, and elevated pergola structure.",
            "body_html": """<h2>5 kW vs 10 kW Solar System in Bangladesh: 2027 Indicative Comparison</h2>
<table class="v-data-table">
  <thead><tr><th>System Type</th><th>Annual Yield (Est.)</th><th>Indicative 2027 Market Range (BDT)</th><th>What It Runs &amp; Best Use Case</th></tr></thead>
  <tbody>
    <tr><td><strong>5 kW On-Grid (No Battery)</strong></td><td>~6,400 – 6,800 kWh/yr</td><td>৳2.90 – ৳3.60 Lakh*</td><td>Cuts BERC LT-A home/shop bill by 60–80%; exports surplus via Net Metering</td></tr>
    <tr><td><strong>5 kW Hybrid + LiFePO4 (5–10 kWh)</strong></td><td>~6,400 – 6,800 kWh/yr</td><td>৳5.50 – ৳7.50 Lakh*</td><td>Runs lights, fans, fridge, Wi-Fi + 1–2 inverter ACs seamlessly during load-shedding</td></tr>
    <tr><td><strong>10 kW 3-Phase On-Grid</strong></td><td>~12,800 – 14,000 kWh/yr</td><td>৳5.50 – ৳6.80 Lakh*</td><td>Duplexes, clinics, offices, small workshops with 3-phase DESCO/DPDC/BREB meters</td></tr>
    <tr><td><strong>10 kW 3-Phase Hybrid + LiFePO4</strong></td><td>~12,800 – 14,000 kWh/yr</td><td>৳10.50 – ৳14.50 Lakh*</td><td>Full duplex / farmhouse / resort backup (3–4 ACs, pump, fridge) + zero diesel cost</td></tr>
  </tbody>
</table>
<p><em>*Indicative Bangladesh 2027 market guidance only — exact turnkey BDT quotation depends on LiFePO4 battery kWh size, Tier-1 inverter selection (Huawei / Growatt / GoodWe / Deye), roof mounting height (standard vs elevated walkway pergola), and site cabling distance.</em></p>

<h2>What Actually Moves the Price of a 5 kW or 10 kW System?</h2>
<ul>
  <li><strong>Battery Chemistry (LiFePO4 vs Lead-Acid):</strong> Grade-A LiFePO4 lithium packs cost more upfront than tubular IPS batteries, but deliver 4,000–6,000+ cycles (8–12+ years) instead of failing every 18–24 months.</li>
  <li><strong>Elevated Pergola vs Low-Profile Mounting:</strong> Dhaka homeowners often choose a 2.4m hot-dip galvanized elevated canopy so the roof stays 100% usable and cooler underneath.</li>
  <li><strong>Protection &amp; Earthing Quality:</strong> Genuine DC/AC surge protection (SPD), DC isolators, UV-rated 4–6 mm² solar cables, and dedicated copper earthing protect your home inverter during Bangladesh lightning storms.</li>
</ul>

<h2>Calculate Your Exact Monthly BDT Savings</h2>
<p>Test <strong>5 kWp</strong> or <strong>10 kWp</strong> directly on our <a href="../roi-calculator.html">BERC June 2026 Bangladesh Solar ROI Calculator</a>, or compare against IPS and diesel generators in our <a href="hybrid-solar-vs-ips-generator-dhaka-bangladesh.html">Hybrid Solar vs IPS 5-Year Dhaka Cost Guide</a>. Ready to book? Explore our turnkey <a href="../products/home-solar-kit-5kw.html">5 kWp Home Kit</a> and <a href="../products/home-solar-kit-10kw.html">10 kWp 3-Phase System</a>.</p>""",
            "faqs": [
                ("How much roof space do I need for a 5 kW or 10 kW solar system in Bangladesh?", "A 5 kWp system using modern 620W–650W N-Type modules needs roughly 350–450 sq ft of shadow-free roof; a 10 kWp system requires roughly 700–900 sq ft."),
                ("Can a 5 kW solar system cut my Dhaka DESCO or DPDC bill to near zero?", "For a home using 500–600 units/month on high BERC LT-A slabs (৳11.46–৳14.61/unit + 5% VAT), a 5 kWp system generates ~530–565 units/month on average — cutting annual utility bills by 65%–85% with Net Metering."),
                ("How fast does Wellco BD install a 5 kW or 10 kW home solar system?", "After a free 48-hour site survey in Dhaka, Gazipur, or Chattogram, full turnkey installation and commissioning takes 5 to 7 working days."),
            ],
            "related_links": [
                ("5 kWp Home Hybrid Solar Kit Specs", "../products/home-solar-kit-5kw.html"),
                ("10 kWp 3-Phase Solar System Specs", "../products/home-solar-kit-10kw.html"),
                ("Hybrid Solar vs IPS &amp; Generator (Dhaka)", "hybrid-solar-vs-ips-generator-dhaka-bangladesh.html"),
                ("Home &amp; Farmhouse Solar Solutions", "../home-farmhouse-solar.html"),
                ("Bangladesh Solar ROI Calculator", "../roi-calculator.html"),
            ],
        },
        {
            "lang": "bn",
            "rel_path": "bn/blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
            "en_rel": "blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
            "bn_rel": "bn/blog/5kw-10kw-solar-system-price-bangladesh-2027.html",
            "kicker": "বাংলা প্রাইস গাইড · ৫ ও ১০ কিলোওয়াট সোলার সিস্টেম দাম ২০২৭",
            "title": "বাংলাদেশে ৫ কিলোওয়াট ও ১০ কিলোওয়াট সোলার সিস্টেমের দাম ২০২৭ (অন-গ্রিড ও হাইব্রিড) | Wellco BD",
            "h1": "বাংলাদেশে ৫ কিলোওয়াট ও ১০ কিলোওয়াট সোলার সিস্টেমের দাম ২০২৭ (অন-গ্রিড বনাম হাইব্রিড)",
            "desc": "ঢাকা, গাজীপুর ও চট্টগ্রামে ৫ কিলোওয়াট ও ১০ কিলোওয়াট অন-গ্রিড এবং LiFePO4 হাইব্রিড সোলার সিস্টেমের ২০২৭ সালের দাম, কয়টি এসি চলবে, ছাদের জায়গা ও মাসিক বিদ্যুৎ বিল সাশ্রয়ের সম্পূর্ণ হিসাব।",
            "img1": "assets/img/blog_3d_home_hybrid_villa.webp",
            "img1_alt": "৩ডি ভিজ্যুয়ালাইজেশন — বাংলাদেশে ৫ ও ১০ কিলোওয়াট হোম ও ফার্মহাউস হাইব্রিড সোলার সিস্টেম",
            "img1_cap": "৩ডি আর্কিটেকচারাল ভিজ্যুয়ালাইজেশন — ঢাকা ও চট্টগ্রামের ডুপ্লেক্স বাড়ি ও ফার্মহাউসের ছাদে ৫–১০ কিলোওয়াট হাইব্রিড সোলার পারগোলা।",
            "img2": "assets/img/team_industrial_roof_sunny.webp",
            "img2_alt": "ইঞ্জিনিয়ারিং রেফারেন্স — ওয়েলকো বিডি কোর টিমের উচ্চ-দক্ষতাসম্পন্ন রুফটপ সোলার প্যানেল",
            "img2_cap": "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — ওয়েলকো বিডি কোর ইনস্টলেশন টিমের মানসম্মত রুফটপ সোলার প্যানেল অ্যারে।",
            "wa_prefill": "%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A7%AB%20%E0%A6%AC%E0%A6%BE%20%E0%A7%A7%E0%A7%A6%20%E0%A6%95%E0%A6%BF%E0%A6%B2%E0%A7%8B%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%9F%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20%E0%A6%B8%E0%A6%BF%E0%A6%B8%E0%A7%8D%E0%A6%9F%E0%A7%87%E0%A6%AE%E0%A7%87%E0%A6%B0%20%E0%A6%86%E0%A6%9C%E0%A6%95%E0%A7%87%E0%A6%B0%20%E0%A6%A6%E0%A6%BE%E0%A6%AE%20%E0%A6%9C%E0%A6%BE%E0%A6%A8%E0%A6%A4%E0%A7%87%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4",
            "geo_summary": "২০২৭ সালে বাংলাদেশে ৫ কিলোওয়াট অন-গ্রিড সোলার সিস্টেমের (ব্যাটারি ছাড়া) আনুমানিক খরচ ২.৯–৩.৬ লক্ষ টাকা এবং LiFePO4 লিথিয়াম ব্যাটারিসহ ৫ কিলোওয়াট হাইব্রিড সিস্টেমের খরচ ৫.৫–৭.৫ লক্ষ টাকা। আর ১০ কিলোওয়াট ৩-ফেজ অন-গ্রিড সিস্টেম ৫.৫–৬.৮ লক্ষ টাকা এবং লিথিয়াম ব্যাটারিসহ ১০ কিলোওয়াট হাইব্রিড সিস্টেম ১০.৫–১৪.৫ লক্ষ টাকার মধ্যে হয়ে থাকে (ব্যাটারি সাইজ ও ছাদের স্ট্রাকচারভেদে পরিবর্তনশীল)।",
            "body_html": """<h2>৫ কিলোওয়াট বনাম ১০ কিলোওয়াট সোলার সিস্টেম দাম ও তুলনা (২০২৭ বাংলাদেশ)</h2>
<table class="v-data-table">
  <thead><tr><th>সিস্টেমের ধরন</th><th>বার্ষিক বিদ্যুৎ উৎপাদন</th><th>২০২৭ আনুমানিক বাজারদর (টাকা)</th><th>কী কী চলবে ও উপযোগিতা</th></tr></thead>
  <tbody>
    <tr><td><strong>৫ kW অন-গ্রিড (ব্যাটারি ছাড়া)</strong></td><td>~৬,৪০০ – ৬,৮০০ ইউনিট/বছর</td><td>৳২.৯০ – ৳৩.৬০ লক্ষ*</td><td>বাসা/অফিসের বিদ্যুৎ বিল ৬০–৮০% কমায় (নেট মিটারিংসহ)</td></tr>
    <tr><td><strong>৫ kW হাইব্রিড + LiFePO4 (৫–১০ kWh)</strong></td><td>~৬,৪০০ – ৬,৮০০ ইউনিট/বছর</td><td>৳৫.৫০ – ৳৭.৫০ লক্ষ*</td><td>লোডশেডিংয়ে লাইট, ফ্যান, ফ্রিজ, ওয়াই-ফাই + ১–২টি ইনভার্টার এসি</td></tr>
    <tr><td><strong>১০ kW ৩-ফেজ অন-গ্রিড</strong></td><td>~১২,৮০০ – ১৪,০০০ ইউনিট/বছর</td><td>৳৫.৫০ – ৳৬.৮০ লক্ষ*</td><td>ডুপ্লেক্স বাড়ি, ক্লিনিক, শোরুম ও ছোট কারখানায় দ্রুত পেব্যাক</td></tr>
    <tr><td><strong>১০ kW ৩-ফেজ হাইব্রিড + LiFePO4</strong></td><td>~১২,৮০০ – ১৪,০০০ ইউনিট/বছর</td><td>৳১০.৫০ – ৳১৪.৫০ লক্ষ*</td><td>বড় ডুপ্লেক্স ও ফার্মহাউসে ৩–৪টি এসি, মোটর ও সম্পূর্ণ ব্যাকআপ</td></tr>
  </tbody>
</table>
<p><em>*২০২৭ সালের আনুমানিক বাজারদর মাত্র; চূড়ান্ত টাকা (BDT) কোটেশন LiFePO4 ব্যাটারি ক্যাপাসিটি, ইনভার্টার ব্র্যান্ড (Huawei/Growatt/GoodWe), এলিভেটেড পারগোলা এবং সাইট সার্ভের পর নির্ধারিত হয়।</em></p>

<h2>দামের পার্থক্য কেন হয়? কেনার আগে যে ৩টি বিষয় খেয়াল রাখবেন</h2>
<ul>
  <li><strong>ব্যাটারির মান (LiFePO4 বনাম টিউবুলার):</strong> ভালো মানের LiFePO4 লিথিয়াম ব্যাটারি ৮–১২+ বছর চলে এবং দ্রুত চার্জ হয়, যেখানে সাধারণ আইপিএস ব্যাটারি ২ বছরেই বদলাতে হয়।</li>
  <li><strong>এলিভেটেড ছাদ স্ট্রাকচার:</strong> ঢাকার বাসাবাড়িতে ২.৪ মিটার উঁচু গ্যালভানাইজড পারগোলা বসালে ছাদ পুরোপুরি হাঁটাচলা ও বাগানের জন্য ব্যবহার করা যায়।</li>
  <li><strong>বজ্রপাত ও সার্জ প্রোটেকশন (AC/DC SPD):</strong> আসল SPD, আর্থিং ও UV-প্রুফ সোলার ক্যাবল ছাড়া ইনভার্টার নিরাপদ থাকে না।</li>
</ul>

<h2>নিজের বাসার মাসিক সাশ্রয় হিসাব করুন</h2>
<p>আমাদের <a href="../roi-calculator.html">বাংলাদেশ সোলার ROI ক্যালকুলেটরে</a> ৫ বা ১০ কিলোওয়াট সিলেক্ট করে এখনই মাসিক সাশ্রয় দেখুন। বিস্তারিত প্রোডাক্ট স্পেসিফিকেশন: <a href="../products/home-solar-kit-5kw.html">৫ kWp হোম সোলার প্যাকেজ</a> · <a href="../products/home-solar-kit-10kw.html">১০ kWp ৩-ফেজ সোলার প্যাকেজ</a>।</p>""",
            "faqs": [
                ("৫ কিলোওয়াট সোলার বসাতে ছাদে কতটুকু জায়গা লাগে?", "আধুনিক ৬২০W–৬৫০W মনোক্রিস্টালাইন প্যানেল ব্যবহার করলে ৫ কিলোওয়াটের জন্য ৩৫০–৪৫০ বর্গফুট এবং ১০ কিলোওয়াটের জন্য ৭০০–৯০০ বর্গফুট ছায়ামুক্ত ছাদ প্রয়োজন।"),
                ("৫ কিলোওয়াট সোলার মাসে কত টাকা বিদ্যুৎ বিল বাঁচাবে?", "ঢাকা বা চট্টগ্রামে উচ্চ-স্ল্যাব আবাসিক মিটারে (১১.৪৬–১৪.৬১ টাকা/ইউনিট + ৫% ভ্যাট) ৫ কিলোওয়াট সোলার মাসে গড়ে ৫৩০–৫৬৫ ইউনিট বিদ্যুৎ উৎপাদন করে, যা মাসে প্রায় ৬,৫০০–৮,৫০০ টাকা বিল সাশ্রয় করে।"),
                ("হোয়াটসঅ্যাপে কি আজকের সঠিক দাম ও ফ্রি সার্ভে পাওয়া যাবে?", "হ্যাঁ, +880 1352-424213 নম্বরে হোয়াটসঅ্যাপ করলে ৪৮ ঘণ্টার মধ্যে আমাদের ঢাকা বা চট্টগ্রাম ইঞ্জিনিয়ার ফ্রি সাইট সার্ভে করে চূড়ান্ত BOQ দেবেন।"),
            ],
            "related_links": [
                ("৫ kWp হোম সোলার প্যাকেজ স্পেসিফিকেশন", "../products/home-solar-kit-5kw.html"),
                ("১০ kWp ৩-ফেজ সোলার প্যাকেজ স্পেসিফিকেশন", "../products/home-solar-kit-10kw.html"),
                ("হাইব্রিড সোলার বনাম আইপিএস ও জেনারেটর", "hybrid-solar-vs-ips-generator-dhaka-bangladesh.html"),
                ("হোম ও ফার্মহাউস হাইব্রিড সোলার সার্ভিস", "../home-farmhouse-solar.html"),
                ("বাংলাদেশ সোলার ROI ক্যালকুলেটর", "../roi-calculator.html"),
            ],
        },
    ]
    for a in articles:
        build_article_page(a)

    update_en_blog_hub()
    fix_existing_bn_nav_links()
    print("ALL WAVE 4 PAGES GENERATED & SILO-VERIFIED!")


if __name__ == "__main__":
    main()
