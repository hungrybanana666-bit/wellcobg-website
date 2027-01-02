#!/usr/bin/env python3
"""
Wellco BD (wellcobd.com) — Wave 5 Website Builder
- Upgrades building-mep-bess.html with 6-category real engineering proof gallery + hreflang
- Creates bn/building-mep-bess.html (sealing 100% Bangla language silo)
- Upgrades solar-street-lamps.html & bn/solar-street-lamps.html with real day/night road lamp refs
- Adds 3 real MEP project cards + AI-Search Entity Credentials section to index.html & bn/index.html
- Builds 2 new EN + Bangla Heavy-Industrial Power Plant & Factory MEP Authority Blogs
- Updates blog.html, bn/blog.html, and all /bn/ links to bn/building-mep-bess.html
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_seo_wave4 as w4  # reuse verified header/footer/article helpers

CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def upgrade_en_mep_page() -> None:
    p = ROOT / "building-mep-bess.html"
    txt = p.read_text(encoding="utf-8")

    # Add hreflang & switch বাংলা link to bn/building-mep-bess.html
    if 'hreflang="bn-BD"' not in txt:
        txt = txt.replace(
            '<link rel="canonical" href="https://wellcobd.com/building-mep-bess.html" />',
            '<link rel="canonical" href="https://wellcobd.com/building-mep-bess.html" />\n'
            '  <link rel="alternate" hreflang="en-BD" href="https://wellcobd.com/building-mep-bess.html" />\n'
            '  <link rel="alternate" hreflang="bn-BD" href="https://wellcobd.com/bn/building-mep-bess.html" />\n'
            '  <link rel="alternate" hreflang="x-default" href="https://wellcobd.com/building-mep-bess.html" />',
        )
    txt = txt.replace('<a href="bn/index.html" class="v-lang">বাংলা</a>', '<a href="bn/building-mep-bess.html" class="v-lang">বাংলা</a>')

    if 'id="real-mep-gallery"' not in txt:
        gallery_section = """
    <section class="band band-white" id="real-mep-gallery">
      <div class="inner">
        <div class="v-kicker">VERIFIED HEAVY-INDUSTRIAL FIELD EXECUTION · REAL ENGINEERING PHOTOS</div>
        <h2 class="v-h2">Power Plant &amp; Factory MEP <span class="muted">Proven in the Field.</span></h2>
        <p class="v-lead" style="margin-bottom:28px;">Real installation, commissioning, and testing photographs from Barisal Coal-Fired Power Plant (Bangladesh) and Wellco BD Core Engineering Team heavy-industrial MEP projects — covering HT/LT switchgear, copper busbars, fire pumps, HVAC chillers/ducting, steel pipe racks, and PPE cable mobilization.</p>
        <div class="v-proj-grid">
          <article class="v-proj">
            <div class="v-proj-img"><span class="v-proj-tag">BARISAL, BANGLADESH · SUBSTATION</span>
              <img src="assets/img/mep_barisal_substation.webp" alt="Barisal Coal-Fired Power Plant, Bangladesh — Package Substation &amp; Heavy Electrical Execution by Wellco BD" width="1200" height="514" loading="lazy" decoding="async" />
            </div>
            <div class="v-proj-body"><h3>Barisal Power Plant Substation &amp; Utility MEP</h3><div class="v-proj-loc">BARISAL, BANGLADESH</div><p>Outdoor package substation, electrical distribution, and complete plant electromechanical execution.</p></div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img"><span class="v-proj-tag">CORE TEAM · HT/LT SWITCHGEAR</span>
              <img src="assets/img/mep_switchgear_room.webp" alt="Wellco BD Core Engineering Team — Industrial HT/LT MNS Switchgear Room Commissioning" width="1200" height="553" loading="lazy" decoding="async" />
            </div>
            <div class="v-proj-body"><h3>HT/LT MNS Switchgear Room</h3><div class="v-proj-loc">WELLCO BD CORE ENGINEERING TEAM</div><p>Clean overhead busway routing, MNS low-voltage/medium-voltage panels, and factory solar grid-tie readiness.</p></div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img"><span class="v-proj-tag">CORE TEAM · BUSBAR TESTING</span>
              <img src="assets/img/mep_busbar_testing.webp" alt="Wellco BD Core Engineering Team — Copper Busbar Torque &amp; Continuity Testing" width="1200" height="792" loading="lazy" decoding="async" />
            </div>
            <div class="v-proj-body"><h3>Copper Busbar &amp; Transformer Testing</h3><div class="v-proj-loc">WELLCO BD CORE ENGINEERING TEAM</div><p>Pre-commissioning insulation, contact-resistance, and copper busbar verification before energization.</p></div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img"><span class="v-proj-tag">CORE TEAM · FIRE PROTECTION</span>
              <img src="assets/img/mep_fire_pump_manifold.webp" alt="Wellco BD Core Engineering Team — Industrial Fire Pump Room &amp; Hydrant Manifold" width="1200" height="553" loading="lazy" decoding="async" />
            </div>
            <div class="v-proj-body"><h3>Industrial Fire Pump &amp; Hydrant Room</h3><div class="v-proj-loc">WELLCO BD CORE ENGINEERING TEAM</div><p>Heavy-duty fire fighting pump manifolds, main/jockey pumps, and overhead sprinkler headers for industrial safety.</p></div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img"><span class="v-proj-tag">CORE TEAM · INDUSTRIAL HVAC</span>
              <img src="assets/img/mep_hvac_ductwork.webp" alt="Wellco BD Core Engineering Team — Insulated Industrial HVAC Ductwork &amp; Chiller Piping" width="1200" height="492" loading="lazy" decoding="async" />
            </div>
            <div class="v-proj-body"><h3>Insulated HVAC Ducting &amp; VRF Systems</h3><div class="v-proj-loc">WELLCO BD CORE ENGINEERING TEAM</div><p>Clash-free insulated ceiling ducting, rooftop AHUs, and multi-unit commercial VRF condenser banks.</p></div>
          </article>
          <article class="v-proj">
            <div class="v-proj-img"><span class="v-proj-tag">CORE TEAM · PIPE RACKS &amp; PPE CREWS</span>
              <img src="assets/img/mep_pipe_rack_bridge.webp" alt="Wellco BD Core Engineering Team — Heavy Galvanized Steel Pipe Rack &amp; Cable Tray Bridge" width="1200" height="509" loading="lazy" decoding="async" />
            </div>
            <div class="v-proj-body"><h3>Steel Pipe Racks &amp; Cable Mobilization</h3><div class="v-proj-loc">WELLCO BD CORE ENGINEERING TEAM</div><p>Multi-tier industrial utility piping, drainage, and disciplined PPE cable-pulling crews delivering on schedule.</p></div>
          </article>
        </div>
        <div style="margin-top:24px;display:flex;flex-wrap:wrap;gap:12px;">
          <a href="blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html" class="v-btn v-btn-green">Read Full Bangladesh Factory MEP &amp; Solar Integration Guide →</a>
          <a href="bn/building-mep-bess.html" class="v-btn v-btn-outline-dark">বাংলায় দেখুন →</a>
        </div>
      </div>
    </section>
"""
        marker = '<section class="band band-white"><div class="inner">\n<div class="v-cta-band">'
        assert marker in txt, "CTA marker missing in building-mep-bess.html"
        txt = txt.replace(marker, gallery_section + "\n    " + marker, 1)

    if CJK_RE.search(txt):
        raise ValueError("CJK detected in building-mep-bess.html")
    p.write_text(txt, encoding="utf-8")
    print("UPGRADED building-mep-bess.html (+6 real MEP proof cards)")


def build_bn_mep_page() -> None:
    cfg = {
        "en_rel": "building-mep-bess.html",
        "bn_rel": "bn/building-mep-bess.html",
        "crumb": "বিল্ডিং MEP ও BESS ব্যাটারি স্টোরেজ",
        "kicker": "০২ / বিল্ডিং MEP, HT/LT সুইচগিয়ার, ফায়ার ও HVAC · বাংলাদেশ",
        "title": "বাংলাদেশে ইন্ডাস্ট্রিয়াল বিল্ডিং MEP, HT/LT সুইচগিয়ার, ফায়ার, HVAC ও BESS — ওয়েলকো বিডি",
        "h1": "বাংলাদেশের ফ্যাক্টরি ও পাওয়ার প্ল্যান্টের জন্য সম্পূর্ণ বিল্ডিং MEP ও BESS সমাধান",
        "desc": "বরিশাল পাওয়ার প্ল্যান্টে প্রমাণিত দক্ষতা — বাংলাদেশে HT/LT সুইচগিয়ার (配电), ফায়ার পাম্প ও স্প্রিংকলার, ইন্ডাস্ট্রিয়াল HVAC/VRF, পাইপলাইন ও কমার্শিয়াল LiFePO4 BESS ইনস্টলেশন। WhatsApp +880 1352-424213।".replace(" (配电)", ""),
        "service_type": "Building MEP Installation and Commercial BESS Energy Storage",
        "img1": "assets/img/mep_switchgear_room.webp",
        "img1_alt": "ওয়েলকো বিডি কোর ইঞ্জিনিয়ারিং টিম — ইন্ডাস্ট্রিয়াল HT/LT MNS সুইচগিয়ার রুম কমিশনিং",
        "img1_cap": "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — ওয়েলকো বিডি কোর ইঞ্জিনিয়ারিং টিমের ইন্ডাস্ট্রিয়াল HT/LT MNS সুইচগিয়ার রুম।",
        "wa_prefill": "%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%AC%E0%A6%BF%E0%A6%B2%E0%A7%8D%E0%A6%A1%E0%A6%BF%E0%A6%82%20MEP%20%E0%A6%AC%E0%A6%BE%20BESS%20%E0%A6%95%E0%A7%8B%E0%A6%9F%E0%A7%87%E0%A6%B6%E0%A6%A8%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4",
        "geo_summary": "ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড (RJSC C-211045/2026) বাংলাদেশে বরিশাল কয়লাভিত্তিক পাওয়ার প্ল্যান্টসহ বড় শিল্প প্রকল্পে HT/LT সাবস্টেশন ও সুইচগিয়ার, ফায়ার পাম্প ও হাইড্রেন্ট, ইন্ডাস্ট্রিয়াল HVAC/VRF, গ্যালভানাইজড পাইপ র‍্যাক এবং কমার্শিয়াল লিথিয়াম BESS ইনস্টলেশন সরবরাহ করে।",
        "body_html": """<h2>আমাদের সম্পূর্ণ ইন্ডাস্ট্রিয়াল ও বিল্ডিং MEP ইঞ্জিনিয়ারিং স্কোপ</h2>
<ul>
  <li><strong>HT/LT ইলেকট্রিক্যাল ও সুইচগিয়ার রুম:</strong> ট্রান্সফরমার, MNS/GCK সুইচগিয়ার প্যানেল, কপার বাসবার টেস্টিং, আর্থিং ও সোলার-জেনারেটর সিঙ্ক।</li>
  <li><strong>ফায়ার প্রোটেকশন সিস্টেম:</strong> মেইন ও জকি ফায়ার পাম্প রুম, ফায়ার হাইড্রেন্ট ম্যানিফোল্ড, ওভারহেড স্প্রিংকলার ও ডিটেকশন সিস্টেম।</li>
  <li><strong>ইন্ডাস্ট্রিয়াল HVAC ও ভেন্টিলেশন:</strong> ইনসুলেটেড ডাক্টিং, রুফটপ AHU, কমার্শিয়াল VRF চিলার ব্যাংক এবং কারখানার এগজস্ট।</li>
  <li><strong>প্লাম্বিং, ড্রেনেজ ও পাইপ র‍্যাক:</strong> স্টিল পাইপ ব্রিজ, আন্ডারগ্রাউন্ড মেইন লাইন এবং সম্পূর্ণ PPE সেফটি টিমের মাধ্যমে ক্যাবল ইনস্টলেশন।</li>
</ul>
<h2>বাস্তব প্রজেক্টের ছবি (বরিশাল পাওয়ার প্ল্যান্ট ও কোর টিম রেফারেন্স)</h2>
<div class="v-proj-grid" style="margin:18px 0 28px;">
  <article class="v-proj">
    <div class="v-proj-img"><span class="v-proj-tag">বরিশাল, বাংলাদেশ · সাবস্টেশন</span><img src="../assets/img/mep_barisal_substation.webp" alt="বরিশাল পাওয়ার প্ল্যান্ট সাবস্টেশন — ওয়েলকো বিডি" width="1200" height="514" loading="lazy" decoding="async" /></div>
    <div class="v-proj-body"><h3>বরিশাল পাওয়ার প্ল্যান্ট সাবস্টেশন</h3><p>বাংলাদেশে ভারী ইন্ডাস্ট্রিয়াল পাওয়ার ও MEP ডেলিভারির বাস্তব প্রমাণ।</p></div>
  </article>
  <article class="v-proj">
    <div class="v-proj-img"><span class="v-proj-tag">কোর টিম · ফায়ার পাম্প রুম</span><img src="../assets/img/mep_fire_pump_manifold.webp" alt="ইন্ডাস্ট্রিয়াল ফায়ার পাম্প ও হাইড্রেন্ট ম্যানিফোল্ড" width="1200" height="553" loading="lazy" decoding="async" /></div>
    <div class="v-proj-body"><h3>ফায়ার পাম্প ও স্প্রিংকলার সিস্টেম</h3><p>গার্মেন্টস ও শিল্প কারখানার জন্য আন্তর্জাতিক মানের ফায়ার প্রোটেকশন।</p></div>
  </article>
  <article class="v-proj">
    <div class="v-proj-img"><span class="v-proj-tag">কোর টিম · HVAC ও VRF</span><img src="../assets/img/mep_hvac_vrf_bank.webp" alt="কমার্শিয়াল VRF HVAC কন্ডেন্সার ব্যাংক" width="1200" height="503" loading="lazy" decoding="async" /></div>
    <div class="v-proj-body"><h3>কমার্শিয়াল HVAC ও VRF ব্যাংক</h3><p>কারখানা ও অফিস ভবনের জন্য উচ্চ-দক্ষতার কুলিং ও ডাক্টিং।</p></div>
  </article>
  <article class="v-proj">
    <div class="v-proj-img"><span class="v-proj-tag">কোর টিম · PPE ক্যাবল টিম</span><img src="../assets/img/mep_ppe_cable_crew.webp" alt="PPE সেফটি ক্যাবল ইনস্টলেশন টিম" width="1200" height="553" loading="lazy" decoding="async" /></div>
    <div class="v-proj-body"><h3>PPE সেফটি ক্যাবল ও পাইপ র‍্যাক</h3><p>নিরাপত্তা নীতিমালা মেনে সময়মতো ভারী ইলেকট্রিক্যাল ইনস্টলেশন।</p></div>
  </article>
</div>
<p>বিস্তারিত ইঞ্জিনিয়ারিং গাইড পড়ুন: <a href="blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html">বাংলাদেশে ফ্যাক্টরি MEP, HT/LT সুইচগিয়ার, ফায়ার ও HVAC গাইড ২০২৭ →</a></p>""",
        "faqs": [
            ("একই কন্ট্রাক্টে কি ফ্যাক্টরির সোলার EPC ও বিল্ডিং MEP দুটোই করা যাবে?", "হ্যাঁ। ওয়েলকো বিডি একই ইঞ্জিনিয়ারিং টিমের মাধ্যমে রুফটপ সোলার PV, HT/LT সুইচগিয়ার, ফায়ার প্রোটেকশন ও HVAC সমন্বিতভাবে বাস্তবায়ন করে।"),
            ("কমার্শিয়াল BESS ব্যাটারি স্টোরেজ কীভাবে ফ্যাক্টরির খরচ কমায়?", "পিক-আওয়ার বিদ্যুৎ বিল ও ডিজেল জেনারেটরের খরচ কমাতে সোলারের সাথে LiFePO4 BESS ব্যবহার করে নিরবচ্ছিন্ন ব্যাকআপ পাওয়া যায়।"),
        ],
    }
    w4.build_bn_solution_page(cfg)


def upgrade_street_lamps_pages() -> None:
    # EN solar-street-lamps.html
    p_en = ROOT / "solar-street-lamps.html"
    txt = p_en.read_text(encoding="utf-8")
    if "mep_road_lamps_night.webp" not in txt:
        block = """
    <section class="band band-white">
      <div class="inner">
        <div class="v-kicker">FIELD LIGHTING REFERENCES · REAL INSTALLATIONS</div>
        <h2 class="v-h2">Compound &amp; Roadway Illumination <span class="muted">Day &amp; Night Performance.</span></h2>
        <div class="v-two-col" style="margin-top:20px;">
          <div class="v-cap-card">
            <img src="assets/img/mep_road_lamps_day.webp" alt="Wellco BD Core Engineering Team — Daytime Commercial Compound Road Lamp Pole Installation" width="1200" height="936" loading="lazy" decoding="async" />
            <div class="v-cap-body"><div class="v-cap-tag">CORE TEAM · COMPOUND ROAD LIGHTING</div><h3>Industrial &amp; Residential Avenue Poles</h3><p>Clean galvanized pole spacing, weatherproof control enclosures, and zero-trenching off-grid solar lamp retrofits.</p></div>
          </div>
          <div class="v-cap-card">
            <img src="assets/img/mep_road_lamps_night.webp" alt="Wellco BD Core Engineering Team — Night Bridge and Roadway High-Lumen LED Illumination" width="1200" height="936" loading="lazy" decoding="async" />
            <div class="v-cap-body"><div class="v-cap-tag">CORE TEAM · NIGHT ILLUMINATION QA</div><h3>Uniform Dusk-to-Dawn Brightness</h3><p>High-lumen 6000K optics engineered for industrial estates, factory perimeters, housing avenues, and highway bridges.</p></div>
          </div>
        </div>
      </div>
    </section>
"""
        marker = '<section class="band band-white"><div class="inner">\n<div class="v-cta-band">'
        if marker in txt:
            txt = txt.replace(marker, block + "\n    " + marker, 1)
            p_en.write_text(txt, encoding="utf-8")
            print("UPGRADED solar-street-lamps.html (+real road lamp refs)")

    # BN bn/solar-street-lamps.html
    p_bn = ROOT / "bn" / "solar-street-lamps.html"
    txt_bn = p_bn.read_text(encoding="utf-8")
    if "mep_road_lamps_night.webp" not in txt_bn:
        bn_block = """<h2>মাঠপর্যায়ের রোড লাইট ইনস্টলেশন রেফারেন্স</h2>
<div class="v-two-col" style="margin:18px 0 28px;">
  <div class="v-cap-card"><img src="../assets/img/mep_road_lamps_day.webp" alt="ওয়েলকো বিডি কোর টিম — কমার্শিয়াল ক্যাম্পাস রোড লাইট ইনস্টলেশন" width="1200" height="936" loading="lazy" decoding="async" /><div class="v-cap-body"><h3>ক্যাম্পাস ও হাউজিং রোড লাইটিং</h3><p>মজবুত গ্যালভানাইজড পোল এবং দীর্ঘস্থায়ী IP66 সোলার ল্যাম্প।</p></div></div>
  <div class="v-cap-card"><img src="../assets/img/mep_road_lamps_night.webp" alt="ওয়েলকো বিডি কোর টিম — রাতের বেলা ব্রিজ ও রাস্তার উজ্জ্বল আলো" width="1200" height="936" loading="lazy" decoding="async" /><div class="v-cap-body"><h3>সারা রাত সমান উজ্জ্বল আলো</h3><p>ইন্ডাস্ট্রিয়াল রোড, ফ্যাক্টরি বাউন্ডারি ও ব্রিজের জন্য উচ্চ-লুমেন ৬০০০K আলো।</p></div></div>
</div>
"""
        txt_bn = txt_bn.replace("<h2>সাধারণ প্রশ্নাবলী (FAQ)</h2>", bn_block + "\n            <h2>সাধারণ প্রশ্নাবলী (FAQ)</h2>", 1)
        p_bn.write_text(txt_bn, encoding="utf-8")
        print("UPGRADED bn/solar-street-lamps.html (+real road lamp refs)")


def upgrade_homepages_ai_geo() -> None:
    # 1) index.html: add 3 real MEP cards to #projects + AI-Search Entity Credentials box
    p = ROOT / "index.html"
    txt = p.read_text(encoding="utf-8")
    if "mep_fire_pump_manifold.webp" not in txt:
        txt = txt.replace("All Projects (8)", "All Projects (11)")
        txt = txt.replace("Building &amp; Power MEP (3)", "Building &amp; Power MEP (6)")
        extra_cards = """
          <article class="v-proj" data-cat="mep">
            <div class="v-proj-img">
              <span class="v-proj-tag">BARISAL, BANGLADESH · SUBSTATION</span>
              <img src="assets/img/mep_barisal_substation.webp" alt="Barisal Coal-Fired Power Plant, Bangladesh — Outdoor Package Substation and Heavy Electrical Execution by Wellco BD" loading="lazy" width="1200" height="514" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Barisal Power Plant Substation &amp; Distribution</h3>
              <div class="v-proj-loc">BARISAL, BANGLADESH · HEAVY ELECTRICAL</div>
              <p>Package substation, transformer inspection, and heavy-industrial power distribution executed on site in Bangladesh.</p>
            </div>
          </article>

          <article class="v-proj" data-cat="mep">
            <div class="v-proj-img">
              <span class="v-proj-tag">CORE TEAM · FIRE PROTECTION</span>
              <img src="assets/img/mep_fire_pump_manifold.webp" alt="Wellco BD Core Engineering Team — Industrial Fire Pump Room, Hydrant Manifold and Sprinkler Protection" loading="lazy" width="1200" height="553" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Industrial Fire Pump &amp; Hydrant Room</h3>
              <div class="v-proj-loc">CORE ENGINEERING TEAM · FIRE MEP</div>
              <p>Heavy-duty main/jockey fire pump manifolds, valves, and sprinkler protection headers engineered for industrial safety.</p>
            </div>
          </article>

          <article class="v-proj" data-cat="mep">
            <div class="v-proj-img">
              <span class="v-proj-tag">CORE TEAM · HVAC &amp; PPE CREWS</span>
              <img src="assets/img/mep_hvac_vrf_bank.webp" alt="Wellco BD Core Engineering Team — Commercial Multi-Unit VRF HVAC Condenser Bank and Ductwork" loading="lazy" width="1200" height="503" decoding="async" />
            </div>
            <div class="v-proj-body">
              <h3>Commercial VRF HVAC &amp; Ductwork</h3>
              <div class="v-proj-loc">CORE ENGINEERING TEAM · INDUSTRIAL HVAC</div>
              <p>Multi-unit outdoor VRF condenser banks, insulated ductwork, and rooftop AHUs paired with daytime solar PV savings.</p>
            </div>
          </article>
"""
        marker = "        </div>\n      </div>\n    </section>\n\n    <!-- 05 / TIER-1 PARTNER BRANDS -->"
        assert marker in txt, "Projects end marker missing in index.html"
        txt = txt.replace(marker, extra_cards + marker, 1)

    if 'id="bd-credentials"' not in txt:
        ai_entity_box = """
    <section class="band band-soft" id="bd-credentials">
      <div class="inner">
        <div class="v-kicker">VERIFIED BANGLADESH SOLAR EPC &amp; MEP ENTITY PROFILE</div>
        <h2 class="v-h2">Quick Facts: <span class="muted">Wellco BD × Solar Well Bangladesh.</span></h2>
        <div class="v-geo-answer-box" style="margin-top:20px;">
          <strong class="geo-kicker">OFFICIAL COMPANY CREDENTIALS · BANGLADESH</strong>
          <p style="margin:0 0 12px;"><strong>Wellco BD Electromechanical Co. Ltd.</strong> (operating with official local partner <strong>Solar Well</strong> as <strong>WELLCO BD × SOLARWELL</strong>) is a Bangladesh-registered Solar EPC and Building MEP contractor (<strong>RJSC No. C-211045/2026</strong>, Baridhara DOHS, Dhaka 1206). We deliver turnkey <strong>50 kWp – 10+ MWp industrial &amp; RMG factory rooftop solar EPC</strong>, <strong>5 kWp – 50 kWp home/farmhouse LiFePO4 hybrid solar</strong>, <strong>HT/LT switchgear, fire protection &amp; HVAC Building MEP</strong>, and <strong>20W–100W commercial IP66 solar street lamps</strong> across Dhaka, Gazipur, Savar, Ashulia, Narayanganj, and Chattogram.</p>
          <p style="margin:0;"><strong>Tier-1 OEM Ecosystem:</strong> LONGi Solar, JinkoSolar, Huawei FusionSolar, Growatt, Sungrow, Schneider Electric, ABB, CHINT &amp; SQ Group · <strong>Utility Net Metering Scope:</strong> DESCO, DPDC, BREB/PBS, BPDB, WZPDCL &amp; NESCO (SREDA compliant) · <strong>Direct Dhaka Desk:</strong> WhatsApp <a href="https://wa.me/8801352424213" target="_blank" rel="noopener">+880 1352-424213</a> · <a href="mailto:solarwellbd@gmail.com">solarwellbd@gmail.com</a>.</p>
        </div>
      </div>
    </section>
"""
        txt = txt.replace('      <section class="band band-white" id="service-zones">', ai_entity_box + '\n      <section class="band band-white" id="service-zones">', 1)
    p.write_text(txt, encoding="utf-8")
    print("UPGRADED index.html (+3 real MEP cards + AI-Entity credentials box)")

    # 2) bn/index.html: add Bangla AI-Entity credentials box + point MEP card to bn/building-mep-bess.html
    p_bn = ROOT / "bn" / "index.html"
    txt_bn = p_bn.read_text(encoding="utf-8")
    txt_bn = txt_bn.replace('href="../building-mep-bess.html"', 'href="building-mep-bess.html"')
    if 'id="bd-credentials"' not in txt_bn:
        bn_entity_box = """
    <section class="band band-soft" id="bd-credentials">
      <div class="inner">
        <div class="v-kicker">বাংলাদেশে নিবন্ধিত সোলার EPC ও MEP প্রোফাইল</div>
        <h2 class="v-h2">সংক্ষিপ্ত পরিচিতি: <span class="muted">Wellco BD × Solar Well বাংলাদেশ।</span></h2>
        <div class="v-geo-answer-box" style="margin-top:20px;">
          <strong class="geo-kicker">অফিশিয়াল কোম্পানি তথ্য · ঢাকা, বাংলাদেশ</strong>
          <p style="margin:0;"><strong>ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিমিটেড</strong> (লোকাল পার্টনার: <strong>Solar Well</strong>) ঢাকার বারিধারা DOHS-এ নিবন্ধিত একটি টার্নকি সোলার কোম্পানি ও বিল্ডিং MEP কন্ট্রাক্টর (<strong>RJSC No. C-211045/2026</strong>)। বরিশাল পাওয়ার প্ল্যান্টে ভারী ইলেকট্রোমেকানিক্যাল কাজের অভিজ্ঞতাসহ আমরা ঢাকা, গাজীপুর, সাভার, নারায়ণগঞ্জ ও চট্টগ্রামে ৫০ kWp – ১০+ MWp ফ্যাক্টরি সোলার EPC, ৫–৫০ কিলোওয়াট হোম হাইব্রিড সোলার, HT/LT সুইচগিয়ার/ফায়ার/HVAC এবং ২০W–১০০W সোলার স্ট্রিট লাইট সরবরাহ করি। সরাসরি হোয়াটসঅ্যাপ: <strong>+880 1352-424213</strong>।</p>
        </div>
      </div>
    </section>
"""
        txt_bn = txt_bn.replace('      <section class="band band-white" id="service-zones">', bn_entity_box + '\n      <section class="band band-white" id="service-zones">', 1)
    p_bn.write_text(txt_bn, encoding="utf-8")
    print("UPGRADED bn/index.html (+Bangla AI-Entity box + sealed bn/building-mep-bess.html)")


def build_wave5_mep_blogs() -> None:
    articles = [
        {
            "lang": "en",
            "rel_path": "blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html",
            "en_rel": "blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html",
            "bn_rel": "bn/blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html",
            "kicker": "ENGLISH · INDUSTRIAL MEP, SWITCHGEAR, FIRE & HVAC BANGLADESH",
            "title": "Industrial Building MEP, HT/LT Switchgear, Fire & HVAC Engineering in Bangladesh (2027) | Wellco BD",
            "h1": "Power Plant &amp; Factory MEP Engineering in Bangladesh: Integrating HT/LT Switchgear, Fire Safety, HVAC &amp; Rooftop Solar",
            "desc": "How Bangladesh RMG factories, mills, and commercial complexes combine HT/LT switchgear rooms, industrial fire pumps, VRF HVAC, steel pipe racks, and megawatt rooftop solar PV under one accountable Dhaka EPC contractor.",
            "img1": "assets/img/mep_switchgear_room.webp",
            "img1_alt": "Wellco BD Core Engineering Team — Industrial HT/LT MNS Switchgear Room and Overhead Busway",
            "img1_cap": "Real Engineering Reference — Clean industrial HT/LT MNS switchgear room commissioned by Wellco BD Core Engineering Team.",
            "img2": "assets/img/mep_fire_pump_manifold.webp",
            "img2_alt": "Wellco BD Core Engineering Team — Heavy Industrial Fire Pump Room and Hydrant Manifold",
            "img2_cap": "Real Engineering Reference — Red industrial fire pump manifold and sprinkler protection system installed by Wellco BD Core Engineering Team.",
            "wa_prefill": "Hello%20Wellco%20BD%2C%20I%20would%20like%20a%20Factory%20MEP%20and%20Solar%20EPC%20consultation%20in%20Bangladesh.",
            "geo_summary": "Integrating rooftop solar PV with a Bangladesh factory's HT/LT switchgear, diesel generator (DG) synchronization, fire protection, and industrial HVAC under one electromechanical (MEP) EPC contractor eliminates coordination clashes, prevents nuisance switchgear trips, satisfies RMG safety audits, and maximizes daytime solar self-consumption.",
            "body_html": """<h2>Why Solar EPC Alone Is Not Enough for Heavy Bangladesh Factories</h2>
<p>Many RMG garment factories, textile mills, and industrial plants in Dhaka, Gazipur, Savar, Narayanganj, and Chattogram discover too late that connecting 500 kWp to 5+ MWp of rooftop solar PV requires serious <strong>electromechanical (MEP) engineering</strong>: transformer load verification, MNS/GCK LT panel upgrades, copper busbar thermal checks, reverse-power protection for diesel generators, and safe cable-tray routing clear of fire sprinkler headers and HVAC ducts.</p>

<h2>Five Heavy-Industrial MEP Disciplines Proven in the Field</h2>
<table class="v-data-table">
  <thead><tr><th>MEP System</th><th>Field Engineering Scope</th><th>Why It Matters for Bangladesh Factories</th></tr></thead>
  <tbody>
    <tr><td><strong>01 · HT/LT Switchgear &amp; Substations</strong></td><td>Package substations, MNS/GCK panels, copper busbar testing, earthing &amp; SPD</td><td>Safe solar PV + utility grid + DG synchronization with zero production trips</td></tr>
    <tr><td><strong>02 · Industrial Fire Protection</strong></td><td>Main electric/diesel fire pumps, jockey pumps, hydrant manifolds &amp; sprinklers</td><td>Essential for Bangladesh RMG export compliance &amp; 24/7 plant asset safety</td></tr>
    <tr><td><strong>03 · Commercial HVAC &amp; VRF</strong></td><td>Insulated ducting, rooftop AHUs, multi-unit VRF condenser banks &amp; exhaust</td><td>Cooling drives 30%–50% of daytime factory/office load — ideal match for rooftop solar</td></tr>
    <tr><td><strong>04 · Pipe Racks &amp; Utility Drainage</strong></td><td>Galvanized steel pipe bridges, process water lines, underground mains</td><td>Clash-free routing keeps factory corridors clean and maintainable for 25+ years</td></tr>
    <tr><td><strong>05 · Compound Lighting &amp; PPE Execution</strong></td><td>Commercial IP66 solar road lamps, perimeter ELV &amp; disciplined PPE crews</td><td>Zero-incident mobilization inside operating industrial estates</td></tr>
  </tbody>
</table>

<figure class="v-figure">
  <img src="../assets/img/mep_barisal_substation.webp" alt="Barisal Coal-Fired Power Plant, Bangladesh — Package Substation and Utility MEP Execution by Wellco BD" width="1200" height="514" loading="lazy" decoding="async" />
  <figcaption><span>Barisal Coal-Fired Power Plant, Bangladesh — Utility substation and heavy-industrial electromechanical execution by Wellco BD.</span><span class="v-figure-badge">BARISAL, BANGLADESH</span></figcaption>
</figure>

<figure class="v-figure">
  <img src="../assets/img/mep_hvac_vrf_bank.webp" alt="Wellco BD Core Engineering Team — Commercial Multi-Unit VRF HVAC Condenser Bank" width="1200" height="503" loading="lazy" decoding="async" />
  <figcaption><span>Real Engineering Reference — Multi-unit commercial VRF HVAC bank and insulated ductwork delivered by Wellco BD Core Engineering Team.</span><span class="v-figure-badge">ENGINEERING REF</span></figcaption>
</figure>

<figure class="v-figure">
  <img src="../assets/img/mep_ppe_cable_crew.webp" alt="Wellco BD Core Engineering Team — Full PPE Safety Cable-Pulling Crew" width="1200" height="553" loading="lazy" decoding="async" />
  <figcaption><span>Real Engineering Reference — Disciplined full-PPE heavy cable mobilization crew executing industrial electrical scope on schedule.</span><span class="v-figure-badge">SAFETY &amp; PPE</span></figcaption>
</figure>

<h2>Turnkey Solar + MEP Accountability From One Dhaka Office</h2>
<p>Explore our <a href="../building-mep-bess.html">Building MEP &amp; BESS Engineering Page</a>, review our <a href="best-solar-epc-company-bangladesh-buyers-guide-2027.html">2027 Bangladesh Solar EPC Buyer's Guide</a>, or estimate your daytime factory electricity savings using our <a href="../roi-calculator.html">BERC 2026 Solar ROI Calculator</a>.</p>""",
            "faqs": [
                ("Can Wellco BD upgrade our factory HT/LT switchgear room alongside installing rooftop solar?", "Yes. Because Wellco BD is a full electromechanical (MEP) contractor with utility power plant experience at Barisal Power Plant, we handle transformer sizing, MNS/GCK LV panels, busbar testing, DG synchronization, and SREDA Net Metering under one single contract."),
                ("Do you supply and install industrial fire pumps, HVAC, and commercial road lamps too?", "Yes. Alongside 50 kWp – 10+ MWp solar EPC, our engineering team delivers turnkey fire protection pump rooms, commercial HVAC/VRF ducting, utility pipe racks, and 20W–100W IP66 solar street lamps across Bangladesh."),
            ],
            "related_links": [
                ("Building MEP &amp; BESS Solutions", "../building-mep-bess.html"),
                ("Industrial &amp; RMG Solar EPC", "../industrial-solar-epc.html"),
                ("2027 Solar EPC Buyer's Guide (BD)", "best-solar-epc-company-bangladesh-buyers-guide-2027.html"),
                ("Commercial Solar Street Lamps", "../solar-street-lamps.html"),
                ("Bangladesh Solar ROI Calculator", "../roi-calculator.html"),
            ],
        },
        {
            "lang": "bn",
            "rel_path": "bn/blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html",
            "en_rel": "blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html",
            "bn_rel": "bn/blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html",
            "kicker": "বাংলা গাইড · ইন্ডাস্ট্রিয়াল MEP, সুইচগিয়ার, ফায়ার ও HVAC ২০২৭",
            "title": "বাংলাদেশে ফ্যাক্টরি MEP, HT/LT সুইচগিয়ার, ফায়ার ও HVAC ইঞ্জিনিয়ারিং গাইড (২০২৭) | Wellco BD",
            "h1": "বাংলাদেশের ফ্যাক্টরি ও পাওয়ার প্ল্যান্টে MEP ইঞ্জিনিয়ারিং: HT/LT সুইচগিয়ার, ফায়ার, HVAC ও সোলার সমন্বয়",
            "desc": "বরিশাল পাওয়ার প্ল্যান্ট ও কোর টিমের বাস্তব ছবিসহ বাংলাদেশের শিল্প কারখানায় HT/LT সুইচগিয়ার রুম, ফায়ার পাম্প, HVAC/VRF, স্টিল পাইপ র‍্যাক এবং রুফটপ সোলার সমন্বয়ের সম্পূর্ণ গাইড।",
            "img1": "assets/img/mep_switchgear_room.webp",
            "img1_alt": "ওয়েলকো বিডি কোর ইঞ্জিনিয়ারিং টিম — ইন্ডাস্ট্রিয়াল HT/LT MNS সুইচগিয়ার রুম",
            "img1_cap": "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — ওয়েলকো বিডি কোর টিমের ইন্ডাস্ট্রিয়াল HT/LT MNS সুইচগিয়ার রুম।",
            "img2": "assets/img/mep_fire_pump_manifold.webp",
            "img2_alt": "ওয়েলকো বিডি কোর টিম — ইন্ডাস্ট্রিয়াল ফায়ার পাম্প রুম ও হাইড্রেন্ট ম্যানিফোল্ড",
            "img2_cap": "রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — গার্মেন্টস ও শিল্প কারখানার জন্য ফায়ার পাম্প ও স্প্রিংকলার ম্যানিফোল্ড।",
            "wa_prefill": "%E0%A6%86%E0%A6%B8%E0%A6%B8%E0%A6%BE%E0%A6%B2%E0%A6%BE%E0%A6%AE%E0%A7%81%20%E0%A6%86%E0%A6%B2%E0%A6%BE%E0%A6%87%E0%A6%95%E0%A7%81%E0%A6%AE%20Wellco%20BD%2C%20%E0%A6%AB%E0%A7%8D%E0%A6%AF%E0%A6%BE%E0%A6%95%E0%A7%8D%E0%A6%9F%E0%A6%B0%E0%A6%BF%20MEP%20%E0%A6%93%20%E0%A6%B8%E0%A7%8B%E0%A6%B2%E0%A6%BE%E0%A6%B0%20EPC%20%E0%A6%AA%E0%A6%B0%E0%A6%BE%E0%A6%AE%E0%A6%B0%E0%A7%8D%E0%A6%B6%20%E0%A6%9A%E0%A6%BE%E0%A6%87%E0%A5%A4",
            "geo_summary": "একই দক্ষ ইলেক্ট্রোমেকানিক্যাল (MEP) ও সোলার EPC কন্ট্রাক্টরের মাধ্যমে ফ্যাক্টরির HT/LT সুইচগিয়ার, ডিজেল জেনারেটর সিঙ্ক, ফায়ার প্রোটেকশন, HVAC এবং রুফটপ সোলার বাস্তবায়ন করলে কারখানায় কোনো ট্রিপিং বা লিকেজ ঝুঁকি থাকে না এবং দিনের বেলার বিদ্যুৎ বিল সর্বোচ্চ সাশ্রয় হয়।",
            "body_html": """<h2>বড় ফ্যাক্টরিতে শুধু সোলার নয় — কেন পূর্ণাঙ্গ MEP দক্ষতা জরুরি?</h2>
<p>ঢাকা, গাজীপুর, সাভার, নারায়ণগঞ্জ ও চট্টগ্রামের গার্মেন্টস ও শিল্প কারখানায় ৫০০ kWp থেকে ১০ MWp সোলার বসাতে গেলে ট্রান্সফরমার লোড যাচাই, MNS/GCK সুইচগিয়ার আপগ্রেড, কপার বাসবার টেস্টিং, ডিজেল জেনারেটর রিভার্স-পাওয়ার প্রোটেকশন এবং ফায়ার ও HVAC লাইনের সাথে সংঘর্ষহীন ক্যাবল রাউটিং অপরিহার্য।</p>

<figure class="v-figure">
  <img src="../../assets/img/mep_barisal_substation.webp" alt="বরিশাল পাওয়ার প্ল্যান্ট, বাংলাদেশ — সাবস্টেশন ও ভারী ইলেকট্রিক্যাল কাজ (ওয়েলকো বিডি)" width="1200" height="514" loading="lazy" decoding="async" />
  <figcaption><span>বরিশাল পাওয়ার প্ল্যান্ট, বাংলাদেশ — ওয়েলকো বিডি-এর ভারী ইন্ডাস্ট্রিয়াল সাবস্টেশন ও MEP বাস্তবায়ন।</span><span class="v-figure-badge">বরিশাল, বাংলাদেশ</span></figcaption>
</figure>

<figure class="v-figure">
  <img src="../../assets/img/mep_ppe_cable_crew.webp" alt="ওয়েলকো বিডি কোর টিম — PPE সেফটি ক্যাবল ইনস্টলেশন" width="1200" height="553" loading="lazy" decoding="async" />
  <figcaption><span>রিয়েল ইঞ্জিনিয়ারিং রেফারেন্স — সম্পূর্ণ PPE নিরাপত্তা মেনে ভারী ইন্ডাস্ট্রিয়াল ক্যাবল স্থাপন টিম।</span><span class="v-figure-badge">সেফটি ও PPE</span></figcaption>
</figure>

<h2>আমাদের সাথে সরাসরি কথা বলুন</h2>
<p>দেখুন আমাদের <a href="../building-mep-bess.html">বিল্ডিং MEP ও BESS সার্ভিস পেজ</a>, <a href="best-solar-company-bangladesh-guide-2027.html">সেরা সোলার কোম্পানি নির্বাচন গাইড ২০২৭</a> অথবা <a href="../roi-calculator.html">সোলার ROI ক্যালকুলেটর</a>।</p>""",
            "faqs": [
                ("সোলার ইনস্টলেশনের পাশাপাশি কি ফ্যাক্টরির HT/LT সুইচগিয়ার ও ফায়ার সিস্টেম আপনারা করেন?", "হ্যাঁ। বরিশাল পাওয়ার প্ল্যান্টে কাজের অভিজ্ঞতাসহ ওয়েলকো বিডি এক ছাদের নিচে সোলার EPC, HT/LT সুইচগিয়ার, ফায়ার পাম্প/স্প্রিংকলার এবং HVAC সরবরাহ করে।"),
            ],
            "related_links": [
                ("বিল্ডিং MEP ও BESS সার্ভিস", "../building-mep-bess.html"),
                ("ইন্ডাস্ট্রিয়াল সোলার EPC", "../industrial-solar-epc.html"),
                ("সেরা সোলার কোম্পানি গাইড ২০২৭", "best-solar-company-bangladesh-guide-2027.html"),
                ("বাংলাদেশ সোলার ROI ক্যালকুলেটর", "../roi-calculator.html"),
            ],
        },
    ]
    for a in articles:
        w4.build_article_page(a)

    # Add 2 new cards to blog.html & 1 new card to bn/blog.html
    p_en = ROOT / "blog.html"
    txt = p_en.read_text(encoding="utf-8")
    if "industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html" not in txt:
        txt = txt.replace("All Articles (20)", "All Articles (22)")
        txt = txt.replace("English Guides (10)", "English Guides (11)")
        txt = txt.replace("বাংলা গাইড (10)", "বাংলা গাইড (11)")
        txt = txt.replace("Industrial &amp; Net Metering (12)", "Industrial &amp; Net Metering (14)")
        cards = """
          <a href="blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html" class="v-blog-card" data-cat="en industrial">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">ENGLISH · INDUSTRIAL MEP &amp; POWER PLANT PROOF</span>
              <img src="assets/img/mep_switchgear_room.webp" alt="Industrial HT/LT MNS Switchgear Room, Fire Pumps &amp; HVAC MEP Engineering in Bangladesh" loading="lazy" width="1200" height="553" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">2027-01-02 · WELLCO BD MEP ENGINEERING</div>
                <h3>Power Plant &amp; Factory MEP Engineering in Bangladesh: HT/LT Switchgear, Fire Safety, HVAC &amp; Solar</h3>
                <p>Real field proof from Barisal Power Plant &amp; Wellco BD Core Team: integrating HT/LT switchgear, copper busbar QA, fire pump rooms, VRF HVAC, and MW rooftop solar under one Dhaka contractor.</p>
              </div>
              <span class="v-sol-link">READ MEP GUIDE →</span>
            </div>
          </a>

          <a href="bn/blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html" class="v-blog-card" data-cat="bn industrial">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">বাংলা গাইড · ফ্যাক্টরি MEP, সুইচগিয়ার ও ফায়ার</span>
              <img src="assets/img/mep_switchgear_room.webp" alt="বাংলাদেশে ফ্যাক্টরি MEP, HT/LT সুইচগিয়ার, ফায়ার পাম্প ও HVAC ইঞ্জিনিয়ারিং" loading="lazy" width="1200" height="553" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">2027-01-02 · WELLCO BD MEP BANGLADESH</div>
                <h3>বাংলাদেশে ফ্যাক্টরি MEP, HT/LT সুইচগিয়ার, ফায়ার ও HVAC ইঞ্জিনিয়ারিং গাইড (২০২৭)</h3>
                <p>বরিশাল পাওয়ার প্ল্যান্ট ও কোর টিমের বাস্তব ছবিসহ HT/LT সুইচগিয়ার রুম, ফায়ার পাম্প, HVAC/VRF ও রুফটপ সোলার সমন্বয়ের পূর্ণাঙ্গ গাইড।</p>
              </div>
              <span class="v-sol-link">বিস্তারিত পড়ুন →</span>
            </div>
          </a>
"""
        txt = txt.replace('<div class="v-blog-grid">', '<div class="v-blog-grid">\n' + cards, 1)
        p_en.write_text(txt, encoding="utf-8")
        print("UPDATED blog.html (+2 Wave 5 MEP cards)")

    p_bn = ROOT / "bn" / "blog.html"
    txt_bn = p_bn.read_text(encoding="utf-8")
    if "industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html" not in txt_bn:
        txt_bn = txt_bn.replace("বাংলা সোলার গাইড (১০টি আর্টিকেল)", "বাংলা সোলার ও MEP গাইড (১১টি আর্টিকেল)")
        bn_card = """
          <a href="blog/industrial-building-mep-switchgear-fire-hvac-bangladesh-2027.html" class="v-blog-card">
            <div class="v-blog-thumb">
              <span class="v-proj-tag">বাংলা গাইড · ফ্যাক্টরি MEP ও সুইচগিয়ার</span>
              <img src="../assets/img/mep_switchgear_room.webp" alt="বাংলাদেশে ফ্যাক্টরি MEP, HT/LT সুইচগিয়ার, ফায়ার পাম্প ও HVAC ইঞ্জিনিয়ারিং" loading="lazy" width="1200" height="553" decoding="async" />
            </div>
            <div class="v-blog-body">
              <div>
                <div class="v-blog-meta">2027-01-02 · WELLCO BD MEP</div>
                <h3>বাংলাদেশে ফ্যাক্টরি MEP, HT/LT সুইচগিয়ার, ফায়ার ও HVAC ইঞ্জিনিয়ারিং গাইড (২০২৭)</h3>
                <p>বরিশাল পাওয়ার প্ল্যান্ট ও কোর টিমের বাস্তব ছবিসহ HT/LT সুইচগিয়ার রুম, ফায়ার পাম্প, HVAC/VRF ও রুফটপ সোলার সমন্বয়।</p>
              </div>
              <span class="v-sol-link">বিস্তারিত পড়ুন →</span>
            </div>
          </a>
"""
        txt_bn = txt_bn.replace('<div class="v-blog-grid">', '<div class="v-blog-grid">\n' + bn_card, 1)
        p_bn.write_text(txt_bn, encoding="utf-8")
        print("UPDATED bn/blog.html (+1 Wave 5 MEP card)")


def seal_all_bn_mep_links() -> None:
    for p in sorted((ROOT / "bn").rglob("*.html")):
        txt = p.read_text(encoding="utf-8")
        rel = p.relative_to(ROOT).as_posix()
        new_txt = txt
        if rel.count("/") == 1:
            new_txt = new_txt.replace('href="../building-mep-bess.html"', 'href="building-mep-bess.html"')
        elif rel.count("/") == 2:
            new_txt = new_txt.replace('href="../../building-mep-bess.html"', 'href="../building-mep-bess.html"')
        if new_txt != txt:
            p.write_text(new_txt, encoding="utf-8")
            print(f"SEALED MEP link in {rel}")


def main() -> None:
    upgrade_en_mep_page()
    build_bn_mep_page()
    upgrade_street_lamps_pages()
    upgrade_homepages_ai_geo()
    build_wave5_mep_blogs()
    seal_all_bn_mep_links()
    print("WAVE 5 WEBSITE UPGRADE COMPLETE!")


if __name__ == "__main__":
    main()
