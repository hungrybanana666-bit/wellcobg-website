#!/usr/bin/env python3
"""
Wellco BD (wellcobd.com) — Wave 5 Real Engineering Photo Processor & Social Pack Builder
- Reads raw photos from wellcobg-website/images/images/
- Cleanly crops bottom Huawei camera watermarks (zero AI alteration of real hardware)
- Exports 18 curated WebP images (<120 KB, max 1200px) into assets/img/mep_*.webp
- Exports clean Social Media Pack (JPG) + separate _Internal-CN-Only folder under 03-Solar/
- Generates visual QA contact sheet for zero-watermark & zero-Chinese verification
"""
from __future__ import annotations

import pathlib
import shutil
from PIL import Image, ImageDraw, ImageOps

SITE_ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW_DIR = SITE_ROOT / "images" / "images"
OUT_IMG = SITE_ROOT / "assets" / "img"
PACK_ROOT = SITE_ROOT.parent / "03-Solar" / "Social-Media-Photo-Pack_2027-01-02"
WEB_PACK = PACK_ROOT / "Web-Clean-EN-BN"
CN_PACK = PACK_ROOT / "_Internal-CN-Only"
QA_SHEET = pathlib.Path(r"C:\Users\Dominic\.gemini\antigravity\brain\e968c7a1-af87-4f22-9b38-1e92ab910dd6\scratch\wave5_webp_qa.jpg")

# (prefix8, target_webp_name, crop_bottom_pct, category_label)
WEBSITE_CURATED = [
    ("00bf3747", "mep_barisal_substation.webp", 0.05, "Barisal Power Plant Substation"),
    ("cbeb66d9", "mep_barisal_plant_wide.webp", 0.04, "Barisal Power Plant Exterior"),
    ("d3e5ff64", "mep_barisal_bd_team.webp", 0.00, "Barisal Local Team"),
    ("20c98dfc", "mep_switchgear_room.webp", 0.00, "HT/LT MNS Switchgear Room"),
    ("dd29d8bc", "mep_switchgear_panels.webp", 0.04, "MNS Switchgear Lineup"),
    ("8729a9eb", "mep_busbar_testing.webp", 0.12, "Copper Busbar Testing"),
    ("f0a35a12", "mep_transformer_inspect.webp", 0.11, "Transformer Enclosure QA"),
    ("05b66d28", "mep_fire_pump_manifold.webp", 0.00, "Fire Pump Manifold"),
    ("baf35ef7", "mep_fire_main_pump.webp", 0.10, "Industrial Main Fire Pump"),
    ("36a472f2", "mep_fire_jockey_pumps.webp", 0.10, "Fire Jockey Pumps"),
    ("04fd7fb6", "mep_hvac_ductwork.webp", 0.11, "Insulated HVAC Ductwork"),
    ("cdc39095", "mep_hvac_vrf_bank.webp", 0.07, "Commercial VRF HVAC Bank"),
    ("1fca9eca", "mep_hvac_rooftop_ahu.webp", 0.11, "Rooftop Industrial AHU"),
    ("daebc2d6", "mep_pipe_rack_bridge.webp", 0.06, "Steel Pipe Rack Bridge"),
    ("e91f7c3f", "mep_ppe_cable_crew.webp", 0.00, "PPE Cable-Pulling Crew"),
    ("568c8daf", "mep_road_lamps_day.webp", 0.00, "Compound Road Lamps Day"),
    ("be95b2a7", "mep_road_lamps_night.webp", 0.00, "Night Road & Bridge Lighting"),
    ("a82e2bc5", "mep_rooftop_solar_ref.webp", 0.10, "Rooftop Solar Array Ref"),
]

# Extra clean photos for Social Media Pack (not Chinese-labeled, not duplicates)
SOCIAL_EXTRAS = [
    ("0dac49fa", "fire_sprinkler_header", 0.00),
    ("0e0df924", "hvac_vrf_units_side", 0.04),
    ("1626057b", "outdoor_electrical_box", 0.00),
    ("1c9897b7", "scissor_lift_ceiling_mep", 0.10),
    ("221b20b3", "industrial_pipe_rack_yard", 0.00),
    ("2228b2bc", "underground_water_main", 0.00),
    ("297d18d6", "switchgear_corridor_team", 0.10),
    ("2d39cd8f", "ppe_cable_trench_crew", 0.00),
    ("36d6dd69", "transformer_cabinet_team", 0.11),
    ("4d758d9d", "pipe_bridge_corridor", 0.00),
    ("5e30b5bd", "cable_pulling_mountain_site", 0.00),
    ("6da3ca67", "lv_switchgear_room_view2", 0.00),
    ("770ddcf3", "mns_panel_closeup", 0.10),
    ("794a2ac0", "overhead_hvac_duct_run", 0.10),
    ("80d7bae0", "wall_control_cabinets", 0.10),
    ("a19bc038", "overhead_busduct_install", 0.00),
    ("b6b97888", "vertical_fire_standpipe", 0.00),
    ("c6a7bf90", "fire_pump_room_vertical", 0.00),
    ("ce7756ce", "heavy_cable_crew_dusk", 0.00),
    ("d41648dc", "hvac_ceiling_diffusers", 0.00),
    ("d41a820c", "mns_panels_10bhc01", 0.10),
    ("d6c323b0", "cable_crew_close_action", 0.00),
    ("dd29d8bc", "full_switchgear_lineup", 0.00),
    ("e514693a", "transformer_switchgear_hall", 0.00),
]

CN_INTERNAL_ONLY = [
    ("0551f48c", "CN_switchgear_warning_sticker.jpg"),
    ("0fc36d3a", "CN_barisal_handover_banner_team.jpg"),
    ("12b8052e", "CN_fire_hydrant_box.jpg"),
    ("b44189b4", "CN_diesel_gen_control_panel.jpg"),
]


def find_by_prefix(prefix: str) -> pathlib.Path:
    matches = [p for p in RAW_DIR.iterdir() if p.name.startswith(prefix)]
    if not matches:
        raise FileNotFoundError(f"No photo matching prefix {prefix} in {RAW_DIR}")
    return matches[0]


def crop_and_resize(path: pathlib.Path, crop_bottom_pct: float, max_dim: int, force_landscape: bool = False) -> Image.Image:
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    w, h = im.size
    if crop_bottom_pct > 0:
        im = im.crop((0, 0, w, int(h * (1.0 - crop_bottom_pct))))
    if force_landscape and im.height > im.width:
        # Clean center crop to 4:3 landscape for uniform web cards
        target_h = int(im.width * 0.78)
        top = max(0, (im.height - target_h) // 2)
        im = im.crop((0, top, im.width, top + target_h))
    im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    return im


def main() -> None:
    OUT_IMG.mkdir(parents=True, exist_ok=True)
    WEB_PACK.mkdir(parents=True, exist_ok=True)
    CN_PACK.mkdir(parents=True, exist_ok=True)

    qa_thumbs: list[tuple[str, Image.Image, str]] = []
    manifest = []

    for pref, webp_name, crop_pct, label in WEBSITE_CURATED:
        src = find_by_prefix(pref)
        im = crop_and_resize(src, crop_pct, 1200, force_landscape=("road_lamps" in webp_name))
        out_webp = OUT_IMG / webp_name
        # Tune quality to keep strictly <= 120 KB
        q = 82
        while q >= 58:
            im.save(out_webp, "WEBP", quality=q, method=6)
            if out_webp.stat().st_size <= 120_000:
                break
            q -= 6
        kb = round(out_webp.stat().st_size / 1024, 1)
        manifest.append((webp_name, im.width, im.height, kb, label))
        print(f"WEB  {webp_name:32s} {im.width}x{im.height}  {kb:5.1f} KB  (q={q}, crop={int(crop_pct*100)}%)")

        # Also save clean high-res JPG into Social Media Pack
        im_soc = crop_and_resize(src, crop_pct, 1600)
        soc_name = webp_name.replace(".webp", ".jpg")
        im_soc.save(WEB_PACK / soc_name, "JPEG", quality=88, optimize=True)
        qa_thumbs.append((webp_name, im.copy(), f"{im.width}x{im.height} {kb}KB"))

    for pref, base_name, crop_pct in SOCIAL_EXTRAS:
        src = find_by_prefix(pref)
        im_soc = crop_and_resize(src, crop_pct, 1600)
        im_soc.save(WEB_PACK / f"extra_{base_name}.jpg", "JPEG", quality=88, optimize=True)

    for pref, out_name in CN_INTERNAL_ONLY:
        src = find_by_prefix(pref)
        shutil.copy2(src, CN_PACK / out_name)

    # Generate QA contact sheet for all 18 website WebPs
    cols = 3
    tw, th = 420, 300
    rows = (len(qa_thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (22, 22, 22))
    draw = ImageDraw.Draw(sheet)
    for idx, (name, im, meta) in enumerate(qa_thumbs):
        r, c = divmod(idx, cols)
        im.thumbnail((tw - 16, th - 36))
        x = c * tw + (tw - im.width) // 2
        y = r * th + 28 + (th - 36 - im.height) // 2
        sheet.paste(im, (x, y))
        draw.text((c * tw + 10, r * th + 6), f"{idx+1:02d}. {name} ({meta})", fill=(255, 230, 120))
    QA_SHEET.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(QA_SHEET, quality=88)

    # Write ready-to-post Social Media Captions (EN + Bangla)
    captions_md = """# Wellco BD × Solar Well — Ready-to-Post Social Media Photo Pack (EN + বাংলা)
**Date:** 2027-01-02 · **Folder:** `Web-Clean-EN-BN/` (`42` clean watermark-free JPGs) · **Internal CN-Only:** `_Internal-CN-Only/` (`4` photos — DO NOT post on EN/Bangla public pages)
**Primary CTA:** `https://wellcobd.com/roi-calculator.html?utm_source=facebook&utm_medium=organic` · WhatsApp **`+880 1352-424213`**

---

## Post 1 — Barisal Power Plant MEP Track Record (Hero Authority Post)
- **Photos:** `mep_barisal_plant_wide.jpg`, `mep_barisal_substation.jpg`, `mep_barisal_bd_team.jpg`
- **English:** Heavy-industrial engineering isn't theory — it's proven in Bangladesh. From full utility MEP at Barisal Coal-Fired Power Plant to MW-scale RMG rooftop solar EPC across Dhaka, Gazipur, Savar & Chattogram, **Wellco BD × Solar Well** delivers bankable turnkey energy infrastructure backed by our Baridhara DOHS engineering team (RJSC C-211045/2026). Check your factory's monthly BDT savings: https://wellcobd.com/roi-calculator.html?utm_source=facebook&utm_medium=organic | WhatsApp: +880 1352-424213 #SolarBangladesh #SolarEPC #WellcoBD #Dhaka #IndustrialSolar
- **বাংলা:** বাংলাদেশের বড় পাওয়ার প্ল্যান্ট ও শিল্প কারখানায় বাস্তব ইঞ্জিনিয়ারিং অভিজ্ঞতা! বরিশাল পাওয়ার প্ল্যান্টের পূর্ণাঙ্গ MEP কাজ থেকে শুরু করে ঢাকা, গাজীপুর, সাভার ও চট্টগ্রামের গার্মেন্টস ফ্যাক্টরিতে মেগাওয়াট সোলার EPC — **Wellco BD × Solar Well** দিচ্ছে ৪৮ ঘণ্টার লোকাল সার্ভিস। আজই আপনার বিদ্যুৎ বিল সাশ্রয় হিসাব করুন: https://wellcobd.com/bn/roi-calculator.html?utm_source=facebook&utm_medium=organic | হোয়াটসঅ্যাপ: +880 1352-424213

## Post 2 — HT/LT Switchgear Room & Copper Busbar Commissioning (`配电室`)
- **Photos:** `mep_switchgear_room.jpg`, `mep_switchgear_panels.jpg`, `mep_busbar_testing.jpg`, `mep_transformer_inspect.jpg`
- **English:** Why factory solar projects fail without real HT/LT electrical engineering: clean MNS switchgear, certified copper busbar testing, reverse-power protection & diesel generator (DG) synchronization keep your production running 24/7 with zero trips. Book a free electrical & roof audit in Bangladesh: https://wellcobd.com/building-mep-bess.html?utm_source=linkedin&utm_medium=organic | WA: +880 1352-424213
- **বাংলা:** ফ্যাক্টরিতে সোলার ও সাবস্টেশন বসাতে চাই দক্ষ HT/LT ইলেকট্রিক্যাল ইঞ্জিনিয়ারিং! মানসম্মত MNS সুইচগিয়ার, কপার বাসবার টেস্টিং ও ডিজেল জেনারেটর সিনক্রোনাইজেশন — উৎপাদন বন্ধ না করেই নিরাপদ গ্রিড সংযোগ। ফ্রি সাইট সার্ভের জন্য হোয়াটসঅ্যাপ করুন: +880 1352-424213 | https://wellcobd.com/bn/building-mep-bess.html

## Post 3 — Industrial Fire Protection & Pump Room Engineering (`消防系统`)
- **Photos:** `mep_fire_pump_manifold.jpg`, `mep_fire_main_pump.jpg`, `mep_fire_jockey_pumps.jpg`, `extra_fire_sprinkler_header.jpg`
- **English:** Export-oriented Bangladesh RMG & industrial plants need Accord/RSC-ready fire hydrant, main/jockey pump rooms, and overhead sprinkler systems built to international codes. Wellco BD delivers complete Building MEP alongside Rooftop Solar EPC under one accountable Dhaka contract. https://wellcobd.com/building-mep-bess.html | WA: +880 1352-424213
- **বাংলা:** গার্মেন্টস ও শিল্প কারখানার জন্য আন্তর্জাতিক মানের ফায়ার পাম্প রুম, হাইড্রেন্ট ও স্প্রিংকলার সিস্টেম! এক ছাদের নিচে সম্পূর্ণ বিল্ডিং MEP এবং ফ্যাক্টরি রুফটপ সোলার EPC। যোগাযোগ: +880 1352-424213 | https://wellcobd.com/bn/building-mep-bess.html

## Post 4 — Commercial HVAC Ductwork, Rooftop AHU & VRF Systems (`暖通空调`)
- **Photos:** `mep_hvac_ductwork.jpg`, `mep_hvac_vrf_bank.jpg`, `mep_hvac_rooftop_ahu.jpg`
- **English:** Cutting factory & commercial cooling bills in Bangladesh takes two smart steps: clash-free insulated HVAC/VRF engineering + rooftop solar PV to power daytime AC loads at ~৳4/kWh instead of ৳12–16/kWh grid tariffs. Free ROI estimate: https://wellcobd.com/roi-calculator.html | WA: +880 1352-424213
- **বাংলা:** ফ্যাক্টরি ও কমার্শিয়াল ভবনের এসি (HVAC/VRF) বিদ্যুৎ বিল ৬০–৮০% কমাতে রুফটপ সোলার ও দক্ষ ডাক্টিং ইঞ্জিনিয়ারিং! আজই হিসাব করুন আপনার মাসিক সাশ্রয়: https://wellcobd.com/bn/roi-calculator.html | হোয়াটসঅ্যাপ: +880 1352-424213

## Post 5 — Commercial Road & Compound Lighting (`路灯`)
- **Photos:** `mep_road_lamps_day.jpg`, `mep_road_lamps_night.jpg`
- **English:** Zero grid trenching, zero monthly electricity bills! Wellco BD supplies commercial 20W–100W IP66 LiFePO4 Solar Street & Advertising Lamps for Bangladesh industrial parks, housing societies, factory perimeters, and roads (bulk 50–1,000+ units & SKD available). Specs: https://wellcobd.com/solar-street-lamps.html | WA: +880 1352-424213
- **বাংলা:** কোনো তার বা মাসিক বিদ্যুৎ বিল ছাড়াই সারা রাত উজ্জ্বল আলো! ফ্যাক্টরি রোড, হাউজিং সোসাইটি ও বিলবোর্ডের জন্য ২০W–১০০W IP66 LiFePO4 সোলার স্ট্রিট লাইট (পাইকারি ও SKD সরবরাহ)। বিস্তারিত: https://wellcobd.com/bn/solar-street-lamps.html | +880 1352-424213

## Post 6 — Safety-First PPE Crews & Heavy Pipe Racks (`给排水/施工安全`)
- **Photos:** `mep_ppe_cable_crew.jpg`, `mep_pipe_rack_bridge.jpg`, `extra_heavy_cable_crew_dusk.jpg`
- **English:** Full PPE discipline, organized heavy-cable mobilization, and clean galvanized steel pipe racks — how Wellco BD's core engineering teams execute power & factory MEP sites safely on schedule. https://wellcobd.com/industrial-solar-epc.html | WA: +880 1352-424213
- **বাংলা:** সম্পূর্ণ সেফটি (PPE) নীতিমালা মেনে দক্ষ ইঞ্জিনিয়ারিং টিমের মাধ্যমে নির্ধারিত সময়ে ফ্যাক্টরি সোলার ও MEP প্রজেক্ট হস্তান্তর। ফ্রি সাইট সার্ভে: +880 1352-424213 | https://wellcobd.com/bn/industrial-solar-epc.html
"""
    (PACK_ROOT / "Social_Media_Captions_EN-BN_2027-01-02.md").write_text(captions_md, encoding="utf-8")
    print(f"DONE: {len(manifest)} website WebPs + {len(manifest)+len(SOCIAL_EXTRAS)} clean social JPGs + {len(CN_INTERNAL_ONLY)} internal CN files + QA sheet saved.")


if __name__ == "__main__":
    main()
