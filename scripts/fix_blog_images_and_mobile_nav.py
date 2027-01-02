#!/usr/bin/env python3
"""
Wellco BD (wellcobd.com) — Unique Blog Cover Images (22/22 Distinct) + SEO/GEO Meta Sync + Site-Wide Mobile Nav Cache-Bust
- Assigns 22 completely unique cover WebP images across all 22 EN + Bangla blog articles
- Syncs thumbnail <img> on blog.html, bn/blog.html, and bn/index.html
- Syncs lead <figure> <img>, og:image, og:image:width/height/alt, twitter:image, twitter:image:alt, and Article JSON-LD image in every article
- Ensures all 65 HTML pages load styles.css?v=20270102h and app.js?v=20270102h for the mobile hamburger menu
"""
from __future__ import annotations

import html
import json
import pathlib
import re
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "assets" / "img"
SITE = "https://wellcobd.com"

# 22/22 COMPLETELY UNIQUE COVER IMAGES (zero duplicates across EN + Bangla!)
BLOG_IMAGE_MAP: dict[str, tuple[str, str, str]] = {
    "blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html": (
        "mep_switchgear_room.webp",
        "Wellco BD Core Engineering Team — Industrial HT/LT MNS Switchgear Room & Overhead Busway for Bangladesh Factory Solar MEP",
        "Real Engineering Reference — Clean industrial HT/LT MNS switchgear room and overhead busway commissioned by Wellco BD Core Engineering Team.",
    ),
    "bn/blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html": (
        "mep_fire_pump_manifold.webp",
        "ওয়েলকো বিডি কোর টিম — বাংলাদেশের শিল্প কারখানার জন্য ফায়ার পাম্প রুম, হাইড্রেন্ট ম্যানিফোল্ড ও বিল্ডিং MEP",
        "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — গার্মেন্টস ও শিল্প কারখানার জন্য ইন্ডাস্ট্রিয়াল ফায়ার পাম্প ও হাইড্রেন্ট ম্যানিফোল্ড সিস্টেম।",
    ),
    "blog/best-solar-epc-company-bangladesh-buyers-guide-2027.html": (
        "render_3d_gazipur_rmg_belt.webp",
        "3D Architectural Visualization — Gazipur & Savar RMG Garment Factory Rooftop Solar EPC in Bangladesh (2027 Buyer's Guide)",
        "3D Architectural Visualization — Bankable megawatt RMG rooftop solar EPC across Gazipur, Savar, and Dhaka by Wellco BD × Solar Well.",
    ),
    "bn/blog/best-solar-company-bangladesh-guide-2027.html": (
        "mep_barisal_plant_wide.webp",
        "বরিশাল পাওয়ার প্ল্যান্ট, বাংলাদেশ — ওয়েলকো বিডি-এর ভারী ইন্ডাস্ট্রিয়াল পাওয়ার ও ইলেকট্রোমেকানিক্যাল অভিজ্ঞতা",
        "বরিশাল কয়লাভিত্তিক পাওয়ার প্ল্যান্ট, বাংলাদেশ — ওয়েলকো বিডি-এর ভারী ইন্ডাস্ট্রিয়াল MEP ও এনার্জি ইনফ্রাস্ট্রাকচার অভিজ্ঞতা।",
    ),
    "blog/5kw-10kw-solar-system-price-bangladesh-2027.html": (
        "blog_3d_home_hybrid_villa.webp",
        "3D Architectural Visualization — 5 kW & 10 kW Hybrid Solar System with LiFePO4 Battery on Dhaka Duplex Villa",
        "3D Architectural Visualization — Elevated 5 kW–10 kW hybrid solar pergola and LiFePO4 lithium battery system for Dhaka, Gazipur, and Chattogram homes.",
    ),
    "bn/blog/5kw-10kw-solar-system-price-bangladesh-2027.html": (
        "render_home_villa_solar.webp",
        "৩ডি ভিজ্যুয়ালাইজেশন — ঢাকা ও চট্টগ্রামের বাসাবাড়ি ও ফার্মহাউসের জন্য ৫ ও ১০ কিলোওয়াট হাইব্রিড সোলার সিস্টেম",
        "৩ডি আর্কিটেকচারাল ভিজ্যুয়ালাইজেশন — আধুনিক ডুপ্লেক্স বাড়ি ও ফার্মহাউসের ছাদে ৫ ও ১০ কিলোওয়াট হাইব্রিড সোলার প্যাকেজ।",
    ),
    "blog/bangladesh-fuel-diesel-hike-us-iran-war-solar-shield-2027.html": (
        "render_3d_dhaka_fuel_shield_solar.webp",
        "3D Architectural Visualization — Dhaka Elevated H-Beam Rooftop Solar Shielding Factories Against 2027 Diesel & Fuel Price Hikes",
        "3D Architectural Visualization — Elevated hot-dip galvanized H-beam rooftop solar canopy shielding Dhaka buildings from rising diesel and grid power costs.",
    ),
    "bn/blog/bangladesh-fuel-diesel-hike-us-iran-war-solar-shield-2027.html": (
        "render_3d_chattogram_coastal_epc.webp",
        "৩ডি ভিজ্যুয়ালাইজেশন — চট্টগ্রামের শিল্প কারখানায় জ্বালানি তেল ও ডিজেল সাশ্রয়ে উপকূলীয় রুফটপ সোলার সিস্টেম",
        "৩ডি আর্কিটেকচারাল ভিজ্যুয়ালাইজেশন — ঘূর্ণিঝড় ও লবণাক্ততা সহনশীল C5 কোস্টাল রুফটপ সোলার সিস্টেম যা ডিজেল ও বিদ্যুৎ খরচ কমায়।",
    ),
    "blog/hybrid-solar-vs-ips-generator-dhaka-bangladesh.html": (
        "mep_rooftop_solar_ref.webp",
        "Real Engineering Reference — Rooftop Monocrystalline Solar PV Array Replacing IPS & Diesel Generators in Dhaka",
        "Real Engineering Reference — High-efficiency rooftop solar PV array eliminating lead-acid IPS battery swaps and diesel fuel bills.",
    ),
    "bn/blog/hybrid-solar-vs-ips-generator-dhaka-bangladesh.html": (
        "mep_hvac_vrf_bank.webp",
        "ওয়েলকো বিডি কোর টিম — ঢাকা ও বাংলাদেশের বাসা-অফিসের এসি ও VRF কুলিং লোড চালাতে হাইব্রিড সোলার সিস্টেম",
        "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — দিনের বেলার এসি ও কমার্শিয়াল VRF কুলিং লোড সাশ্রয়ে সোলার পিভি সিস্টেম।",
    ),
    "blog/huawei-vs-growatt-vs-sungrow-inverter-bangladesh.html": (
        "team_huawei_inverter_frame.webp",
        "Real Engineering Reference — Huawei FusionSolar Smart String Inverters Mounted on Galvanized Steel Frame in Bangladesh",
        "Real Engineering Reference — Weatherproof galvanized rack mounting of Huawei smart string inverters with UV-protected DC/AC conduits.",
    ),
    "bn/blog/huawei-vs-growatt-vs-sungrow-inverter-bangladesh.html": (
        "mep_busbar_testing.webp",
        "ওয়েলকো বিডি কোর টিম — সোলার ইনভার্টার ও HT/LT প্যানেল কমিশনিংয়ের আগে কপার বাসবার টেস্টিং",
        "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — Huawei, Growatt ও Sungrow ইনভার্টার গ্রিড সংযোগের আগে কপার বাসবার ও প্রোটেকশন টেস্টিং।",
    ),
    "blog/bangladesh-bank-gtf-green-solar-loan-factories.html": (
        "render_rmg_factory_solar.webp",
        "3D Architectural Visualization — Bangladesh Export-Oriented RMG Factory Rooftop Solar Eligible for GTF & IDCOL Green Loans",
        "3D Architectural Visualization — Bankable Bangladesh RMG garment factory solar PV asset structured for Bangladesh Bank GTF and IDCOL green financing.",
    ),
    "bn/blog/bangladesh-bank-gtf-green-solar-loan-factories.html": (
        "team_canopy_array_wide.webp",
        "ওয়েলকো বিডি কোর টিম — বাংলাদেশ ব্যাংক GTF ও IDCOL গ্রিন লোনের উপযোগী এলিভেটেড ইন্ডাস্ট্রিয়াল সোলার ক্যানোপি",
        "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — ফ্যাক্টরির কংক্রিট ছাদে এলিভেটেড সোলার পিভি ক্যানোপি ও নিরাপদ O&M ওয়াকওয়ে।",
    ),
    "blog/industrial-rooftop-solar-cost-payback-bangladesh.html": (
        "blog_3d_rmg_rooftop_cost.webp",
        "3D Architectural Visualization — Multi-Span Bangladesh RMG Factory Rooftop Solar PV Cost & 2.6–3.8 Year Payback",
        "3D Architectural Visualization — Multi-span standing-seam RMG factory rooftop solar PV array with non-penetrating rails and O&M walkways.",
    ),
    "bn/blog/industrial-solar-cost-bangladesh.html": (
        "team_elevated_hbeam_canopy.webp",
        "ওয়েলকো বিডি কোর টিম — বাংলাদেশের গার্মেন্টস ও শিল্প কারখানার ছাদে H-Beam ইন্ডাস্ট্রিয়াল রুফটপ সোলার পিভি",
        "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — শিল্প কারখানার ছাদে মজবুত গ্যালভানাইজড H-Beam সোলার ক্যানোপি ও প্যানেল অ্যারে।",
    ),
    "blog/bangladesh-net-metering-sreda-guide.html": (
        "blog_3d_net_metering_sreda.webp",
        "3D Architectural Visualization — Bangladesh SREDA Net Metering Bi-Directional Smart Meter & Industrial Solar Inverter Room",
        "3D Architectural Visualization — Industrial solar electrical room equipped for SREDA Net Metering across DESCO, DPDC, BREB, and BPDB.",
    ),
    "bn/blog/net-metering-bangladesh-guide.html": (
        "team_gridtie_switchgear.webp",
        "ওয়েলকো বিডি কোর টিম — বাংলাদেশে SREDA নেট মিটারিং ও HT/LT গ্রিড-টাই সুইচগিয়ার রুম রেফারেন্স",
        "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — DESCO, DPDC, BREB ও BPDB নেট মিটারিংয়ের জন্য প্রস্তুত ইন্ডাস্ট্রিয়াল গ্রিড-টাই সুইচগিয়ার রুম।",
    ),
    "blog/home-farmhouse-hybrid-solar-price-bangladesh.html": (
        "team_industrial_roof_sunny.webp",
        "Real Engineering Reference — High-Efficiency Monocrystalline Rooftop Solar Array for Bangladesh Homes & Farmhouses",
        "Real Engineering Reference — Precision-aligned monocrystalline solar PV modules capturing maximum Bangladesh peak sun hours.",
    ),
    "bn/blog/home-hybrid-solar-price-bangladesh.html": (
        "team_rooftop_walkway_rows.webp",
        "ওয়েলকো বিডি কোর টিম — বাসা, ডুপ্লেক্স ও ফার্মহাউসের ছাদে পরিচ্ছন্ন রুফটপ সোলার প্যানেল সারি ও ওয়াকওয়ে",
        "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — নিরাপদ পরিষ্কার ও রক্ষণাবেক্ষণ ওয়াকওয়েসহ উচ্চ-দক্ষতার রুফটপ সোলার প্যানেল সারি।",
    ),
    "blog/commercial-solar-street-road-lamps-bangladesh.html": (
        "blog_3d_solar_street_ad_lamps.webp",
        "3D Architectural Visualization — Bangladesh Industrial Park & Housing Avenue Commercial IP66 Solar Street Lamps",
        "3D Architectural Visualization — Dusk boulevard view of IP66 All-in-One LiFePO4 commercial solar street and advertising lamps in Bangladesh.",
    ),
    "bn/blog/solar-street-light-price-bangladesh.html": (
        "solar_road_lamp_concept.webp",
        "২০W–১০০W কমার্শিয়াল IP66 LiFePO4 অল-ইন-ওয়ান সোলার স্ট্রিট ও রোড লাইট — ওয়েলকো বিডি বাংলাদেশ",
        "ডাই-কাস্ট অ্যালুমিনিয়াম IP66 ওয়াটারপ্রুফ ২০W–১০০W LiFePO4 কমার্শিয়াল সোলার স্ট্রিট ও অ্যাডভার্টাইজিং লাইট।",
    ),
}

# Verify 100% uniqueness
assert len(set(v[0] for v in BLOG_IMAGE_MAP.values())) == len(BLOG_IMAGE_MAP), "Duplicate cover image detected in map!"


def get_dims(img_name: str) -> tuple[int, int]:
    p = IMG_DIR / img_name
    assert p.exists(), f"Missing image {p}"
    im = Image.open(p)
    return im.width, im.height


def update_blog_article(rel_path: str, img_name: str, alt_text: str, caption_text: str) -> None:
    p = ROOT / rel_path
    txt = p.read_text(encoding="utf-8")
    w, h = get_dims(img_name)
    abs_img = f"{SITE}/assets/img/{img_name}"
    prefix = "../../" if rel_path.startswith("bn/") else "../"
    rel_img = f"{prefix}assets/img/{img_name}"
    alt_esc = html.escape(alt_text, quote=True)
    cap_esc = html.escape(caption_text, quote=False)

    # 1) og:image + og:image:width/height/alt + twitter:image + twitter:image:alt
    txt = re.sub(r'(<meta\s+property="og:image"\s+content=")[^"]+(")', rf'\g<1>{abs_img}\2', txt)
    txt = re.sub(r'(<meta\s+property="og:image:width"\s+content=")[^"]+(")', rf'\g<1>{w}\2', txt)
    txt = re.sub(r'(<meta\s+property="og:image:height"\s+content=")[^"]+(")', rf'\g<1>{h}\2', txt)
    txt = re.sub(r'(<meta\s+property="og:image:alt"\s+content=")[^"]+(")', rf'\g<1>{alt_esc}\2', txt)
    txt = re.sub(r'(<meta\s+name="twitter:image"\s+content=")[^"]+(")', rf'\g<1>{abs_img}\2', txt)
    txt = re.sub(r'(<meta\s+name="twitter:image:alt"\s+content=")[^"]+(")', rf'\g<1>{alt_esc}\2', txt)

    # 2) Article JSON-LD image array/string
    def patch_ld(m: re.Match) -> str:
        raw = m.group(1)
        try:
            obj = json.loads(raw)
        except Exception:
            return m.group(0)
        if isinstance(obj, dict) and obj.get("@type") == "Article":
            cur = obj.get("image")
            if isinstance(cur, list):
                rest = [x for x in cur if x != abs_img][:1]
                obj["image"] = [abs_img] + rest
            else:
                obj["image"] = [abs_img]
            return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'
        return m.group(0)

    txt = re.sub(r'<script type="application/ld\+json">(.*?)</script>', patch_ld, txt, flags=re.S)

    # 3) First <figure class="v-figure"> image, width, height, alt, and caption
    def patch_first_figure(m: re.Match) -> str:
        block = m.group(0)
        block = re.sub(r'src="[^"]*assets/img/[^"]+"', f'src="{rel_img}"', block, count=1)
        block = re.sub(r'alt="[^"]*"', f'alt="{alt_esc}"', block, count=1)
        block = re.sub(r'width="\d+"', f'width="{w}"', block, count=1)
        block = re.sub(r'height="\d+"', f'height="{h}"', block, count=1)
        block = re.sub(r'(<figcaption><span>).*?(</span>)', rf'\g<1>{cap_esc}\2', block, count=1, flags=re.S)
        return block

    txt = re.sub(r'<figure class="v-figure">.*?</figure>', patch_first_figure, txt, count=1, flags=re.S)
    p.write_text(txt, encoding="utf-8")


def update_hub_cards(hub_rel: str, href_prefix_to_rel) -> int:
    p = ROOT / hub_rel
    txt = p.read_text(encoding="utf-8")
    img_prefix = "../assets/img/" if hub_rel.startswith("bn/") else "assets/img/"
    updated = 0

    def repl_card(m: re.Match) -> str:
        nonlocal updated
        card = m.group(0)
        href = m.group(1)
        rel_key = href_prefix_to_rel(href)
        if rel_key not in BLOG_IMAGE_MAP:
            return card
        img_name, alt_text, _ = BLOG_IMAGE_MAP[rel_key]
        w, h = get_dims(img_name)
        alt_esc = html.escape(alt_text, quote=True)
        card = re.sub(r'src="[^"]*assets/img/[^"]+"', f'src="{img_prefix}{img_name}"', card, count=1)
        card = re.sub(r'alt="[^"]*"', f'alt="{alt_esc}"', card, count=1)
        card = re.sub(r'width="\d+"', f'width="{w}"', card, count=1)
        card = re.sub(r'height="\d+"', f'height="{h}"', card, count=1)
        updated += 1
        return card

    txt = re.sub(r'<a href="([^"]+)" class="v-blog-card"[^>]*>.*?</a>', repl_card, txt, flags=re.S)
    p.write_text(txt, encoding="utf-8")
    return updated


def ensure_mobile_nav_assets_sitewide() -> int:
    count = 0
    for f in sorted(ROOT.rglob("*.html")):
        if f.name == "google2be90dd5bd0a8693.html":
            continue
        rel = f.relative_to(ROOT).as_posix()
        depth = rel.count("/")
        prefix = "../" * depth
        txt = f.read_text(encoding="utf-8")
        orig = txt

        # Bump styles.css & app.js cache busters
        txt = re.sub(r'styles\.css(\?v=[a-zA-Z0-9_-]+)?', 'styles.css?v=20270102h', txt)
        txt = re.sub(r'app\.js(\?v=[a-zA-Z0-9_-]+)?', 'app.js?v=20270102h', txt)

        # Ensure app.js is loaded on EVERY page that has a .virya-header (e.g., product detail, checkout, delivery policy)
        if 'id="virya-header"' in txt and 'app.js' not in txt:
            txt = txt.replace('</body>', f'  <script defer src="{prefix}app.js?v=20270102h"></script>\n</body>')

        if txt != orig:
            f.write_text(txt, encoding="utf-8")
            count += 1

    # Also update build_store.py & build_seo_wave4.py so future builds keep ?v=20270102h and app.js
    bs = ROOT / "scripts" / "build_store.py"
    bst = bs.read_text(encoding="utf-8")
    bst = re.sub(r'styles\.css(\?v=[a-zA-Z0-9_-]+)?', 'styles.css?v=20270102h', bst)
    if "app.js" not in bst:
        bst = bst.replace('  <script defer src="{prefix}cart.js?v=20270102a"></script>', '  <script defer src="{prefix}cart.js?v=20270102a"></script>\n  <script defer src="{prefix}app.js?v=20270102h"></script>')
    bs.write_text(bst, encoding="utf-8")

    w4 = ROOT / "scripts" / "build_seo_wave4.py"
    w4t = w4.read_text(encoding="utf-8")
    w4t = re.sub(r'styles\.css(\?v=[a-zA-Z0-9_-]+)?', 'styles.css?v=20270102h', w4t)
    w4t = re.sub(r'app\.js(\?v=[a-zA-Z0-9_-]+)?', 'app.js?v=20270102h', w4t)
    w4.write_text(w4t, encoding="utf-8")
    return count


def main() -> None:
    for rel_path, (img_name, alt_text, cap_text) in BLOG_IMAGE_MAP.items():
        update_blog_article(rel_path, img_name, alt_text, cap_text)
    print(f"ARTICLES UPDATED: {len(BLOG_IMAGE_MAP)}/22 unique cover images + og:image/twitter:image/JSON-LD synced!")

    c_en = update_hub_cards("blog.html", lambda h: h)
    c_bn = update_hub_cards("bn/blog.html", lambda h: "bn/" + h if h.startswith("blog/") else h)
    c_bn_home = update_hub_cards("bn/index.html", lambda h: h.replace("../", "") if h.startswith("../bn/") else ("bn/" + h if h.startswith("blog/") else h))
    print(f"HUB CARDS UPDATED: blog.html={c_en}, bn/blog.html={c_bn}, bn/index.html={c_bn_home}")

    # Verify ZERO duplicate images on blog.html and bn/blog.html
    for hub in ("blog.html", "bn/blog.html"):
        t = (ROOT / hub).read_text(encoding="utf-8")
        imgs = re.findall(r'class="v-blog-thumb".*?src="([^"]+)"', t, re.S)
        assert len(imgs) == len(set(imgs)), f"Duplicate thumbnail still in {hub}: {len(imgs)} total vs {len(set(imgs))} unique!"
        print(f"UNIQUENESS VERIFIED {hub}: {len(imgs)}/{len(imgs)} 100% unique images!")

    n_nav = ensure_mobile_nav_assets_sitewide()
    print(f"MOBILE HAMBURGER ASSETS SYNCED across {n_nav} HTML pages!")


if __name__ == "__main__":
    main()
