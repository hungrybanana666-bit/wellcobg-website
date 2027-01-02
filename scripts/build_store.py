#!/usr/bin/env python3
"""Generate 12 EN + Bangla SEO/GEO Product Pages and Google Merchant Center BD XML Feed
from data/products.json — genuine Product JSON-LD, full OG/Twitter metadata, localized Bangla specs,
quote-first honest CTAs, zero fabricated prices, zero CJK characters.
"""
from __future__ import annotations

import html
import json
import pathlib
import re
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "products.json"
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

SHORT_TITLES_EN = {
    "solar-road-lamp-20w": "20W IP66 Solar Road Lamp Specs & Quote — Wellco BD",
    "solar-street-lamp-50w": "50W Commercial Solar Street Lamp Specs — Wellco BD",
    "home-solar-kit-5kw": "5 kW Home Hybrid Solar System Bangladesh — Wellco BD",
    "home-solar-kit-10kw": "10 kW 3-Phase Solar System Bangladesh — Wellco BD",
    "tier1-solar-panel-620w": "Tier-1 620W–650W Bifacial Solar Panel — Wellco BD",
    "hybrid-inverter-lifepo4-5kw": "5 kW Hybrid Inverter & 5.12 kWh LiFePO4 — Wellco BD",
}

SHORT_TITLES_BN = {
    "solar-road-lamp-20w": "২০W IP66 সোলার রোড ও অ্যাড ল্যাম্প — ওয়েলকো বিডি",
    "solar-street-lamp-50w": "৫০W কমার্শিয়াল সোলার স্ট্রিট ল্যাম্প — ওয়েলকো বিডি",
    "home-solar-kit-5kw": "৫ kW হোম হাইব্রিড সোলার সিস্টেম — ওয়েলকো বিডি",
    "home-solar-kit-10kw": "১০ kW ৩-ফেজ সোলার সিস্টেম বাংলাদেশ — ওয়েলকো বিডি",
    "tier1-solar-panel-620w": "টিয়ার-১ ৬২০–৬৫০W বাইফেসিয়াল প্যানেল — ওয়েলকো বিডি",
    "hybrid-inverter-lifepo4-5kw": "৫ kW হাইব্রিড ইনভার্টার ও LiFePO4 ব্যাটারি — ওয়েলকো বিডি",
}


def build_schema(store: dict, p: dict, lang: str) -> str:
    is_bn = lang == "bn"
    url = f"{store['site_url']}/{'bn/' if is_bn else ''}products/{p['slug']}.html"
    name = p["name_bn"] if is_bn else p["name_en"]
    desc = p["geo_answer_bn"] if is_bn else p["geo_answer_en"]
    img = f"{store['site_url']}/{p['image']}"
    specs = p.get("specs_bn") if is_bn and p.get("specs_bn") else p["specs"]

    product_ld: dict = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": name,
        "sku": p["id"],
        "mpn": p["id"],
        "brand": {"@type": "Brand", "name": p["brand"]},
        "image": [img],
        "description": desc,
        "url": url,
        "additionalProperty": [
            {"@type": "PropertyValue", "name": k, "value": v}
            for k, v in specs
        ],
    }

    # Only emit Offer when a verified BDT price exists — never fabricate prices
    if p.get("price_bdt"):
        product_ld["offers"] = {
            "@type": "Offer",
            "url": url,
            "priceCurrency": "BDT",
            "price": f"{float(p['price_bdt']):.2f}",
            "priceValidUntil": "2027-12-31",
            "itemCondition": "https://schema.org/NewCondition",
            "availability": "https://schema.org/InStock" if p.get("availability") == "in_stock" else "https://schema.org/PreOrder",
            "seller": {"@id": f"{store['site_url']}/#organization"},
        }

    faqs = p["faqs_bn"] if is_bn else p["faqs_en"]
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faqs
        ],
    }
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "হোম" if is_bn else "Home", "item": f"{store['site_url']}/{'bn/' if is_bn else ''}"},
            {"@type": "ListItem", "position": 2, "name": "প্রোডাক্টস" if is_bn else "Products", "item": f"{store['site_url']}/{'bn/' if is_bn else ''}products.html"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url},
        ],
    }
    return (
        f'<script type="application/ld+json">{json.dumps(product_ld, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n'
        f'  <script type="application/ld+json">{json.dumps(bc_ld, ensure_ascii=False)}</script>'
    )


def render_page(store: dict, p: dict, lang: str) -> str:
    is_bn = lang == "bn"
    prefix = "../../" if is_bn else "../"
    en_url = f"{store['site_url']}/products/{p['slug']}.html"
    bn_url = f"{store['site_url']}/bn/products/{p['slug']}.html"
    canon = bn_url if is_bn else en_url
    alt_href = f"/products/{p['slug']}.html" if is_bn else f"/bn/products/{p['slug']}.html"
    home_href = "/bn/" if is_bn else "/"
    og_img = f"{store['site_url']}/{p['image']}"

    name = p["name_bn"] if is_bn else p["name_en"]
    short = p["short_bn"] if is_bn else p["short_en"]
    geo = p["geo_answer_bn"] if is_bn else p["geo_answer_en"]
    warranty = p["warranty_bn"] if is_bn else p["warranty_en"]
    delivery = p["delivery_bn"] if is_bn else p["delivery_en"]
    faqs = p["faqs_bn"] if is_bn else p["faqs_en"]
    specs = p.get("specs_bn") if is_bn and p.get("specs_bn") else p["specs"]
    page_title = (SHORT_TITLES_BN if is_bn else SHORT_TITLES_EN).get(p["slug"], f"{name} — Wellco BD")

    unit_bdt = p.get("deposit_bdt") if p["checkout_mode"] == "booking_deposit" else p.get("price_bdt")
    if p.get("price_bdt"):
        price_html = f"<div style='font-size:28px;font-weight:700;color:#0F4338;'>৳ {int(p['price_bdt']):,} <span style='font-size:14px;font-weight:500;color:#475569;'>BDT</span></div>"
    else:
        price_html = (
            "<div style='font-size:18px;font-weight:700;color:#0F4338;'>"
            + ("আনুষ্ঠানিক BDT কোটেশনের জন্য যোগাযোগ করুন" if is_bn else "Contact for Confirmed BDT Quotation")
            + "</div>"
        )

    is_booking = p["checkout_mode"] in ("booking_quote", "booking_deposit")
    cta_label = (
        ("সাইট সার্ভে ও কোটেশন তালিকায় যোগ করুন" if is_booking else "কোটেশন তালিকায় যোগ করুন")
        if is_bn
        else ("Request Booking Quotation" if is_booking else "Add to Quote Request")
    )
    wa_text = f"Hello Wellco BD, please share a confirmed BDT quotation for {p['name_en']} (SKU: {p['id']})."
    wa_url = f"https://wa.me/{store['whatsapp']}?text={html.escape(wa_text.replace(' ', '%20'))}"
    checkout_href = "/bn/checkout.html" if is_bn else "/checkout.html"

    spec_rows = "\n".join(
        f"<tr><th style='text-align:left;padding:10px 12px;border-bottom:1px solid #e2e8f0;width:38%;'>{html.escape(k)}</th>"
        f"<td style='padding:10px 12px;border-bottom:1px solid #e2e8f0;'>{html.escape(v)}</td></tr>"
        for k, v in specs
    )
    faq_blocks = "\n".join(
        f"<div style='padding:14px 0;border-bottom:1px solid #e2e8f0;'><h3 style='margin:0 0 6px;font-size:17px;'>{html.escape(q)}</h3><p style='margin:0;color:#334155;'>{html.escape(a)}</p></div>"
        for q, a in faqs
    )

    schemas = build_schema(store, p, lang)
    item_js = json.dumps(
        {
            "id": p["id"],
            "slug": p["slug"],
            "name": name,
            "unit_bdt": unit_bdt,
            "mode": p["checkout_mode"],
            "image": p["image"],
        },
        ensure_ascii=False,
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(page_title)}</title>
  <meta name="description" content="{html.escape(short[:158])}" />
  <link rel="canonical" href="{canon}" />
  <link rel="alternate" hreflang="en-BD" href="{en_url}" />
  <link rel="alternate" hreflang="bn-BD" href="{bn_url}" />
  <link rel="alternate" hreflang="x-default" href="{en_url}" />
  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <link rel="manifest" href="/site.webmanifest" />
  <meta property="og:type" content="product" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:title" content="{html.escape(page_title)}" />
  <meta property="og:description" content="{html.escape(short[:158])}" />
  <meta property="og:image" content="{og_img}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="800" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{html.escape(page_title)}" />
  <meta name="twitter:description" content="{html.escape(short[:158])}" />
  <meta name="twitter:image" content="{og_img}" />
  <link rel="stylesheet" href="{prefix}styles.css?v=20270102i" />
  <script defer src="{prefix}tracking.js?v=20270102j"></script>
  <script defer src="{prefix}cart.js?v=20270102j"></script>
  <script defer src="{prefix}app.js?v=20270102h"></script>
  {schemas}
</head>
<body>
  <header class="virya-header" id="virya-header">
    <a href="{home_href}" class="v-brand">
      <img src="{prefix}assets/logos/wellco_logo.png" alt="Wellco BD Electromechanical Co. Ltd." width="128" height="128" decoding="async" />
      <div><strong>WELLCO BD</strong></div>
    </a>
    <nav class="v-nav">
      <a href="{prefix}{'bn/industrial-solar-epc.html' if is_bn else 'industrial-solar-epc.html'}">{'সমাধানসমূহ' if is_bn else 'Solutions'}</a>
      <a href="{prefix}{'bn/products.html' if is_bn else 'products.html'}">{'প্রোডাক্টস' if is_bn else 'Products'}</a>
      <a href="{prefix}{'bn/projects.html' if is_bn else 'projects.html'}">{'প্রজেক্টস' if is_bn else 'Projects'}</a>
      <a href="{prefix}{'bn/about.html' if is_bn else 'about.html'}">{'আমাদের সম্পর্কে' if is_bn else 'About'}</a>
      <a href="{prefix}{'bn/credentials.html' if is_bn else 'credentials.html'}">{'নিবন্ধন ও তথ্য' if is_bn else 'Credentials'}</a>
      <a href="{prefix}{'bn/roi-calculator.html' if is_bn else 'roi-calculator.html'}">{'ROI ক্যালকুলেটর' if is_bn else 'ROI Calculator'}</a>
      <a href="{prefix}{'bn/contact.html' if is_bn else 'contact.html'}">{'যোগাযোগ' if is_bn else 'Contact'}</a>
    </nav>
    <div class="v-header-right">
      <a href="{alt_href}" hreflang="{'en-BD' if is_bn else 'bn-BD'}" class="v-lang">{'EN' if is_bn else 'বাংলা'}</a>
    </div>
  </header>

  <main>
    <section class="band band-white" style="padding-top:110px;">
      <div class="inner">
        <div class="v-breadcrumb" style="color:#475569;margin-bottom:18px;">
          <a href="{home_href}">{'হোম' if is_bn else 'Home'}</a> /
          <a href="{prefix}{'bn/products.html' if is_bn else 'products.html'}">{'প্রোডাক্টস' if is_bn else 'Products'}</a> / {html.escape(name)}
        </div>

        <div class="v-funnel-grid" style="align-items:start;">
          <div>
            <img src="{prefix}{p['image']}" alt="{html.escape(name)}" style="width:100%;border-radius:16px;object-fit:cover;box-shadow:0 12px 32px rgba(15,23,42,.12);" width="1200" height="800" />
            <div style="margin-top:14px;padding:14px 16px;background:#f8fafc;border-left:4px solid #0F4338;border-radius:8px;font-size:14px;line-height:1.65;">
              <strong>{'সংক্ষিপ্ত তথ্য (Quick Answer):' if is_bn else 'Quick Engineering Summary:'}</strong> {html.escape(geo)}
            </div>
          </div>

          <div class="v-quote-card">
            <div style="font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#0F4338;font-weight:700;">SKU: {p['id']} · {html.escape(p['brand'])}</div>
            <h1 style="margin:8px 0 12px;font-size:28px;line-height:1.25;">{html.escape(name)}</h1>
            <p style="color:#334155;line-height:1.6;">{html.escape(short)}</p>
            <div style="margin:16px 0;">{price_html}</div>
            <ul style="padding-left:18px;font-size:14px;color:#334155;line-height:1.7;margin:0 0 18px;">
              <li><strong>{'ওয়ারেন্টি' if is_bn else 'Warranty'}:</strong> {html.escape(warranty)}</li>
              <li><strong>{'ডেলিভারি' if is_bn else 'Delivery'}:</strong> {html.escape(delivery)}</li>
              <li><strong>{'পেমেন্ট' if is_bn else 'Payment'}:</strong> {'কর্পোরেট ব্যাংক ট্রান্সফার (BEFTN) · বিকাশ/নগদ · ক্যাশ অন ডেলিভারি (কোটেশন নিশ্চিতের পর)' if is_bn else 'BD Corporate Bank Transfer (BEFTN) · bKash/Nagad · COD (confirmed on quotation)'}</li>
            </ul>
            <div style="display:flex;flex-wrap:wrap;gap:10px;">
              <button type="button" class="v-btn v-btn-orange" id="btn-add-to-cart">{cta_label}</button>
              <a href="{wa_url}" target="_blank" rel="noopener" class="v-btn v-btn-green">WhatsApp {store['whatsapp_display']}</a>
            </div>
            <div id="cart-feedback" style="margin-top:10px;font-size:13px;color:#0F4338;font-weight:600;"></div>
          </div>
        </div>
      </div>
    </section>

    <section class="band band-beige">
      <div class="inner" style="max-width:920px;">
        <h2>{'টেকনিক্যাল স্পেসিফিকেশন' if is_bn else 'Technical Specifications'}</h2>
        <table style="width:100%;border-collapse:collapse;background:#fff;border-radius:12px;overflow:hidden;">
          <tbody>{spec_rows}</tbody>
        </table>

        <h2 style="margin-top:36px;">{'সাধারণ প্রশ্নাবলী (FAQ)' if is_bn else 'Frequently Asked Questions (Bangladesh)'}</h2>
        <div style="background:#fff;padding:12px 20px;border-radius:12px;">{faq_blocks}</div>
      </div>
    </section>
  </main>

  <footer class="virya-footer">
    <div style="max-width:1280px;margin:0 auto 14px;display:flex;justify-content:center;">
        <div class="v-social-row" aria-label="Wellco BD Social Media">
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
        </div>
    </div>
    <div class="vf-bottom">
      <span>© 2027 {store['brand_en']} (RJSC C-211045/2026 · BCCCI G1317)</span>
      <span><a href="{prefix}{'bn/privacy-policy.html' if is_bn else 'privacy-policy.html'}">{'গোপনীয়তা নীতি' if is_bn else 'Privacy'}</a> · <a href="{prefix}{'bn/terms.html' if is_bn else 'terms.html'}">{'শর্তাবলী' if is_bn else 'Terms'}</a> · <a href="{prefix}{'bn/delivery-return-policy.html' if is_bn else 'delivery-return-policy.html'}">{'ডেলিভারি ও রিফান্ড' if is_bn else 'Delivery & Refund'}</a></span>
    </div>
  </footer>

  <script>
    (function () {{
      const item = {item_js};
      document.getElementById('btn-add-to-cart').addEventListener('click', function () {{
        if (window.WellcoCart) {{
          window.WellcoCart.addItem(item);
          const fb = document.getElementById('cart-feedback');
          fb.innerHTML = {'"✓ কোটেশন তালিকায় যোগ হয়েছে! <a href=\\"' + checkout_href + '\\" style=\\"text-decoration:underline;\\">কোটেশন অনুরোধে যান &rarr;</a>"' if is_bn else '"✓ Added to quote request list! <a href=\\"' + checkout_href + '\\" style=\\"text-decoration:underline;\\">Review &amp; Request Quote &rarr;</a>"'};
        }}
      }});
      if (typeof window.wellcoTrack === 'function') {{
        window.wellcoTrack('view_item', {{ content_ids: [item.id], content_name: item.name, currency: 'BDT' }});
      }}
    }})();
  </script>
</body>
</html>
"""


def build_gmc_feed(store: dict, products: list[dict]) -> None:
    feed_dir = ROOT / "feed"
    feed_dir.mkdir(exist_ok=True)
    rss = ET.Element("rss", {"version": "2.0", "xmlns:g": "http://base.google.com/ns/1.0"})
    channel = ET.SubElement(rss, "channel")
    ET.SubElement(channel, "title").text = f"{store['brand_en']} — Bangladesh Solar Products (BDT)"
    ET.SubElement(channel, "link").text = store["site_url"]
    ET.SubElement(channel, "description").text = "Google Merchant Center Bangladesh Free Listings Feed (BDT)"

    emitted = 0
    for p in products:
        if not p.get("price_bdt"):
            continue
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "g:id").text = p["id"]
        ET.SubElement(item, "g:title").text = p["name_en"]
        ET.SubElement(item, "g:description").text = p["short_en"]
        ET.SubElement(item, "g:link").text = f"{store['site_url']}/products/{p['slug']}.html"
        ET.SubElement(item, "g:image_link").text = f"{store['site_url']}/{p['image']}"
        ET.SubElement(item, "g:availability").text = "in_stock" if p.get("availability") == "in_stock" else "preorder"
        ET.SubElement(item, "g:price").text = f"{float(p['price_bdt']):.2f} BDT"
        ET.SubElement(item, "g:brand").text = p["brand"]
        ET.SubElement(item, "g:condition").text = "new"
        ET.SubElement(item, "g:identifier_exists").text = "no"
        emitted += 1

    xml_str = ET.tostring(rss, encoding="unicode")
    if emitted == 0:
        xml_str = xml_str.replace(
            "<channel>",
            "<channel>\n  <!-- Populate verified price_bdt in data/products.json and re-run build_store.py to emit live BDT items for Google Merchant Center BD -->",
            1,
        )
    (feed_dir / "gmc-bd-products.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + xml_str, encoding="utf-8")
    print(f"GMC feed written ({emitted} priced items).")


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    store = data["store"]
    products = data["products"]
    (ROOT / "products").mkdir(exist_ok=True)
    (ROOT / "bn" / "products").mkdir(parents=True, exist_ok=True)

    for p in products:
        for lang in ("en", "bn"):
            out = (ROOT / "bn" / "products" / f"{p['slug']}.html") if lang == "bn" else (ROOT / "products" / f"{p['slug']}.html")
            html_doc = render_page(store, p, lang)
            assert not CJK_RE.search(html_doc), f"CJK detected in {out}"
            out.write_text(html_doc, encoding="utf-8")
            print(f"Generated: {out.relative_to(ROOT)}")

    build_gmc_feed(store, products)


if __name__ == "__main__":
    main()
