#!/usr/bin/env python3
"""
Wellco BD (wellcobd.com) — Corporate Trust & Evidence Pages Builder
Generates 6 canonical, zero-CJK corporate entity pages (EN + বাংলা):
  - about.html & bn/about.html
  - credentials.html & bn/credentials.html
  - projects.html & bn/projects.html
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://wellcobd.com"
CSS_V = "20270102i"
JS_V = "20270102f"

ORG_SCHEMA = {
    "@type": "Organization",
    "@id": f"{SITE}/#organization",
    "name": "Wellco BD Electromechanical Co. Ltd.",
    "alternateName": ["Wellco BD", "WELLCOBD", "ওয়েলকো বিডি"],
    "url": f"{SITE}/",
    "logo": f"{SITE}/assets/logos/wellco_logo.png",
    "image": f"{SITE}/assets/img/hero_poster.webp",
    "telephone": "+8801352424213",
    "email": "solarwellbd@gmail.com",
    "description": (
        "Wellco BD Electromechanical Co. Ltd. (Wellco BD / WELLCOBD) is a Dhaka-registered "
        "engineering company providing industrial rooftop solar EPC, Building MEP, commercial BESS, "
        "solar street lighting, and residential hybrid solar solutions across Bangladesh."
    ),
    "identifier": [
        {
            "@type": "PropertyValue",
            "propertyID": "RJSC Registration Number",
            "value": "C-211045/2026",
        },
        {
            "@type": "PropertyValue",
            "propertyID": "BCCCI Membership Number",
            "value": "G1317",
        },
    ],
    "memberOf": {
        "@type": "Organization",
        "name": "Bangladesh China Chamber of Commerce & Industry (BCCCI)",
        "url": "https://bcccibd.org/",
    },
    "address": [
        {
            "@type": "PostalAddress",
            "name": "Registered Office",
            "streetAddress": "888/1, Shewrapara, Mirpur",
            "addressLocality": "Dhaka",
            "postalCode": "1216",
            "addressCountry": "BD",
        },
        {
            "@type": "PostalAddress",
            "name": "Client Consultation & Meeting Office",
            "streetAddress": "CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS, ANZ Properties",
            "addressLocality": "Dhaka",
            "postalCode": "1206",
            "addressCountry": "BD",
        },
    ],
    "areaServed": {"@type": "Country", "name": "Bangladesh"},
    "sameAs": [
        "https://www.youtube.com/channel/UCi44YO7HN-TLy3rCurGN7Uw",
        "https://www.facebook.com/profile.php?id=61597932463797",
        "https://www.instagram.com/solarwellbd/",
        "https://x.com/solarwellbd",
    ],
}

WEBSITE_SCHEMA = {
    "@type": "WebSite",
    "@id": f"{SITE}/#website",
    "url": f"{SITE}/",
    "name": "Wellco BD",
    "alternateName": "WELLCOBD",
    "publisher": {"@id": f"{SITE}/#organization"},
    "inLanguage": ["en-BD", "bn-BD"],
}

SOCIAL_ICONS_HTML = """        <div class="v-social-row" aria-label="Wellco BD Social Media">
          <a class="v-social-btn" href="https://www.facebook.com/profile.php?id=61597932463797" target="_blank" rel="noopener" aria-label="Facebook — Solar Well Bangladesh">
            <svg viewBox="0 0 24 24"><path d="M14 13.5h2.5l1-4H14v-2c0-1.03 0-2 2-2h1.5V2.14c-.326-.043-1.557-.14-2.857-.14C11.928 2 10 3.657 10 6.7v2.8H7v4h3V22h4v-8.5z"/></svg>
          </a>
          <a class="v-social-btn" href="https://www.instagram.com/solarwellbd/" target="_blank" rel="noopener" aria-label="Instagram — Solar Well Bangladesh">
            <svg viewBox="0 0 24 24"><path d="M12 2.2c3.2 0 3.584.012 4.85.07 1.17.054 1.97.24 2.43.418.61.236 1.045.52 1.503.978.458.458.742.893.978 1.503.178.46.364 1.26.418 2.43.058 1.266.07 1.65.07 4.85s-.012 3.584-.07 4.85c-.054 1.17-.24 1.97-.418 2.43a4.06 4.06 0 0 1-.978 1.503 4.06 4.06 0 0 1-1.503.978c-.46.178-1.26.364-2.43.418-1.266.058-1.65.07-4.85.07s-3.584-.012-4.85-.07c-1.17-.054-1.97-.24-2.43-.418a4.06 4.06 0 0 1-1.503-.978 4.06 4.06 0 0 1-.978-1.503c-.178-.46-.364-1.26-.418-2.43C2.212 15.584 2.2 15.2 2.2 12s.012-3.584.07-4.85c.054-1.17.24-1.97.418-2.43a4.06 4.06 0 0 1 .978-1.503 4.06 4.06 0 0 1 1.503-.978c.46-.178 1.26-.364 2.43-.418C8.416 2.212 8.8 2.2 12 2.2zm0 3.638a6.162 6.162 0 1 0 0 12.324 6.162 6.162 0 0 0 0-12.324zm0 10.162a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.406-11.845a1.44 1.44 0 1 0 0 2.88 1.44 1.44 0 0 0 0-2.88z"/></svg>
          </a>
          <a class="v-social-btn" href="https://www.youtube.com/channel/UCi44YO7HN-TLy3rCurGN7Uw" target="_blank" rel="noopener" aria-label="YouTube — Solar Well Bangladesh">
            <svg viewBox="0 0 24 24"><path d="M23.5 6.2a3.02 3.02 0 0 0-2.12-2.14C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.38.56A3.02 3.02 0 0 0 .5 6.2C0 8.08 0 12 0 12s0 3.92.5 5.8a3.02 3.02 0 0 0 2.12 2.14c1.88.56 9.38.56 9.38.56s7.5 0 9.38-.56a3.02 3.02 0 0 0 2.12-2.14C24 15.92 24 12 24 12s0-3.92-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>
          </a>
          <a class="v-social-btn" href="https://x.com/solarwellbd" target="_blank" rel="noopener" aria-label="X (Twitter) — @solarwellbd">
            <svg viewBox="0 0 24 24"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>
          </a>
        </div>"""


def render_shell(
    *,
    lang: str,
    title: str,
    description: str,
    canonical_path: str,
    en_path: str,
    bn_path: str,
    schemas: list[dict],
    hero_kicker: str,
    hero_h1: str,
    hero_lead: str,
    breadcrumb_label: str,
    body_html: str,
) -> str:
    is_bn = lang == "bn"
    prefix = "../" if is_bn else ""
    alt_href = f"/{en_path}" if is_bn else f"/{bn_path}"
    alt_label = "EN" if is_bn else "বাংলা"
    home_href = "/bn/" if is_bn else "/"
    home_label = "হোম" if is_bn else "Home"

    nav_html = (
        """      <a href="/bn/industrial-solar-epc.html">সমাধানসমূহ</a>
      <a href="/bn/products.html">প্রোডাক্টস</a>
      <a href="/bn/projects.html">প্রজেক্টস</a>
      <a href="/bn/about.html">আমাদের সম্পর্কে</a>
      <a href="/bn/credentials.html">নিবন্ধন ও তথ্য</a>
      <a href="/bn/roi-calculator.html">ROI ক্যালকুলেটর</a>
      <a href="/bn/contact.html">যোগাযোগ</a>"""
        if is_bn
        else """      <a href="/industrial-solar-epc.html">Solutions</a>
      <a href="/products.html">Products</a>
      <a href="/projects.html">Projects</a>
      <a href="/about.html">About</a>
      <a href="/credentials.html">Credentials</a>
      <a href="/roi-calculator.html">ROI Calculator</a>
      <a href="/contact.html">Contact</a>"""
    )

    footer_html = (
        f"""  <footer class="virya-footer">
    <div class="vf-grid">
      <div class="vf-col">
        <p class="vf-heading">WELLCO BD · ওয়েলকো বিডি</p>
        <p style="margin:0; font-size:14px; color:rgba(238,232,226,0.78); line-height:1.6;">
          ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড (RJSC C-211045/2026 · BCCCI G1317) — বাংলাদেশে ইন্ডাস্ট্রিয়াল সোলার EPC, বিল্ডিং MEP ও BESS এবং হোম হাইব্রিড সোলার ইঞ্জিনিয়ারিং কোম্পানি। লোকাল JV ও ডেলিভারি ব্র্যান্ড: Solar Well Bangladesh।
        </p>
{SOCIAL_ICONS_HTML}
      </div>
      <div class="vf-col">
        <p class="vf-heading">সমাধানসমূহ</p>
        <ul>
          <li><a href="/bn/industrial-solar-epc.html">ইন্ডাস্ট্রিয়াল সোলার EPC</a></li>
          <li><a href="/bn/building-mep-bess.html">বিল্ডিং MEP ও BESS</a></li>
          <li><a href="/bn/home-farmhouse-solar.html">হোম ও ফার্মহাউস সোলার</a></li>
          <li><a href="/bn/solar-street-lamps.html">সোলার স্ট্রিট ও রোড লাইট</a></li>
          <li><a href="/bn/products.html">প্রোডাক্ট ক্যাটালগ</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">কোম্পানি ও যাচাইকরণ</p>
        <ul>
          <li><a href="/bn/about.html">আমাদের সম্পর্কে (About Wellco BD)</a></li>
          <li><a href="/bn/credentials.html">নিবন্ধন ও ভেরিফিকেশন (RJSC / BCCCI)</a></li>
          <li><a href="/bn/projects.html">প্রজেক্ট ও ইঞ্জিনিয়ারিং রেকর্ড</a></li>
          <li><a href="/bn/blog.html">বাংলা সোলার ব্লগ</a></li>
          <li><a href="/bn/contact.html">যোগাযোগ ও সাইট সার্ভে</a></li>
          <li><a href="/downloads/Wellco-BD_Company-Profile_EN.pdf" download>কোম্পানি প্রোফাইল PDF ↓</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">ঢাকা অফিস ও যোগাযোগ</p>
        <ul>
          <li>হোয়াটসঅ্যাপ: <a href="https://wa.me/8801352424213" target="_blank" rel="noopener">+880 1352-424213</a></li>
          <li>ইমেইল: <a href="mailto:solarwellbd@gmail.com">solarwellbd@gmail.com</a></li>
          <li>নিবন্ধিত অফিস: ৮৮৮/১ শেওড়াপাড়া, মিরপুর, ঢাকা-১২১৬</li>
          <li>মিটিং অফিস: বারিধারা DOHS, লেন ৭, প্লট ৪৪৪, ঢাকা-১২০৬</li>
        </ul>
      </div>
    </div>
    <div class="vf-bottom">
      <span>© 2027 Wellco BD Electromechanical Co. Ltd. (WELLCOBD) · RJSC C-211045/2026 · BCCCI G1317</span>
      <span><a href="/privacy-policy.html">Privacy</a> · <a href="/terms.html">Terms</a></span>
    </div>
  </footer>"""
        if is_bn
        else f"""  <footer class="virya-footer">
    <div class="vf-grid">
      <div class="vf-col">
        <p class="vf-heading">WELLCO BD (WELLCOBD)</p>
        <p style="margin:0; font-size:14px; color:rgba(238,232,226,0.78); line-height:1.6;">
          Wellco BD Electromechanical Co. Ltd. (RJSC C-211045/2026 · BCCCI Member G1317) — Turnkey Industrial Solar PV EPC, Building MEP &amp; BESS, Commercial Solar Street Lamps, and Residential Solar in Bangladesh. Local Bangladesh JV delivery brand: Solar Well Bangladesh.
        </p>
{SOCIAL_ICONS_HTML}
      </div>
      <div class="vf-col">
        <p class="vf-heading">Solutions</p>
        <ul>
          <li><a href="/industrial-solar-epc.html">Industrial &amp; RMG Solar EPC</a></li>
          <li><a href="/building-mep-bess.html">Building MEP &amp; BESS</a></li>
          <li><a href="/home-farmhouse-solar.html">Home &amp; Farmhouse Solar</a></li>
          <li><a href="/solar-street-lamps.html">Solar Street &amp; Ad Lamps</a></li>
          <li><a href="/products.html">Products Catalog</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">Company &amp; Trust</p>
        <ul>
          <li><a href="/about.html">About Wellco BD (WELLCOBD)</a></li>
          <li><a href="/credentials.html">Credentials &amp; Verification (RJSC / BCCCI)</a></li>
          <li><a href="/projects.html">Project Evidence &amp; Track Record</a></li>
          <li><a href="/blog.html">Solar &amp; MEP Blog (EN + বাংলা)</a></li>
          <li><a href="/faq.html">FAQ &amp; Entity Verification</a></li>
          <li><a href="/downloads/Wellco-BD_Company-Profile_EN.pdf" download>Company Profile PDF ↓</a></li>
        </ul>
      </div>
      <div class="vf-col">
        <p class="vf-heading">Dhaka Offices &amp; Desk</p>
        <ul>
          <li>WhatsApp: <a href="https://wa.me/8801352424213" target="_blank" rel="noopener">+880 1352-424213</a></li>
          <li>Email: <a href="mailto:solarwellbd@gmail.com">solarwellbd@gmail.com</a></li>
          <li>Registered: 888/1, Shewrapara, Mirpur, Dhaka-1216</li>
          <li>Meeting Office: Plot #444, Lane #7, Baridhara DOHS, Dhaka-1206</li>
        </ul>
      </div>
    </div>
    <div class="vf-bottom">
      <span>© 2027 Wellco BD Electromechanical Co. Ltd. (WELLCOBD) · RJSC C-211045/2026 · BCCCI G1317</span>
      <span><a href="/privacy-policy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/contact.html">Request Industrial BOQ</a></span>
    </div>
  </footer>"""
    )

    schema_blocks = "\n".join(
        f'  <script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in schemas
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <link rel="canonical" href="{SITE}/{canonical_path}" />
  <link rel="alternate" hreflang="en-BD" href="{SITE}/{en_path}" />
  <link rel="alternate" hreflang="bn-BD" href="{SITE}/{bn_path}" />
  <link rel="alternate" hreflang="x-default" href="{SITE}/{en_path}" />
  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png" />
  <link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png" />
  <link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <link rel="manifest" href="/site.webmanifest" />
  <link rel="ard" href="/.well-known/ard.json" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{SITE}/{canonical_path}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:image" content="{SITE}/assets/img/hero_poster.webp" />
  <meta property="og:image:width" content="1280" />
  <meta property="og:image:height" content="720" />
  <meta property="og:image:alt" content="3D Architectural Concept Visualization — Wellco BD Solar EPC in Bangladesh" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{SITE}/assets/img/hero_poster.webp" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=optional" onload="this.onload=null;this.rel='stylesheet'" />
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=optional" /></noscript>
  <link rel="preload" as="image" href="{prefix}assets/img/hero_poster.webp" fetchpriority="high" />
  <link rel="stylesheet" href="{prefix}styles.css?v={CSS_V}" />
  <script defer src="{prefix}tracking.js?v={JS_V}"></script>
{schema_blocks}
</head>
<body>
  <header class="virya-header" id="virya-header">
    <a href="{home_href}" class="v-brand">
      <img src="{prefix}assets/logos/wellco_logo.png" alt="Wellco BD Electromechanical Co. Ltd. — Official Logo, Dhaka, Bangladesh" width="128" height="128" decoding="async" />
      <div>
        <strong>WELLCO BD</strong>
      </div>
    </a>
    <nav class="v-nav">
{nav_html}
    </nav>
    <div class="v-header-right">
      <a href="{alt_href}" class="v-lang">{alt_label}</a>
    </div>
  </header>

  <main>
    <section class="sub-hero">
      <img class="sub-hero-poster" src="{prefix}assets/img/hero_poster.webp" alt="3D Architectural Concept Visualization — Wellco BD Solar EPC in Bangladesh" width="1280" height="720" fetchpriority="high" decoding="sync" />
      <canvas class="sub-hero-canvas" data-frames-base="{prefix}assets/frames/" data-poster="{prefix}assets/img/hero_poster.webp" aria-hidden="true"></canvas>
      <div class="sub-hero-scrim" aria-hidden="true"></div>
      <div class="inner">
        <div class="v-breadcrumb"><a href="{home_href}">{home_label}</a> / {breadcrumb_label}</div>
        <div class="v-kicker">{hero_kicker}</div>
        <h1>{hero_h1}</h1>
        <p class="sub-lead">{hero_lead}</p>
        <div class="hero-cta">
          <a href="{'/bn/contact.html' if is_bn else '/contact.html'}" class="v-btn v-btn-orange">{'ইন্ডাস্ট্রিয়াল BOQ অনুরোধ করুন' if is_bn else 'Request Formal Industrial BOQ'}</a>
          <a href="https://wa.me/8801352424213?text=Hello%20Wellco%20BD%2C%20I%20would%20like%20to%20verify%20credentials%20and%20discuss%20a%20solar%20EPC%20project." target="_blank" rel="noopener" class="v-btn v-btn-outline-light">WhatsApp +880 1352-424213</a>
          <a href="/downloads/Wellco-BD_Company-Profile_EN.pdf" download class="v-btn v-btn-outline-light">{'কোম্পানি প্রোফাইল (PDF)' if is_bn else 'Company Profile (PDF)'}</a>
        </div>
      </div>
    </section>

{body_html}
  </main>

{footer_html}
  <a class="wa-float" href="https://wa.me/8801352424213?text=Hello%20Wellco%20BD%2C%20I%20would%20like%20a%20solar%20EPC%20consultation%20in%20Bangladesh." target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
    <span>WhatsApp +880 1352-424213</span>
  </a>
  <script defer src="{prefix}subpage-3d.js?v=20270102a"></script>
  <script defer src="{prefix}app.js?v=20270102h"></script>
</body>
</html>
"""


def build_about_en() -> str:
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": "What is WELLCOBD?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "WELLCOBD (Wellco BD) is the official brand and web domain (wellcobd.com) of Wellco BD Electromechanical Co. Ltd., a Dhaka-registered engineering company (RJSC No. C-211045/2026; BCCCI Member G1317) delivering industrial rooftop solar EPC, Building MEP, commercial BESS, solar street lighting, and residential hybrid solar systems in Bangladesh.",
                },
            },
            {
                "@type": "Question",
                "name": "Is wellcobd.com the official Wellco BD website?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Yes. https://wellcobd.com is the sole official website of Wellco BD Electromechanical Co. Ltd. Our official Bangladesh WhatsApp & inquiry hotline is +880 1352-424213.",
                },
            },
            {
                "@type": "Question",
                "name": "What is the relationship between Wellco BD and Solar Well Bangladesh?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Wellco BD Electromechanical Co. Ltd. is the registered Bangladesh corporate and EPC contracting entity (RJSC C-211045/2026). Solar Well Bangladesh is our local Bangladesh Joint Venture (JV) sales, site-survey, and customer delivery brand operating alongside Wellco BD.",
                },
            },
            {
                "@type": "Question",
                "name": "Where is Wellco BD located in Bangladesh?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Wellco BD maintains two Dhaka locations: our Registered Office at 888/1, Shewrapara, Mirpur, Dhaka-1216 (matching our BCCCI Membership G1317 record), and our Client Consultation & Meeting Office at CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS, ANZ Properties, Dhaka-1206.",
                },
            },
            {
                "@type": "Question",
                "name": "How can I verify Wellco BD's company registration?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Procurement teams can verify Wellco BD Electromechanical Co. Ltd. via RJSC (Registration No. C-211045/2026 at docs.rjsc.gov.bd) and independently confirm our chamber listing in the Bangladesh China Chamber of Commerce & Industry (BCCCI) directory under Membership No. G1317 at bcccibd.org.",
                },
            },
        ],
    }
    bc_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "About Wellco BD (WELLCOBD)", "item": f"{SITE}/about.html"},
        ],
    }
    graph_schema = {"@context": "https://schema.org", "@graph": [ORG_SCHEMA, WEBSITE_SCHEMA]}

    body = """    <section class="band band-beige">
      <div class="inner">
        <div class="v-kicker">CORPORATE IDENTITY · WELLCO BD ELECTROMECHANICAL CO. LTD.</div>
        <h2 class="v-h2">Who is <span class="muted">Wellco BD (WELLCOBD)?</span></h2>
        <div class="v-geo-answer-box" style="margin-bottom: 32px;">
          <strong class="geo-kicker">OFFICIAL CORPORATE SUMMARY</strong>
          <p style="margin:0; font-size:16px; line-height:1.7;">
            <strong>Wellco BD Electromechanical Co. Ltd.</strong>, also known as <strong>Wellco BD</strong> and <strong>WELLCOBD</strong>, is a Dhaka-registered engineering company (<strong>RJSC No. C-211045/2026</strong> · <strong>BCCCI Member G1317</strong>) providing turnkey industrial rooftop solar PV EPC, Building MEP (HT/LT electrical, fire protection, HVAC), commercial battery energy storage (BESS), solar street lighting, and residential hybrid solar solutions across Bangladesh. Its sole official website is <strong>https://wellcobd.com</strong>.
          </p>
        </div>

        <div class="v-two-col">
          <div class="v-cap-card" style="padding:28px;">
            <div class="v-cap-tag">LEGAL CONTRACTING ENTITY</div>
            <h3>Wellco BD vs. Solar Well Bangladesh</h3>
            <p style="color:var(--muted); line-height:1.65;">
              To provide procurement clarity for industrial buyers and CFOs:
            </p>
            <ul class="v-list">
              <li><span>01</span><span><strong>Wellco BD Electromechanical Co. Ltd.</strong> is the registered Bangladesh corporate entity (RJSC No. C-211045/2026) responsible for engineering standards, industrial EPC contracting, and formal corporate documentation.</span></li>
              <li><span>02</span><span><strong>Solar Well Bangladesh</strong> is our dedicated local Bangladesh Joint Venture (JV) sales, client consultation, and site-survey delivery brand working in partnership with Wellco BD across Dhaka, Gazipur, and Chattogram.</span></li>
              <li><span>03</span><span><strong>Cross-Border Engineering Backbone:</strong> Our Bangladesh operations combine local power &amp; MEP execution experience with megawatt-scale industrial solar expertise developed by our senior international engineering team.</span></li>
            </ul>
          </div>

          <div class="v-cap-card" style="padding:28px;">
            <div class="v-cap-tag">DHAKA OFFICES &amp; VERIFICATION</div>
            <h3>Our Two Dhaka Office Locations</h3>
            <ul class="v-list">
              <li><span>01</span><span><strong>Registered Office (RJSC &amp; BCCCI G1317):</strong> 888/1, Shewrapara, Mirpur, Dhaka-1216, Bangladesh.</span></li>
              <li><span>02</span><span><strong>Client Consultation &amp; Meeting Office:</strong> CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS, ANZ Properties, Dhaka-1206, Bangladesh.</span></li>
              <li><span>03</span><span><strong>Chamber Directory:</strong> Listed in the Bangladesh China Chamber of Commerce &amp; Industry (<a href="https://bcccibd.org/member-of-bccci/" target="_blank" rel="noopener" style="text-decoration:underline;">BCCCI Member Directory — search "Wellco BD" or "G1317" ↗</a>).</span></li>
              <li><span>04</span><span><strong>Direct Desk:</strong> WhatsApp &amp; Phone <a href="https://wa.me/8801352424213" target="_blank" rel="noopener">+880 1352-424213</a> · Email <a href="mailto:solarwellbd@gmail.com">solarwellbd@gmail.com</a>.</span></li>
            </ul>
            <div style="margin-top:18px;">
              <a href="/credentials.html" class="v-btn v-btn-green v-btn-sm">View Full Verification Centre →</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="band band-white" id="leadership">
      <div class="inner">
        <div class="v-kicker">MANAGEMENT &amp; ENGINEERING LEADERSHIP</div>
        <h2 class="v-h2">Accountable people <span class="muted">behind every EPC contract.</span></h2>
        <div class="v-leader-grid">
          <div class="v-leader-card">
            <div class="v-leader-badge">MANAGING DIRECTOR · BANGLADESH</div>
            <h3>Luo Zhiqiang</h3>
            <p>Managing Director of Wellco BD Electromechanical Co. Ltd. (listed on BCCCI Membership G1317). Leads Bangladesh electromechanical contracting, heavy electrical site execution, and Dhaka corporate operations.</p>
          </div>
          <div class="v-leader-card">
            <div class="v-leader-badge">PROJECT DIRECTOR · HK &amp; INTERNATIONAL</div>
            <h3>Dominic Chow</h3>
            <p>Project Director for Hong Kong &amp; International commercial structuring, Master LC &amp; CFR Chattogram equipment supply coordination, financial ROI modeling, and international vendor prequalification.</p>
          </div>
          <div class="v-leader-card">
            <div class="v-leader-badge">OPERATIONS &amp; CLIENT REPRESENTATIVE · BD</div>
            <h3>Mohammad Mahiuddin Haider (Mahi)</h3>
            <p>Bangladesh Operations &amp; Client Representative (Solar Well Bangladesh JV). Coordinates local RMG factory meetings, site survey scheduling, utility liaison, and customer onboarding across Dhaka and Chattogram.</p>
          </div>
          <div class="v-leader-card">
            <div class="v-leader-badge">BANGLADESH PARTNER &amp; OPERATIONS · BD</div>
            <h3>Momin</h3>
            <p>Bangladesh JV Partner &amp; Client Operations Lead (Solar Well Bangladesh JV). Supports local commercial &amp; industrial client coordination, regulatory/utility follow-ups (SREDA / DNCC / local offices), and on-the-ground project delivery in Bangladesh.</p>
          </div>
          <div class="v-leader-card">
            <div class="v-leader-badge">CHIEF SOLAR INSTALLATION ENGINEER</div>
            <h3>Mr. Yan</h3>
            <p>Chief Solar Installation Engineer leading rooftop mounting engineering, non-penetrating standing-seam clamp systems, elevated H-beam concrete canopies, inverter commissioning, and QA/QC safety supervision.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="band band-beige" id="entity-faq">
      <div class="inner">
        <div class="v-kicker">BRAND &amp; ENTITY VERIFICATION FAQ</div>
        <h2 class="v-h2">Common questions <span class="muted">about WELLCOBD.</span></h2>
        <div class="v-faq-list">
          <details class="v-faq-item" open>
            <summary>What is WELLCOBD?</summary>
            <p>WELLCOBD (Wellco BD) is the official brand and website (wellcobd.com) of Wellco BD Electromechanical Co. Ltd., a Dhaka-registered solar EPC and electromechanical engineering company (RJSC No. C-211045/2026; BCCCI Member G1317) serving factories, commercial buildings, and homes in Bangladesh.</p>
          </details>
          <details class="v-faq-item">
            <summary>Is wellcobd.com the official Wellco BD website?</summary>
            <p>Yes. https://wellcobd.com is our sole official website. All official inquiries are handled through our Dhaka engineering desk on WhatsApp +880 1352-424213 or via our formal RFQ form at wellcobd.com/contact.html.</p>
          </details>
          <details class="v-faq-item">
            <summary>What is the relationship between Wellco BD and Solar Well Bangladesh?</summary>
            <p>Wellco BD Electromechanical Co. Ltd. is our registered legal contracting entity in Bangladesh. Solar Well Bangladesh is our local Bangladesh Joint Venture (JV) sales, consultation, and field delivery brand operating alongside Wellco BD.</p>
          </details>
          <details class="v-faq-item">
            <summary>Where is Wellco BD located in Bangladesh?</summary>
            <p>Our Registered Office is at 888/1, Shewrapara, Mirpur, Dhaka-1216 (matching our BCCCI directory listing G1317), and our Client Consultation &amp; Meeting Office is at CASSIOPEIA Plot # 444, Lane # 7, Baridhara DOHS, Dhaka-1206.</p>
          </details>
          <details class="v-faq-item">
            <summary>How can I verify Wellco BD's company registration?</summary>
            <p>Visit our <a href="/credentials.html" style="text-decoration:underline;">Credentials &amp; Verification Centre</a> for direct links to RJSC (Registration No. C-211045/2026) and the BCCCI Membership Directory (Membership No. G1317), or request our full Vendor Prequalification Pack for formal B2B tenders.</p>
          </details>
        </div>
      </div>
    </section>"""

    return render_shell(
        lang="en",
        title="About Wellco BD (WELLCOBD) — Corporate Identity, Leadership & Dhaka Offices",
        description="Official corporate profile of Wellco BD Electromechanical Co. Ltd. (WELLCOBD) in Dhaka, Bangladesh — RJSC C-211045/2026, BCCCI Member G1317, named leadership, and Solar Well Bangladesh JV structure.",
        canonical_path="about.html",
        en_path="about.html",
        bn_path="bn/about.html",
        schemas=[graph_schema, bc_schema, faq_schema],
        hero_kicker="ABOUT WELLCO BD (WELLCOBD) · DHAKA, BANGLADESH",
        hero_h1="About Wellco BD <span class=\"soft\">(WELLCOBD).</span>",
        hero_lead="Wellco BD Electromechanical Co. Ltd. (RJSC No. C-211045/2026 · BCCCI Member G1317) — locally registered Solar EPC & Building MEP engineering in Bangladesh.",
        breadcrumb_label="About Wellco BD",
        body_html=body,
    )


def build_about_bn() -> str:
    bc_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম", "item": f"{SITE}/bn/"},
            {"@type": "ListItem", "position": 2, "name": "আমাদের সম্পর্কে (Wellco BD)", "item": f"{SITE}/bn/about.html"},
        ],
    }
    faq_bn_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": "WELLCOBD কী?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "WELLCOBD বা Wellco BD হলো ঢাকায় নিবন্ধিত Wellco BD Electromechanical Co. Ltd. (RJSC C-211045/2026 · BCCCI মেম্বার G1317)-এর অফিশিয়াল ব্র্যান্ড ও ওয়েবসাইট (wellcobd.com), যা বাংলাদেশে ইন্ডাস্ট্রিয়াল সোলার EPC, বিল্ডিং MEP, কমার্শিয়াল BESS ও হোম হাইব্রিড সোলার সেবা প্রদান করে।",
                },
            },
            {
                "@type": "Question",
                "name": "wellcobd.com কি ওয়েলকো বিডি-এর অফিশিয়াল ওয়েবসাইট?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "হ্যাঁ। https://wellcobd.com আমাদের একমাত্র অফিশিয়াল ওয়েবসাইট এবং আমাদের অফিশিয়াল হোয়াটসঅ্যাপ ও হটলাইন নম্বর +880 1352-424213।",
                },
            },
            {
                "@type": "Question",
                "name": "Wellco BD এবং Solar Well Bangladesh-এর সম্পর্ক কী?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Wellco BD Electromechanical Co. Ltd. বাংলাদেশে নিবন্ধিত মূল কর্পোরেট ও EPC কন্ট্রাক্টিং প্রতিষ্ঠান। Solar Well Bangladesh আমাদের লোকাল জয়েন্ট ভেঞ্চার (JV) সেলস, সাইট সার্ভে ও কাস্টমার সার্ভিস ব্র্যান্ড।",
                },
            },
            {
                "@type": "Question",
                "name": "ওয়েলকো বিডি-এর নিবন্ধন কীভাবে যাচাই করবেন?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "আপনি BCCCI পাবলিক মেম্বার ডিরেক্টরিতে (bcccibd.org/member-of-bccci/) 'Wellco BD' বা 'G1317' সার্চ করে আমাদের তালিকা দেখতে পারেন এবং ফরমাল RFQ-এর মাধ্যমে আমাদের RJSC C-211045/2026 সার্টিফিকেট কপি সংগ্রহ করতে পারেন।",
                },
            },
        ],
    }
    graph_schema = {"@context": "https://schema.org", "@graph": [ORG_SCHEMA, WEBSITE_SCHEMA]}
    body = """    <section class="band band-beige">
      <div class="inner">
        <div class="v-kicker">কর্পোরেট পরিচিতি · ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড</div>
        <h2 class="v-h2">ওয়েলকো বিডি <span class="muted">(WELLCOBD) কী?</span></h2>
        <div class="v-geo-answer-box" style="margin-bottom: 32px;">
          <strong class="geo-kicker">অফিশিয়াল কোম্পানি সারসংক্ষেপ</strong>
          <p style="margin:0; font-size:16px; line-height:1.7;">
            <strong>ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড (Wellco BD / WELLCOBD)</strong> ঢাকায় নিবন্ধিত একটি ইঞ্জিনিয়ারিং কোম্পানি (<strong>RJSC নং: C-211045/2026</strong> · <strong>BCCCI মেম্বারশিপ: G1317</strong>), যা বাংলাদেশে ইন্ডাস্ট্রিয়াল রুফটপ সোলার EPC, বিল্ডিং MEP, কমার্শিয়াল BESS, সোলার স্ট্রিট লাইট এবং হোম হাইব্রিড সোলার সিস্টেম সরবরাহ ও ইনস্টলেশন করে। আমাদের একমাত্র অফিশিয়াল ওয়েবসাইট <strong>https://wellcobd.com</strong>।
          </p>
        </div>

        <div class="v-two-col">
          <div class="v-cap-card" style="padding:28px;">
            <div class="v-cap-tag">কন্ট্রাক্টিং প্রতিষ্ঠান ও লোকাল JV ব্র্যান্ড</div>
            <h3>Wellco BD এবং Solar Well Bangladesh-এর সম্পর্ক</h3>
            <ul class="v-list">
              <li><span>০১</span><span><strong>Wellco BD Electromechanical Co. Ltd.:</strong> বাংলাদেশে নিবন্ধিত মূল ইঞ্জিনিয়ারিং ও EPC কন্ট্রাক্টিং প্রতিষ্ঠান (RJSC C-211045/2026)।</span></li>
              <li><span>০২</span><span><strong>Solar Well Bangladesh:</strong> বাংলাদেশে আমাদের লোকাল জয়েন্ট ভেঞ্চার (JV) সেলস, সাইট সার্ভে এবং কাস্টমার সার্ভিস ব্র্যান্ড।</span></li>
              <li><span>০৩</span><span><strong>ঢাকার দুটি যাচাইকৃত অফিস:</strong> নিবন্ধিত অফিস — ৮৮৮/১, শেওড়াপাড়া, মিরপুর, ঢাকা-১২১৬ (BCCCI G1317 অনুযায়ী) এবং ক্লায়েন্ট মিটিং অফিস — প্লট ৪৪৪, লেন ৭, বারিধারা DOHS, ঢাকা-১২০৬।</span></li>
            </ul>
            <div style="margin-top:18px;">
              <a href="/bn/credentials.html" class="v-btn v-btn-green v-btn-sm">নিবন্ধন ও ভেরিফিকেশন দেখুন →</a>
            </div>
          </div>

          <div class="v-cap-card" style="padding:28px;">
            <div class="v-cap-tag">নেতৃত্ব ও ইঞ্জিনিয়ারিং টিম</div>
            <h3>প্রতিটি প্রজেক্টের দায়বদ্ধ নেতৃত্ব</h3>
            <ul class="v-list">
              <li><span>০১</span><span><strong>Luo Zhiqiang</strong> — ম্যানেজিং ডিরেক্টর (বাংলাদেশ), BCCCI G1317 তালিকাভুক্ত।</span></li>
              <li><span>০২</span><span><strong>Dominic Chow</strong> — প্রজেক্ট ডিরেক্টর (হংকং ও আন্তর্জাতিক সাপ্লাই ও এলসি কোঅর্ডিনেশন)।</span></li>
              <li><span>০৩</span><span><strong>Mohammad Mahiuddin Haider (Mahi)</strong> — বাংলাদেশ অপারেশনস ও ক্লায়েন্ট রিপ্রেজেন্টেটিভ (Solar Well Bangladesh JV)।</span></li>
              <li><span>০৪</span><span><strong>Momin</strong> — বাংলাদেশ JV পার্টনার ও অপারেশনস লিড (ক্লায়েন্ট কোঅর্ডিনেশন, ইউটিলিটি ও প্রজেক্ট ডেলিভারি)।</span></li>
              <li><span>০৫</span><span><strong>Mr. Yan</strong> — চিফ সোলার ইনস্টলেশন ইঞ্জিনিয়ার (মাউন্টিং, ইনভার্টার ও QA/QC)।</span></li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="band band-white" id="entity-faq-bn">
      <div class="inner">
        <div class="v-kicker">কোম্পানি ও ব্র্যান্ড যাচাইকরণ FAQ</div>
        <h2 class="v-h2">WELLCOBD সম্পর্কে <span class="muted">সাধারণ প্রশ্নাবলী।</span></h2>
        <div class="v-faq-list">
          <details class="v-faq-item" open>
            <summary>WELLCOBD কী?</summary>
            <p>WELLCOBD বা Wellco BD হলো ঢাকায় নিবন্ধিত <strong>Wellco BD Electromechanical Co. Ltd.</strong> (RJSC C-211045/2026 · BCCCI মেম্বার G1317)-এর পরিচিত ব্যবসায়িক নাম ও অফিশিয়াল ওয়েবসাইট (wellcobd.com)। প্রতিষ্ঠানটি বাংলাদেশে সোলার EPC, বিল্ডিং MEP, BESS ও হোম হাইব্রিড সোলার ইঞ্জিনিয়ারিং সেবা প্রদান করে।</p>
          </details>
          <details class="v-faq-item">
            <summary>wellcobd.com কি ওয়েলকো বিডি-এর অফিশিয়াল ওয়েবসাইট?</summary>
            <p>হ্যাঁ। https://wellcobd.com আমাদের একমাত্র অফিশিয়াল ওয়েবসাইট। আমাদের ঢাকা ইঞ্জিনিয়ারিং ডেস্কের অফিশিয়াল হোয়াটসঅ্যাপ ও ফোন নম্বর +880 1352-424213।</p>
          </details>
          <details class="v-faq-item">
            <summary>Wellco BD এবং Solar Well Bangladesh-এর সম্পর্ক কী?</summary>
            <p>Wellco BD Electromechanical Co. Ltd. আমাদের নিবন্ধিত EPC কন্ট্রাক্টিং প্রতিষ্ঠান এবং Solar Well Bangladesh আমাদের লোকাল বাংলাদেশ জয়েন্ট ভেঞ্চার (JV) সেলস ও ফিল্ড ডেলিভারি ব্র্যান্ড।</p>
          </details>
          <details class="v-faq-item">
            <summary>ওয়েলকো বিডি-এর নিবন্ধন কীভাবে যাচাই করবেন?</summary>
            <p><a href="https://bcccibd.org/member-of-bccci/" target="_blank" rel="noopener" style="text-decoration:underline;">BCCCI মেম্বার ডিরেক্টরি ↗</a>-তে "Wellco BD" বা "G1317" সার্চ করে সরাসরি যাচাই করুন এবং আমাদের <a href="/bn/credentials.html" style="text-decoration:underline;">নিবন্ধন ও ভেরিফিকেশন সেন্টার</a> দেখুন।</p>
          </details>
        </div>
      </div>
    </section>"""

    return render_shell(
        lang="bn",
        title="ওয়েলকো বিডি (Wellco BD) সম্পর্কে — কোম্পানি পরিচিতি, নেতৃত্ব ও ঢাকা অফিস",
        description="ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড (WELLCOBD) — RJSC C-211045/2026, BCCCI মেম্বার G1317, নেতৃত্ব, মিরপুর নিবন্ধিত অফিস ও বারিধারা DOHS মিটিং অফিস।",
        canonical_path="bn/about.html",
        en_path="about.html",
        bn_path="bn/about.html",
        schemas=[graph_schema, bc_schema, faq_bn_schema],
        hero_kicker="আমাদের সম্পর্কে · WELLCO BD (ওয়েলকো বিডি)",
        hero_h1="ওয়েলকো বিডি <span class=\"soft\">(WELLCOBD) পরিচিতি।</span>",
        hero_lead="ঢাকায় নিবন্ধিত সোলার EPC ও ইলেক্ট্রোমেকানিক্যাল ইঞ্জিনিয়ারিং কোম্পানি (RJSC C-211045/2026 · BCCCI G1317)।",
        breadcrumb_label="আমাদের সম্পর্কে",
        body_html=body,
    )


def build_credentials_en() -> str:
    bc_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Credentials & Verification", "item": f"{SITE}/credentials.html"},
        ],
    }
    graph_schema = {"@context": "https://schema.org", "@graph": [ORG_SCHEMA, WEBSITE_SCHEMA]}
    body = """    <section class="band band-beige">
      <div class="inner">
        <div class="v-kicker">PROCUREMENT &amp; VENDOR VERIFICATION CENTRE</div>
        <h2 class="v-h2">Independently verifiable <span class="muted">corporate credentials.</span></h2>
        <p class="v-lead" style="max-width:780px; margin-bottom:28px;">
          We publish clear, honest corporate verification records so factory owners, CFOs, and procurement teams can corroborate Wellco BD Electromechanical Co. Ltd. before requesting a site survey or Master LC quotation.
        </p>

        <table class="v-data-table" style="background:#fff; border-radius:16px; overflow:hidden;">
          <thead>
            <tr>
              <th>Credential / Record</th>
              <th>Published Details</th>
              <th>Status</th>
              <th>Independent Verification</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Legal Corporate Entity</strong></td>
              <td>Wellco BD Electromechanical Co. Ltd.</td>
              <td><span class="v-tier-badge verified">Verified Publicly</span></td>
              <td>Registered in Bangladesh</td>
            </tr>
            <tr>
              <td><strong>RJSC Incorporation No.</strong></td>
              <td><code>C-211045/2026</code></td>
              <td><span class="v-tier-badge verified">Reference Provided</span></td>
              <td><a href="https://docs.rjsc.gov.bd/" target="_blank" rel="noopener" style="text-decoration:underline;">RJSC Portal ↗</a> <small>(certificate copy &amp; QR/issue details shared on formal RFQ)</small></td>
            </tr>
            <tr>
              <td><strong>BCCCI Chamber Membership</strong></td>
              <td>Membership No. <code>G1317</code> · MD: Luo Zhiqiang · Registered: 888/1, Shewrapara, Mirpur, Dhaka-1216</td>
              <td><span class="v-tier-badge verified">Public Directory Listed</span></td>
              <td><a href="https://bcccibd.org/member-of-bccci/" target="_blank" rel="noopener" style="text-decoration:underline;">BCCCI Member Directory ↗</a> <small>(search "Wellco BD" or "G1317")</small></td>
            </tr>
            <tr>
              <td><strong>Dhaka Office Locations</strong></td>
              <td>Registered Office: 888/1 Shewrapara, Mirpur, Dhaka-1216<br/>Client Meeting Office: Plot #444, Lane #7, Baridhara DOHS, Dhaka-1206</td>
              <td><span class="v-tier-badge verified">Active Locations</span></td>
              <td><a href="/contact.html" style="text-decoration:underline;">Office Map &amp; Visit Booking →</a></td>
            </tr>
            <tr>
              <td><strong>Trade License, e-TIN &amp; VAT/BIN</strong></td>
              <td>Bangladesh municipal &amp; tax documentation maintained for contracting</td>
              <td><span class="v-tier-badge on-request">Provided in RFQ Pack</span></td>
              <td>Shared with qualified industrial buyers during prequalification</td>
            </tr>
            <tr>
              <td><strong>OCEI Electrical Licensing &amp; SREDA Net Metering</strong></td>
              <td>Project-specific electrical safety NOC, licensed supervisor sign-off, and utility Net Metering (DESCO / DPDC / BREB / BPDB)</td>
              <td><span class="v-tier-badge on-request">Project-Basis Compliance</span></td>
              <td><a href="https://e-service.ocei.gov.bd/" target="_blank" rel="noopener" style="text-decoration:underline;">OCEI e-Service ↗</a> · <a href="https://nshd.sreda.gov.bd/" target="_blank" rel="noopener" style="text-decoration:underline;">SREDA ↗</a></td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="band band-white">
      <div class="inner">
        <div class="v-kicker">INDUSTRIAL VENDOR PREQUALIFICATION PACK</div>
        <h2 class="v-h2">What factory CFOs &amp; engineers <span class="muted">receive on formal RFQ.</span></h2>
        <div class="v-two-col">
          <div class="v-cap-card" style="padding:28px;">
            <div class="v-cap-tag">TECHNICAL &amp; COMMERCIAL DOCUMENTS</div>
            <h3>Standard Prequalification Dossier</h3>
            <ul class="v-list">
              <li><span>01</span><span>24-page English Corporate Profile PDF (<a href="/downloads/Wellco-BD_Company-Profile_EN.pdf" download style="text-decoration:underline;">Download Now ↓</a>)</span></li>
              <li><span>02</span><span>Sample itemized CFR Chattogram USD + Local BDT BOQ structure</span></li>
              <li><span>03</span><span>Sample Single-Line Diagram (SLD) &amp; rooftop CAD layout</span></li>
              <li><span>04</span><span>Roof waterproofing &amp; non-penetrating standing-seam clamp method statement</span></li>
              <li><span>05</span><span>HSE safety protocol, QA/QC checklist &amp; commissioning handover template</span></li>
              <li><span>06</span><span>OEM serial-number warranty matrix (LONGi / Jinko / Huawei / Growatt)</span></li>
            </ul>
          </div>
          <div class="v-cap-card" style="padding:28px;">
            <div class="v-cap-tag">CONTRACTUAL TRANSPARENCY</div>
            <h3>Zero-Ambiguity Contracting &amp; Payment Routes</h3>
            <ul class="v-list">
              <li><span>01</span><span><strong>Large Industrial EPC (500 kWp – 10+ MWp):</strong> Structured Part A Imported Equipment (CFR Chattogram via Buyer Master LC at sight) + Part B Local Bangladesh Installation (BDT contract with Wellco BD).</span></li>
              <li><span>02</span><span><strong>Small Commercial &amp; Residential (5–150 kWp):</strong> Clear milestone-based local installation quotation after physical roof &amp; meter audit.</span></li>
              <li><span>03</span><span><strong>Warranty &amp; O&amp;M Terms:</strong> All warranty periods and 48-hour Dhaka response SLAs are governed by the signed project EPC contract.</span></li>
            </ul>
            <div style="margin-top:18px;">
              <a href="/contact.html" class="v-btn v-btn-orange v-btn-sm">Request Vendor Prequalification Pack →</a>
            </div>
          </div>
        </div>
      </div>
    </section>"""

    return render_shell(
        lang="en",
        title="Credentials & Corporate Verification — Wellco BD (RJSC C-211045/2026 · BCCCI G1317)",
        description="Verify Wellco BD Electromechanical Co. Ltd. registration (RJSC C-211045/2026), BCCCI Membership G1317, Dhaka offices, and industrial EPC vendor prequalification documentation.",
        canonical_path="credentials.html",
        en_path="credentials.html",
        bn_path="bn/credentials.html",
        schemas=[graph_schema, bc_schema],
        hero_kicker="CORPORATE VERIFICATION & COMPLIANCE · WELLCO BD",
        hero_h1="Credentials &amp; <span class=\"soft\">Verification Centre.</span>",
        hero_lead="Direct RJSC registration reference (C-211045/2026), BCCCI Chamber Membership (G1317), Dhaka offices, and industrial vendor prequalification standards.",
        breadcrumb_label="Credentials & Verification",
        body_html=body,
    )


def build_credentials_bn() -> str:
    bc_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম", "item": f"{SITE}/bn/"},
            {"@type": "ListItem", "position": 2, "name": "নিবন্ধন ও ভেরিফিকেশন", "item": f"{SITE}/bn/credentials.html"},
        ],
    }
    graph_schema = {"@context": "https://schema.org", "@graph": [ORG_SCHEMA, WEBSITE_SCHEMA]}
    body = """    <section class="band band-beige">
      <div class="inner">
        <div class="v-kicker">কোম্পানি নিবন্ধন ও ভেরিফিকেশন সেন্টার</div>
        <h2 class="v-h2">যাচাইযোগ্য কর্পোরেট <span class="muted">নিবন্ধন ও তথ্য।</span></h2>
        <table class="v-data-table" style="background:#fff; border-radius:16px; overflow:hidden;">
          <thead>
            <tr><th>নথি / রেকর্ড</th><th>বিবরণ</th><th>যাচাইকরণ লিংক</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>নিবন্ধিত প্রতিষ্ঠান</strong></td><td>Wellco BD Electromechanical Co. Ltd.</td><td>ঢাকা, বাংলাদেশ</td></tr>
            <tr><td><strong>RJSC নিবন্ধন নম্বর</strong></td><td><code>C-211045/2026</code></td><td><a href="https://docs.rjsc.gov.bd/" target="_blank" rel="noopener" style="text-decoration:underline;">RJSC পোর্টাল ↗</a></td></tr>
            <tr><td><strong>BCCCI চেম্বার মেম্বারশিপ</strong></td><td>মেম্বারশিপ নং <code>G1317</code> · MD: Luo Zhiqiang · ৮৮৮/১ শেওড়াপাড়া, মিরপুর, ঢাকা-১২১৬</td><td><a href="https://bcccibd.org/member-of-bccci/" target="_blank" rel="noopener" style="text-decoration:underline;">BCCCI মেম্বার ডিরেক্টরি ↗</a> ("Wellco BD" / "G1317")</td></tr>
            <tr><td><strong>ক্লায়েন্ট মিটিং অফিস</strong></td><td>প্লট ৪৪৪, লেন ৭, বারিধারা DOHS, ঢাকা-১২০৬</td><td><a href="/bn/contact.html" style="text-decoration:underline;">যোগাযোগ ও ম্যাপ →</a></td></tr>
            <tr><td><strong>OCEI ও SREDA কমপ্লায়েন্স</strong></td><td>প্রজেক্টভিত্তিক ইলেকট্রিক্যাল সেফটি NOC ও ইউটিলিটি নেট মিটারিং (DESCO / DPDC / BREB / BPDB)</td><td><a href="https://nshd.sreda.gov.bd/" target="_blank" rel="noopener" style="text-decoration:underline;">SREDA ↗</a></td></tr>
          </tbody>
        </table>
      </div>
    </section>"""

    return render_shell(
        lang="bn",
        title="নিবন্ধন ও ভেরিফিকেশন — ওয়েলকো বিডি (RJSC C-211045/2026 · BCCCI G1317)",
        description="ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেডের RJSC নিবন্ধন (C-211045/2026), BCCCI মেম্বারশিপ (G1317) এবং ঢাকা অফিস যাচাইকরণ।",
        canonical_path="bn/credentials.html",
        en_path="credentials.html",
        bn_path="bn/credentials.html",
        schemas=[graph_schema, bc_schema],
        hero_kicker="কর্পোরেট নিবন্ধন ও যাচাইকরণ · ওয়েলকো বিডি",
        hero_h1="নিবন্ধন ও <span class=\"soft\">ভেরিফিকেশন সেন্টার।</span>",
        hero_lead="ফ্যাক্টরি মালিক ও প্রকিউরমেন্ট টিমের জন্য স্বচ্ছ RJSC, BCCCI এবং ইন্ডাস্ট্রিয়াল প্রিকোয়ালিফিকেশন তথ্য।",
        breadcrumb_label="নিবন্ধন ও ভেরিফিকেশন",
        body_html=body,
    )


def build_projects_en() -> str:
    bc_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Projects & Engineering Track Record", "item": f"{SITE}/projects.html"},
        ],
    }
    graph_schema = {"@context": "https://schema.org", "@graph": [ORG_SCHEMA, WEBSITE_SCHEMA]}
    body = """    <section class="band band-beige">
      <div class="inner">
        <div class="v-kicker">TRANSPARENT 3-TIER PROJECT ATTRIBUTION</div>
        <h2 class="v-h2">Clear distinction between <span class="muted">Bangladesh execution, international team track record &amp; 3D concepts.</span></h2>
        <div class="v-geo-answer-box" style="margin-bottom:32px;">
          <strong class="geo-kicker">ATTRIBUTION POLICY</strong>
          <p style="margin:0; line-height:1.65;">
            Wellco BD Electromechanical Co. Ltd. separates every visual reference into three transparent categories so buyers and auditors always know exact scope and ownership: <strong>(1) Bangladesh Local MEP &amp; Power Execution</strong>, <strong>(2) Core Engineering Team's International Solar &amp; MEP Track Record</strong> (completed by our senior engineers and installation crews in China &amp; Laos), and <strong>(3) 3D Architectural Concept Visualizations</strong> prepared for Bangladesh proposals.
          </p>
        </div>

        <h3 style="font-size:24px; margin:28px 0 16px;">Tier 1 — Bangladesh Local MEP &amp; Power Infrastructure Execution</h3>
        <p style="color:var(--muted); margin:-8px 0 20px; max-width:820px;">
          Two distinct heavy-electrical and auxiliary MEP work scopes executed at the same Barisal Coal-Fired Power Plant facility in Bangladesh (disclosed as one facility with two scopes, not two separate customers).
        </p>
        <div class="v-proj-grid" style="margin-bottom:44px;">
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">BANGLADESH · LOCAL MEP EXECUTION</span>
              <img src="assets/img/mep_barisal_substation.webp" alt="Barisal Coal-Fired Power Plant, Bangladesh — Outdoor Package Substation and Heavy Electrical Execution" loading="lazy" width="1200" height="514" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Barisal Power Plant Substation &amp; Distribution</h3>
              <div class="v-proj-loc">BARISAL, BANGLADESH · HEAVY ELECTRICAL MEP</div>
              <p>On-site outdoor package substation, transformer inspection, and heavy-industrial electrical distribution execution in Barisal, Bangladesh.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">BANGLADESH · POWER PLANT MEP</span>
              <img src="assets/img/proj_barisal.webp" alt="Barisal Coal-Fired Power Plant, Bangladesh — Industrial MEP & Auxiliary Systems Execution" loading="lazy" width="1200" height="800" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Barisal Coal-Fired Power Plant — Auxiliary MEP</h3>
              <div class="v-proj-loc">BARISAL, BANGLADESH · MEP INSTALLATION</div>
              <p>Electromechanical installation, cabling, fire safety integration, and industrial auxiliary systems executed on site in Bangladesh.</p>
            </div>
          </article>
        </div>

        <h3 style="font-size:24px; margin:28px 0 16px;">Tier 2 — Core Engineering Team International Solar &amp; MEP Track Record</h3>
        <p style="color:var(--muted); margin:-8px 0 20px; max-width:820px;">
          Industrial rooftop solar, elevated H-beam canopies, inverter framing, and MEP installations delivered by our senior engineering and installation leadership (Mr. Yan &amp; technical crews) across China and Laos — now deployed directly on Bangladesh sites through Wellco BD.
        </p>
        <div class="v-proj-grid" style="margin-bottom:44px;">
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">TEAM TRACK RECORD · 2.99 MWp</span>
              <img src="assets/img/proj_guangdong.webp" alt="Engineering Team Track Record — 2.99 MWp Industrial Factory Rooftop Solar PV in Guangdong, China" loading="lazy" width="1200" height="800" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Guangdong Industrial Foundry Rooftop Solar (2.99 MWp)</h3>
              <div class="v-proj-loc">GUANGDONG, CHINA · TEAM SOLAR EPC REFERENCE</div>
              <p>Multi-megawatt standing-seam metal factory rooftop array utilizing non-penetrating clamps and zero production downtime.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">TEAM TRACK RECORD · 1.27 MWp</span>
              <img src="assets/img/proj_xiamen.webp" alt="Engineering Team Track Record — 1.27 MWp Commercial Industrial Rooftop Solar in Xiamen, China" loading="lazy" width="1200" height="800" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Xiamen Green Energy Rooftop Array (1.27 MWp)</h3>
              <div class="v-proj-loc">XIAMEN, CHINA · TEAM SOLAR EPC REFERENCE</div>
              <p>Coastal typhoon-rated industrial rooftop solar array demonstrating high-wind anchoring relevant to Chattogram coastal factories.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">TEAM TRACK RECORD · ELEVATED CANOPY</span>
              <img src="assets/img/team_canopy_array_wide.webp" alt="Engineering Team Track Record — Elevated H-Beam Concrete-Roof Industrial Solar Canopy" loading="lazy" width="1200" height="900" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Elevated Concrete-Roof H-Beam Solar Canopy</h3>
              <div class="v-proj-loc">CORE INSTALLATION TEAM · DUAL-USE CONCRETE ROOF</div>
              <p>Elevated steel solar canopy keeping flat concrete factory roofs shaded and usable underneath with dedicated maintenance walkways.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">TEAM TRACK RECORD · HUAWEI BOS</span>
              <img src="assets/img/team_huawei_inverter_frame.webp" alt="Engineering Team Track Record — Huawei String Inverters on Galvanized Steel Weatherproof Frame" loading="lazy" width="1400" height="1050" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Huawei String Inverter &amp; Grid-Tie Switchgear</h3>
              <div class="v-proj-loc">CORE INSTALLATION TEAM · WEATHERPROOF BOS</div>
              <p>Galvanized inverter frames, UV-protected DC/AC conduits, and industrial HT/LT switchgear room commissioning.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">TEAM TRACK RECORD · LAOS MEP</span>
              <img src="assets/img/proj_laos.webp" alt="Engineering Team Track Record — Pak Lay Hydropower Village Electrical & MEP in Laos" loading="lazy" width="1200" height="800" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Pak Lay Hydropower Village — MEP &amp; Power</h3>
              <div class="v-proj-loc">LAOS · INTERNATIONAL TEAM MEP REFERENCE</div>
              <p>Cross-border electromechanical infrastructure, distribution panels, and site power engineering in Southeast Asia.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">TEAM TRACK RECORD · GROUND PV</span>
              <img src="assets/img/proj_tongliao.webp" alt="Engineering Team Track Record — Ground-Mounted Distributed Solar PV Power Plant" loading="lazy" width="1200" height="832" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Ground-Mounted Distributed Solar PV</h3>
              <div class="v-proj-loc">INNER MONGOLIA · GROUND ARRAY REFERENCE</div>
              <p>Ground-mounted steel pile foundations, array layout, and inverter synchronization for industrial idle land.</p>
            </div>
          </article>
        </div>

        <h3 style="font-size:24px; margin:28px 0 16px;">Tier 3 — Bangladesh Solar 3D Architectural Concept Visualizations</h3>
        <p style="color:var(--muted); margin:-8px 0 20px; max-width:820px;">
          Illustrative 3D engineering visualizations created for Bangladesh industrial and residential feasibility studies — clearly labeled as concept renders, never presented as completed installations.
        </p>
        <div class="v-proj-grid">
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">3D CONCEPT VISUALIZATION</span>
              <img src="assets/img/render_3d_gazipur_rmg_belt.webp" alt="3D Architectural Concept Visualization — Gazipur & Savar RMG Factory Rooftop Solar EPC in Bangladesh" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Gazipur / Savar RMG Factory Rooftop Concept</h3>
              <div class="v-proj-loc">3D CONCEPT RENDER · ILLUSTRATIVE LAYOUT</div>
              <p>Concept visualization illustrating non-penetrating standing-seam rooftop solar layout for Bangladesh garment factories.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">3D CONCEPT VISUALIZATION</span>
              <img src="assets/img/render_3d_chattogram_coastal_epc.webp" alt="3D Architectural Concept Visualization — Chattogram Coastal Industrial Solar EPC in Bangladesh" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Chattogram Coastal Industrial Solar Concept</h3>
              <div class="v-proj-loc">3D CONCEPT RENDER · ILLUSTRATIVE LAYOUT</div>
              <p>Concept visualization illustrating C5 anti-corrosion, cyclone-rated solar mounting for Chattogram industrial roofs.</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">3D CONCEPT VISUALIZATION</span>
              <img src="assets/img/blog_3d_home_hybrid_villa.webp" alt="3D Architectural Concept Visualization — Dhaka & Gazipur Duplex Home Hybrid Solar Canopy" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Dhaka Duplex &amp; Farmhouse Hybrid Concept</h3>
              <div class="v-proj-loc">3D CONCEPT RENDER · ILLUSTRATIVE LAYOUT</div>
              <p>Concept visualization illustrating an elevated concrete-roof residential solar pergola paired with LiFePO4 battery storage.</p>
            </div>
          </article>
        </div>
      </div>
    </section>"""

    return render_shell(
        lang="en",
        title="Projects & Engineering Track Record — Wellco BD (Bangladesh MEP & International Solar Team)",
        description="Transparent 3-tier project portfolio of Wellco BD Electromechanical Co. Ltd.: Bangladesh Barisal MEP execution, senior engineering team international solar track record (China/Laos), and Bangladesh 3D engineering concepts.",
        canonical_path="projects.html",
        en_path="projects.html",
        bn_path="bn/projects.html",
        schemas=[graph_schema, bc_schema],
        hero_kicker="PROJECT EVIDENCE & ENGINEERING TRACK RECORD · WELLCO BD",
        hero_h1="Projects &amp; <span class=\"soft\">Engineering Record.</span>",
        hero_lead="Clearly separated into Bangladesh local MEP execution, our core engineering team's international solar track record, and labeled 3D concept visualizations.",
        breadcrumb_label="Projects & Track Record",
        body_html=body,
    )


def build_projects_bn() -> str:
    bc_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম", "item": f"{SITE}/bn/"},
            {"@type": "ListItem", "position": 2, "name": "প্রজেক্ট ও ইঞ্জিনিয়ারিং রেকর্ড", "item": f"{SITE}/bn/projects.html"},
        ],
    }
    graph_schema = {"@context": "https://schema.org", "@graph": [ORG_SCHEMA, WEBSITE_SCHEMA]}
    body = """    <section class="band band-beige">
      <div class="inner">
        <div class="v-kicker">স্বচ্ছ ৩-স্তরের প্রজেক্ট অ্যাট্রিবিউশন</div>
        <h2 class="v-h2">বাংলাদেশ MEP অভিজ্ঞতা, <span class="muted">আন্তর্জাতিক টিম রেকর্ড ও ৩ডি ডিজাইন।</span></h2>
        <div class="v-geo-answer-box" style="margin-bottom:32px;">
          <strong class="geo-kicker">স্বচ্ছতা নীতি</strong>
          <p style="margin:0; line-height:1.65;">
            আমরা প্রতিটি প্রজেক্ট রেফারেন্সকে তিনটি স্পষ্ট ভাগে উপস্থাপন করি: <strong>(১) বাংলাদেশে স্থানীয় MEP ও পাওয়ার প্ল্যান্ট কাজ</strong>, <strong>(২) আমাদের সিনিয়র ইঞ্জিনিয়ারিং টিমের আন্তর্জাতিক সোলার অভিজ্ঞতা (চীন ও লাওস)</strong>, এবং <strong>(৩) বাংলাদেশ প্রজেক্টের জন্য ৩ডি কনসেপ্ট ভিজ্যুয়ালাইজেশন</strong>।
          </p>
        </div>
        <div class="v-proj-grid">
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">বাংলাদেশ · লোকাল MEP</span>
              <img src="../assets/img/mep_barisal_substation.webp" alt="বরিশাল কয়লা বিদ্যুৎ কেন্দ্র, বাংলাদেশ — আউটডোর সাবস্টেশন ও ইলেকট্রিক্যাল কাজ" loading="lazy" width="1200" height="514" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>বরিশাল পাওয়ার প্ল্যান্ট সাবস্টেশন ও ডিস্ট্রিবিউশন</h3>
              <div class="v-proj-loc">বরিশাল, বাংলাদেশ · হেভি ইলেকট্রিক্যাল MEP</div>
              <p>বাংলাদেশের বরিশালে আউটডোর প্যাকেজ সাবস্টেশন ও ভারী ইন্ডাস্ট্রিয়াল ইলেকট্রিক্যাল ডিস্ট্রিবিউশন কাজ।</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">টিম ট্র্যাক রেকর্ড · ২.৯৯ MWp</span>
              <img src="../assets/img/proj_guangdong.webp" alt="ইঞ্জিনিয়ারিং টিমের আন্তর্জাতিক রেকর্ড — ২.৯৯ মেগাওয়াট ফ্যাক্টরি রুফটপ সোলার" loading="lazy" width="1200" height="800" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>ইন্ডাস্ট্রিয়াল ফ্যাক্টরি রুফটপ সোলার (২.৯৯ MWp)</h3>
              <div class="v-proj-loc">গুয়াংডং · সিনিয়র ইঞ্জিনিয়ারিং টিম রেফারেন্স</div>
              <p>ছাদ ছিদ্র না করে নন-পেনিট্রেটিং ক্ল্যাম্প দিয়ে নির্মিত মাল্টি-মেগাওয়াট ফ্যাক্টরি রুফটপ সোলার প্ল্যান্ট।</p>
            </div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img">
              <span class="v-proj-tag">৩ডি কনসেপ্ট ভিজ্যুয়ালাইজেশন</span>
              <img src="../assets/img/render_3d_gazipur_rmg_belt.webp" alt="৩ডি আর্কিটেকচারাল কনসেপ্ট ভিজ্যুয়ালাইজেশন — গাজীপুর ও সাভার গার্মেন্টস ফ্যাক্টরি সোলার" loading="lazy" width="1200" height="750" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>গাজীপুর ও সাভার গার্মেন্টস সোলার ৩ডি কনসেপ্ট</h3>
              <div class="v-proj-loc">৩ডি কনসেপ্ট রেন্ডার · প্রস্তাবনার নমুনা</div>
              <p>বাংলাদেশের গার্মেন্টস ফ্যাক্টরির টিনশেড ছাদে নিরাপদ রুফটপ সোলার লেআউটের ৩ডি ভিজ্যুয়ালাইজেশন।</p>
            </div>
          </article>
        </div>
      </div>
    </section>"""

    return render_shell(
        lang="bn",
        title="প্রজেক্ট ও ইঞ্জিনিয়ারিং রেকর্ড — ওয়েলকো বিডি (Wellco BD)",
        description="ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেডের বাংলাদেশ MEP কাজ, সিনিয়র ইঞ্জিনিয়ারিং টিমের আন্তর্জাতিক সোলার অভিজ্ঞতা এবং ৩ডি ডিজাইন।",
        canonical_path="bn/projects.html",
        en_path="projects.html",
        bn_path="bn/projects.html",
        schemas=[graph_schema, bc_schema],
        hero_kicker="প্রজেক্ট ও ইঞ্জিনিয়ারিং রেকর্ড · ওয়েলকো বিডি",
        hero_h1="প্রজেক্ট ও <span class=\"soft\">ইঞ্জিনিয়ারিং রেকর্ড।</span>",
        hero_lead="বাংলাদেশ লোকাল MEP, সিনিয়র ইঞ্জিনিয়ারিং টিমের আন্তর্জাতিক সোলার অভিজ্ঞতা এবং ৩ডি কনসেপ্টের স্বচ্ছ উপস্থাপনা।",
        breadcrumb_label="প্রজেক্ট ও রেকর্ড",
        body_html=body,
    )


def main() -> None:
    outputs = {
        "about.html": build_about_en(),
        "bn/about.html": build_about_bn(),
        "credentials.html": build_credentials_en(),
        "bn/credentials.html": build_credentials_bn(),
        "projects.html": build_projects_en(),
        "bn/projects.html": build_projects_bn(),
    }
    for rel, content in outputs.items():
        path = ROOT / rel
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {rel} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
