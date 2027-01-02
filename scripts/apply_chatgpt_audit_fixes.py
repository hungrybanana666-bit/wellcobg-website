#!/usr/bin/env python3
"""
Apply comprehensive ChatGPT Plus (6.2 Sol High) multi-angle audit fixes across wellcobd.com:
- Reciprocal hreflang & language switchers on faq.html, privacy-policy.html, terms.html
- Privacy Policy honest disclosures + interactive analytics opt-out toggle
- Delivery & Return policy OG/Twitter metadata
- Blog hub CollectionPage/BreadcrumbList JSON-LD + RSS feed (/rss.xml & /feed.xml)
- Credentials Document Verification Register & Warranty Scope Clarification (EN + BN)
- Canonical internal homepage links (/ and /bn/)
- Cache-bust updated JS assets (?v=20270102j)
- Concise high-CTR <title> optimization (<= 68 chars) on core pages
"""
from __future__ import annotations

import html
import json
import pathlib
import re
from email.utils import formatdate

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://wellcobd.com"
VER = "20270102j"

SHORT_TITLES = {
    "index.html": "Wellco BD (WELLCOBD) | Solar EPC &amp; MEP Company Bangladesh",
    "about.html": "About Wellco BD — Corporate Identity, Leadership &amp; Dhaka Offices",
    "credentials.html": "Wellco BD Registration, Licences &amp; Credentials (RJSC · BCCCI)",
    "projects.html": "Projects &amp; Engineering Track Record — Wellco BD Bangladesh",
    "industrial-solar-epc.html": "Industrial Rooftop Solar EPC Bangladesh — Wellco BD",
    "building-mep-bess.html": "Industrial MEP, Switchgear &amp; BESS Bangladesh — Wellco BD",
    "home-farmhouse-solar.html": "Home &amp; Farmhouse Hybrid Solar Bangladesh (5–50 kW) — Wellco BD",
    "solar-street-lamps.html": "Commercial Solar Street &amp; Road Lamps Bangladesh — Wellco BD",
    "products.html": "Solar Panels, Inverters &amp; Road Lamps Catalog — Wellco BD",
    "roi-calculator.html": "Bangladesh Solar ROI &amp; Savings Calculator (2027) — Wellco BD",
    "blog.html": "Bangladesh Solar EPC &amp; MEP Engineering Blog — Wellco BD",
    "faq.html": "Bangladesh Solar EPC, Net Metering &amp; Warranty FAQ — Wellco BD",
    "contact.html": "Contact Wellco BD — Dhaka Solar EPC Desk (+880 1352-424213)",
    "delivery-return-policy.html": "Delivery, Return &amp; Refund Policy — Wellco BD Bangladesh",
    "solar-epc-gazipur-savar.html": "Gazipur, Savar &amp; Ashulia Industrial Solar EPC — Wellco BD",
    "solar-epc-chattogram.html": "Chattogram Industrial &amp; Coastal Solar EPC — Wellco BD",
    "solar-epc-dhaka-narayanganj.html": "Dhaka &amp; Narayanganj Rooftop Solar EPC — Wellco BD",
    "bn/about.html": "ওয়েলকো বিডি (Wellco BD) সম্পর্কে — নেতৃত্ব ও ঢাকা অফিস",
    "bn/credentials.html": "ওয়েলকো বিডি নিবন্ধন ও যাচাই (RJSC · BCCCI G1317)",
    "bn/projects.html": "প্রজেক্ট ও ইঞ্জিনিয়ারিং অভিজ্ঞতা — ওয়েলকো বিডি বাংলাদেশ",
    "bn/industrial-solar-epc.html": "বাংলাদেশে ইন্ডাস্ট্রিয়াল ও গার্মেন্টস সোলার EPC — ওয়েলকো বিডি",
    "bn/building-mep-bess.html": "বাংলাদেশে ইন্ডাস্ট্রিয়াল MEP, সুইচগিয়ার ও BESS — ওয়েলকো বিডি",
    "bn/home-farmhouse-solar.html": "বাসা ও ফার্মহাউস হাইব্রিড সোলার (৫–৫০ kW) — ওয়েলকো বিডি",
    "bn/solar-street-lamps.html": "সোলার স্ট্রিট ও অ্যাডভার্টাইজিং লাইট বাংলাদেশ — ওয়েলকো বিডি",
    "bn/products.html": "সোলার প্যানেল, ইনভার্টার ও রোড ল্যাম্প ক্যাটালগ — ওয়েলকো বিডি",
    "bn/roi-calculator.html": "বাংলাদেশ সোলার ROI ও বিল সাশ্রয় ক্যালকুলেটর — ওয়েলকো বিডি",
    "bn/blog.html": "বাংলাদেশ সোলার EPC ও ইঞ্জিনিয়ারিং ব্লগ — ওয়েলকো বিডি",
    "bn/contact.html": "ওয়েলকো বিডি যোগাযোগ ও ফ্রি সাইট সার্ভে (ঢাকা)",
    "bn/delivery-return-policy.html": "ডেলিভারি, রিটার্ন ও রিফান্ড নীতিমালা — ওয়েলকো বিডি",
    "bn/solar-epc-gazipur-savar.html": "গাজীপুর, সাভার ও আশুলিয়া ফ্যাক্টরি সোলার EPC — ওয়েলকো বিডি",
    "bn/solar-epc-chattogram.html": "চট্টগ্রাম ইন্ডাস্ট্রিয়াল ও ফার্মহাউস সোলার EPC — ওয়েলকো বিডি",
    "bn/solar-epc-dhaka-narayanganj.html": "ঢাকা ও নারায়ণগঞ্জ রুফটপ সোলার EPC — ওয়েলকো বিডি",
}


def patch_hreflang_and_switcher(rel: str, bn_rel: str) -> None:
    p = ROOT / rel
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    hl_block = (
        f'  <link rel="alternate" hreflang="en-BD" href="{SITE}/{rel}" />\n'
        f'  <link rel="alternate" hreflang="bn-BD" href="{SITE}/{bn_rel}" />\n'
        f'  <link rel="alternate" hreflang="x-default" href="{SITE}/{rel}" />'
    )
    if 'hreflang="bn-BD"' not in txt:
        txt = re.sub(
            r'(<link\s+rel="canonical"[^>]+/>)',
            r"\1\n" + hl_block,
            txt,
            count=1,
        )
    # Fix header language switcher pointing to bn/ or bn/index.html
    txt = re.sub(
        r'<a href="(?:\./|/)?bn/(?:index\.html)?"([^>]*class="v-lang"[^>]*)>',
        f'<a href="/{bn_rel}" hreflang="bn-BD"\\1>',
        txt,
    )
    p.write_text(txt, encoding="utf-8")


def patch_privacy_policy_en() -> None:
    p = ROOT / "privacy-policy.html"
    txt = p.read_text(encoding="utf-8")
    if "optout-toggle-btn" not in txt:
        optout_html = """
        <h2>Analytics, FormSubmit Relay &amp; Your Privacy Controls</h2>
        <ul>
          <li><strong>RFQ &amp; Quote Forms:</strong> Submissions are transmitted via HTTPS through <code>formsubmit.co</code> to our Dhaka inquiry desk (<code>solarwellbd@gmail.com</code>). Collected fields are limited to the details you enter (name, company, role, email, phone/WhatsApp, district, roof/load info, and notes).</li>
          <li><strong>WhatsApp Handoff:</strong> Clicking WhatsApp opens a pre-filled message to <code>+880 1352-424213</code> subject to Meta Platforms' WhatsApp privacy terms.</li>
          <li><strong>Analytics &amp; Pixels:</strong> We use Google Analytics 4 (<code>G-017CZB4P4Q</code>) and Meta Pixel (<code>1494747855446376</code>) to measure site performance. No payment card or banking credentials are collected on this website.</li>
          <li><strong>Retention &amp; Deletion:</strong> Inquiry records are retained up to 24 months for commercial follow-up or as required by Bangladesh contract law. Request access or deletion anytime via <code>solarwellbd@gmail.com</code>.</li>
        </ul>
        <div style="padding:16px;background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;margin:16px 0;">
          <strong>Browser Analytics &amp; Pixel Opt-Out:</strong>
          <p id="optout-status" style="margin:6px 0 12px;font-size:14px;color:#334155;"></p>
          <button type="button" id="optout-toggle-btn" class="v-btn v-btn-outline-dark v-btn-sm">Toggle Tracking Preference</button>
        </div>
        <script>
          (function(){
            function sync(){
              var out = window.wellcoIsTrackingOptedOut && window.wellcoIsTrackingOptedOut();
              var st = document.getElementById('optout-status');
              var btn = document.getElementById('optout-toggle-btn');
              if(st) st.textContent = out ? 'Current status: Analytics & Pixel tracking is DISABLED (Opted Out) in this browser.' : 'Current status: Analytics & Pixel tracking is active.';
              if(btn) btn.textContent = out ? 'Re-enable Analytics' : 'Opt Out of Tracking in This Browser';
            }
            document.addEventListener('DOMContentLoaded', function(){
              sync();
              var btn = document.getElementById('optout-toggle-btn');
              if(btn) btn.addEventListener('click', function(){
                var cur = window.wellcoIsTrackingOptedOut && window.wellcoIsTrackingOptedOut();
                if(window.wellcoSetTrackingOptOut) window.wellcoSetTrackingOptOut(!cur);
                sync();
              });
            });
          })();
        </script>
"""
        txt = txt.replace("</main>", optout_html + "\n  </main>", 1)
        p.write_text(txt, encoding="utf-8")


def patch_delivery_og(rel: str, is_bn: bool) -> None:
    p = ROOT / rel
    if not p.exists():
        return
    txt = p.read_text(encoding="utf-8")
    if 'property="og:url"' in txt:
        return
    url = f"{SITE}/{rel}"
    title = "ডেলিভারি, রিটার্ন ও রিফান্ড নীতিমালা — ওয়েলকো বিডি" if is_bn else "Delivery, Return &amp; Refund Policy — Wellco BD Bangladesh"
    desc = "বাংলাদেশে সোলার প্যানেল, ল্যাম্প ও হাইব্রিড কিট ডেলিভারি, রিটার্ন এবং ৭–১০ কর্মদিবসে রিফান্ড নীতিমালা।" if is_bn else "Bangladesh solar equipment delivery timelines, return conditions, and 7–10 working day refund policy by Wellco BD."
    og = (
        f'  <meta property="og:type" content="website" />\n'
        f'  <meta property="og:url" content="{url}" />\n'
        f'  <meta property="og:title" content="{title}" />\n'
        f'  <meta property="og:description" content="{desc}" />\n'
        f'  <meta property="og:image" content="{SITE}/assets/img/hero_poster.webp" />\n'
        f'  <meta name="twitter:card" content="summary_large_image" />\n'
        f'  <meta name="twitter:title" content="{title}" />\n'
        f'  <meta name="twitter:description" content="{desc}" />\n'
        f'  <meta name="twitter:image" content="{SITE}/assets/img/hero_poster.webp" />\n'
    )
    txt = txt.replace("</head>", og + "</head>", 1)
    p.write_text(txt, encoding="utf-8")


def patch_blog_hub_schema_and_rss() -> None:
    # Build RSS feed from all EN & BN blog articles
    blog_items = []
    for folder in ("blog", "bn/blog"):
        d = ROOT / folder
        if not d.exists():
            continue
        for f in sorted(d.glob("*.html")):
            rel = f.relative_to(ROOT).as_posix()
            txt = f.read_text(encoding="utf-8")
            mt = re.search(r"<title>(.*?)</title>", txt, re.S)
            md = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', txt)
            title = html.unescape(mt.group(1).strip()) if mt else rel
            desc = html.unescape(md.group(1).strip()) if md else title
            blog_items.append((f"{SITE}/{rel}", title, desc))

    rss_entries = "\n".join(
        f"    <item>\n"
        f"      <title>{html.escape(t)}</title>\n"
        f"      <link>{u}</link>\n"
        f"      <guid>{u}</guid>\n"
        f"      <description>{html.escape(d)}</description>\n"
        f"      <pubDate>{formatdate(usegmt=True)}</pubDate>\n"
        f"    </item>"
        for u, t, d in blog_items
    )
    rss_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        "    <title>Wellco BD — Bangladesh Solar EPC &amp; MEP Engineering Blog</title>\n"
        f"    <link>{SITE}/blog.html</link>\n"
        f'    <atom:link href="{SITE}/rss.xml" rel="self" type="application/rss+xml" />\n'
        "    <description>English and Bangla engineering guides on industrial rooftop solar EPC, SREDA net metering, BESS, and home hybrid solar in Bangladesh.</description>\n"
        "    <language>en-bd</language>\n"
        f"{rss_entries}\n"
        "  </channel>\n"
        "</rss>\n"
    )
    (ROOT / "rss.xml").write_text(rss_xml, encoding="utf-8")
    (ROOT / "feed.xml").write_text(rss_xml, encoding="utf-8")

    # Add CollectionPage + BreadcrumbList JSON-LD and RSS link to blog.html & bn/blog.html
    for rel, is_bn in (("blog.html", False), ("bn/blog.html", True)):
        p = ROOT / rel
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        if 'application/rss+xml' not in txt:
            txt = txt.replace(
                "</head>",
                f'  <link rel="alternate" type="application/rss+xml" title="Wellco BD Solar &amp; MEP Blog RSS" href="{SITE}/rss.xml" />\n</head>',
                1,
            )
        if 'application/ld+json' not in txt:
            ld = {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": "বাংলাদেশ সোলার EPC ও ইঞ্জিনিয়ারিং ব্লগ — ওয়েলকো বিডি" if is_bn else "Bangladesh Solar EPC & MEP Engineering Blog — Wellco BD",
                "url": f"{SITE}/{rel}",
                "publisher": {"@id": f"{SITE}/#organization"},
                "inLanguage": "bn-BD" if is_bn else "en-BD",
            }
            bc = {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "হোম" if is_bn else "Home", "item": f"{SITE}/{'bn/' if is_bn else ''}"},
                    {"@type": "ListItem", "position": 2, "name": "ব্লগ" if is_bn else "Blog", "item": f"{SITE}/{rel}"},
                ],
            }
            txt = txt.replace(
                "</head>",
                f'  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
                f'  <script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>\n</head>',
                1,
            )
        p.write_text(txt, encoding="utf-8")


def patch_credentials_register() -> None:
    en_table = """
    <section class="band band-white" id="verification-register">
      <div class="inner" style="max-width:1040px;">
        <h2>Corporate Document Verification Register &amp; Warranty Scope</h2>
        <p style="color:#475569;margin-bottom:16px;">Transparent register distinguishing independently verifiable public records from project-stage prequalification documents supplied during formal tender/RFQ review:</p>
        <div style="overflow-x:auto;">
          <table class="v-data-table">
            <thead><tr><th>Document / Credential</th><th>Issuing Authority</th><th>Reference / Status</th><th>Verification Method</th></tr></thead>
            <tbody>
              <tr><td><strong>Chamber Membership</strong></td><td>Bangladesh China Chamber of Commerce &amp; Industry (BCCCI)</td><td>Membership No. <strong>G1317</strong> (Active)</td><td>Public directory at <a href="https://bcccibd.org/" target="_blank" rel="noopener">bcccibd.org</a> (MD: Luo Zhiqiang · 888/1 Shewrapara, Mirpur)</td></tr>
              <tr><td><strong>Certificate of Incorporation</strong></td><td>RJSC, Bangladesh</td><td><strong>C-211045/2026</strong></td><td>RJSC entity check (<a href="https://docs.rjsc.gov.bd/" target="_blank" rel="noopener">docs.rjsc.gov.bd</a>) &amp; certified copy in Vendor Pack</td></tr>
              <tr><td><strong>Trade License, e-TIN &amp; VAT/BIN</strong></td><td>Dhaka City Corp. / NBR</td><td>Maintained for contracting</td><td>Current-year copies provided under NDA / RFQ prequalification</td></tr>
              <tr><td><strong>OCEI / SREDA Project Filings</strong></td><td>OCEI / SREDA / Utility</td><td>Per-project SLD &amp; NOC filings</td><td>Submitted per site with licensed electrical supervisor &amp; SREDA-listed equipment</td></tr>
              <tr><td><strong>Warranty Scope Clarification</strong></td><td>Wellco BD vs OEM</td><td>12-mo EPC Workmanship · 24-mo Waterproofing · OEM 5–10 yr Inverter / 25–30 yr Panel</td><td>OEM warranties are manufacturer-backed; 48-hr urgent diagnostic dispatch applies to Dhaka/Gazipur/Savar/Narayanganj/Chattogram per signed contract SLA.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
"""
    bn_table = """
    <section class="band band-white" id="verification-register">
      <div class="inner" style="max-width:1040px;">
        <h2>কর্পোরেট ডকুমেন্ট ভেরিফিকেশন রেজিস্টার ও ওয়ারেন্টি শর্ত</h2>
        <p style="color:#475569;margin-bottom:16px;">স্বচ্ছ যাচাইয়ের জন্য উন্মুক্ত সরকারি/চেম্বার তথ্য এবং আনুষ্ঠানিক RFQ/টেন্ডার পর্যায়ে প্রদেয় নথিপত্রের তালিকা:</p>
        <div style="overflow-x:auto;">
          <table class="v-data-table">
            <thead><tr><th>নথি / নিবন্ধন</th><th>ইস্যুকারী কর্তৃপক্ষ</th><th>রেফারেন্স / অবস্থা</th><th>যাচাই পদ্ধতি</th></tr></thead>
            <tbody>
              <tr><td><strong>চেম্বার সদস্যপদ</strong></td><td>বাংলাদেশ চায়না চেম্বার অব কমার্স (BCCCI)</td><td>সদস্য নম্বর <strong>G1317</strong> (সক্রিয়)</td><td><a href="https://bcccibd.org/" target="_blank" rel="noopener">bcccibd.org</a> ডিরেক্টরিতে যাচাইযোগ্য (MD: Luo Zhiqiang · মিরপুর শেওড়াপাড়া)</td></tr>
              <tr><td><strong>কোম্পানি নিবন্ধন</strong></td><td>RJSC, বাংলাদেশ</td><td><strong>C-211045/2026</strong></td><td><a href="https://docs.rjsc.gov.bd/" target="_blank" rel="noopener">docs.rjsc.gov.bd</a> ও ভেন্ডর প্রিকোয়ালিফিকেশন প্যাকে সনদ কপি</td></tr>
              <tr><td><strong>ট্রেড লাইসেন্স, e-TIN ও VAT/BIN</strong></td><td>সিটি কর্পোরেশন / NBR</td><td>সক্রিয় ও হালনাগাদ</td><td>আনুষ্ঠানিক RFQ ও ভেন্ডর তালিকাভুক্তির সময় কপি প্রদান করা হয়</td></tr>
              <tr><td><strong>ওয়ারেন্টি সীমা স্পষ্টীকরণ</strong></td><td>ওয়েলকো বিডি বনাম OEM</td><td>১২ মাস EPC ওয়ার্কম্যানশিপ · ২৪ মাস ওয়াটারপ্রুফিং · OEM প্যানেল ২৫–৩০ বছর</td><td>প্যানেল ও ইনভার্টার ওয়ারেন্টি নির্মাতা (OEM) কর্তৃক প্রদত্ত; ৪৮ ঘণ্টার জরুরি ডায়াগনস্টিক সাপোর্ট ঢাকা/গাজীপুর/চট্টগ্রাম করিডোরে চুক্তি অনুযায়ী প্রযোজ্য।</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
"""
    for rel, block in (("credentials.html", en_table), ("bn/credentials.html", bn_table)):
        p = ROOT / rel
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            if 'id="verification-register"' not in txt:
                txt = txt.replace("</main>", block + "\n  </main>", 1)
                p.write_text(txt, encoding="utf-8")


def normalize_all_html() -> None:
    html_files = sorted(p for p in ROOT.rglob("*.html") if p.name != "google2be90dd5bd0a8693.html")
    for f in html_files:
        rel = f.relative_to(ROOT).as_posix()
        is_bn = rel.startswith("bn/")
        txt = f.read_text(encoding="utf-8")
        orig = txt

        # 1. Tighten core <title> tags where mapped
        if rel in SHORT_TITLES:
            txt = re.sub(r"<title>.*?</title>", f"<title>{SHORT_TITLES[rel]}</title>", txt, count=1, flags=re.S)

        # 2. Normalize non-canonical internal homepage links (/ and /bn/)
        if is_bn:
            txt = txt.replace('href="index.html"', 'href="/bn/"')
            txt = txt.replace('href="../index.html"', 'href="/"')
            txt = txt.replace('href="../../index.html"', 'href="/"')
            txt = txt.replace('href="../bn/index.html"', 'href="/bn/"')
            txt = txt.replace('href="../../bn/index.html"', 'href="/bn/"')
            txt = txt.replace('href="/bn/index.html"', 'href="/bn/"')
            txt = txt.replace('href="/index.html"', 'href="/"')
        else:
            txt = txt.replace('href="index.html"', 'href="/"')
            txt = txt.replace('href="../index.html"', 'href="/"')
            txt = txt.replace('href="/index.html"', 'href="/"')
            txt = txt.replace('href="bn/index.html"', 'href="/bn/"')
            txt = txt.replace('href="../bn/index.html"', 'href="/bn/"')
            txt = txt.replace('href="/bn/index.html"', 'href="/bn/"')

        # 3. Bust JS cache versions for all updated scripts
        for script_name in ("tracking.js", "cart.js", "roi-engine.js", "quote-form.js", "subpage-3d.js", "ambient-audio.js"):
            txt = re.sub(
                rf'({re.escape(script_name)})(?:\?v=[0-9a-zA-Z]+)?',
                rf'\1?v={VER}',
                txt,
            )

        if txt != orig:
            f.write_text(txt, encoding="utf-8")


def main() -> None:
    patch_hreflang_and_switcher("faq.html", "bn/faq.html")
    patch_hreflang_and_switcher("privacy-policy.html", "bn/privacy-policy.html")
    patch_hreflang_and_switcher("terms.html", "bn/terms.html")
    patch_privacy_policy_en()
    patch_delivery_og("delivery-return-policy.html", False)
    patch_delivery_og("bn/delivery-return-policy.html", True)
    patch_blog_hub_schema_and_rss()
    patch_credentials_register()
    normalize_all_html()
    print("All ChatGPT audit code/settings fixes applied successfully.")


if __name__ == "__main__":
    main()
