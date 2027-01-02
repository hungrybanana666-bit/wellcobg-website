// Wellco BD — Transparent Bangladesh Solar Savings & Payback Calculator (BERC June 2026 Tariff Edition)
// Single shared financial engine for English UI, Bangla UI, and WebMCP (navigator.modelContext).
// Zero artificial payback clamps · Discloses indicative CAPEX & BDT/Wp · Models SREDA ৳10.50 export expiry (2030) · Avoided-bill residential slabs.
(function () {
  const FX_BDT_PER_USD = 123;
  const VAT_MULT = 1.05; // 5% VAT on Bangladesh retail electricity bills
  const SELF_CONSUMPTION = 0.85; // 85% daytime self-use, 15% net-metered surplus export
  const EXPORT_RATE_INCENTIVE_BDT = 10.50; // SREDA surplus rooftop export incentive (eligible installs by Feb 28, 2027; valid through Feb 28, 2030 -> Years 1–3)
  const EXPORT_RATE_POST_2030_IND = 7.50; // Conservative post-2030 utility bulk/net-metering credit (Years 4–25)
  const EXPORT_RATE_POST_2030_RES = 6.50; // Conservative post-2030 residential export credit (Years 4–25)
  const ANNUAL_OM_PCT = 0.01; // 1.0% of CAPEX annual O&M reserve
  const ANNUAL_DEGRADATION = 0.0045; // 0.45%/yr Tier-1 N-Type linear degradation

  // Official BERC June 2026 retail base rates (BDT/kWh before 5% VAT)
  const CATEGORIES = {
    large_industrial: {
      label: 'Large Industrial Factory (up to 5 MW)',
      labelBn: 'বড় শিল্প কারখানা ও গার্মেন্টস (৫ মেগাওয়াট পর্যন্ত)',
      baseRate: 13.81, // Daytime blended between ৳11.56 off-peak & ৳16.06 peak
      rateNote: 'BERC June 2026 Industrial (৳11.56 off-peak – ৳16.06 peak + 5% VAT)',
      rateNoteBn: 'BERC জুন ২০২৬ ইন্ডাস্ট্রিয়াল ট্যারিফ (৳১১.৫৬ অফ-পিক – ৳১৬.০৬ পিক + ৫% ভ্যাট)',
      defaultKwp: 500,
      minKwp: 50,
      maxKwp: 10000,
      costPerWpUsd: 0.37,
      yieldPerKwp: 1320,
      presets: [100, 250, 500, 1000, 2000, 5000],
    },
    small_factory: {
      label: 'Small Factory (LT-C1)',
      labelBn: 'ক্ষুদ্র শিল্প কারখানা (LT-C1)',
      baseRate: 12.73,
      rateNote: 'BERC June 2026 Small Industry LT-C1 (৳12.73 flat + 5% VAT)',
      rateNoteBn: 'BERC জুন ২০২৬ ক্ষুদ্র শিল্প LT-C1 (৳১২.৭৩ ফ্ল্যাট + ৫% ভ্যাট)',
      defaultKwp: 100,
      minKwp: 10,
      maxKwp: 500,
      costPerWpUsd: 0.41,
      yieldPerKwp: 1310,
      presets: [20, 50, 100, 200, 350, 500],
    },
    commercial: {
      label: 'Office, Shop & Commercial (LT-E)',
      labelBn: 'অফিস, শপিংমল ও কমার্শিয়াল (LT-E)',
      baseRate: 15.36,
      rateNote: 'BERC June 2026 Commercial LT-E (৳15.36 flat + 5% VAT)',
      rateNoteBn: 'BERC জুন ২০২৬ কমার্শিয়াল LT-E (৳১৫.৩৬ ফ্ল্যাট + ৫% ভ্যাট)',
      defaultKwp: 50,
      minKwp: 5,
      maxKwp: 500,
      costPerWpUsd: 0.44,
      yieldPerKwp: 1300,
      presets: [10, 25, 50, 100, 250, 500],
    },
    residential: {
      label: 'Home / Farmhouse (Residential LT-A)',
      labelBn: 'বাসাবাড়ি ও ফার্মহাউস (আবাসিক LT-A)',
      isSlab: true,
      rateNote: 'BERC June 2026 Residential LT-A Slabs (৳4.63–৳17.35 + 5% VAT; fixed demand charge excluded from savings)',
      rateNoteBn: 'BERC জুন ২০২৬ আবাসিক LT-A স্ল্যাব (৳৪.৬৩–৳১৭.৩৫ + ৫% ভ্যাট; ফিক্সড ডিমান্ড চার্জ বাদে)',
      defaultKwp: 10,
      minKwp: 3,
      maxKwp: 50,
      costPerWpUsd: 0.65,
      yieldPerKwp: 1280,
      presets: [5, 8, 10, 15, 25, 50],
    },
    irrigation: {
      label: 'Irrigation & Farming',
      labelBn: 'সেচ ও কৃষি প্রকল্প',
      baseRate: 6.04,
      rateNote: 'BERC June 2026 Irrigation & Farming (৳6.04 + 5% VAT)',
      rateNoteBn: 'BERC জুন ২০২৬ সেচ ও কৃষি (৳৬.০৪ + ৫% ভ্যাট)',
      defaultKwp: 30,
      minKwp: 5,
      maxKwp: 200,
      costPerWpUsd: 0.46,
      yieldPerKwp: 1320,
      presets: [10, 20, 30, 50, 100, 200],
    },
    institution: {
      label: 'School, Hospital & Charity',
      labelBn: 'স্কুল, হাসপাতাল ও দাতব্য প্রতিষ্ঠান',
      baseRate: 9.05,
      rateNote: 'BERC June 2026 Education / Hospital / Charity (৳9.05 + 5% VAT)',
      rateNoteBn: 'BERC জুন ২০২৬ শিক্ষা, হাসপাতাল ও দাতব্য প্রতিষ্ঠান (৳৯.০৫ + ৫% ভ্যাট)',
      defaultKwp: 50,
      minKwp: 5,
      maxKwp: 500,
      costPerWpUsd: 0.44,
      yieldPerKwp: 1300,
      presets: [10, 25, 50, 100, 200, 300],
    },
    construction: {
      label: 'Construction & Temporary Site',
      labelBn: 'কনস্ট্রাকশন ও অস্থায়ী সংযোগ',
      baseRate: 18.09,
      rateNote: 'BERC June 2026 Construction / Temporary (৳18.09+ + 5% VAT)',
      rateNoteBn: 'BERC জুন ২০২৬ কনস্ট্রাকশন ও অস্থায়ী সংযোগ (৳১৮.০৯+ + ৫% ভ্যাট)',
      defaultKwp: 50,
      minKwp: 5,
      maxKwp: 500,
      costPerWpUsd: 0.45,
      yieldPerKwp: 1300,
      presets: [15, 30, 50, 100, 200, 300],
    },
  };

  // Exact BERC June 2026 Residential LT-A energy bill ONLY (excl. unavoidable fixed demand charge)
  function calcResidentialEnergyBillBdt(monthlyKwh) {
    if (monthlyKwh <= 0) return 0;
    let energy = 0;
    if (monthlyKwh <= 50) {
      energy = monthlyKwh * 4.63;
    } else {
      const slabs = [
        [75, 5.26],
        [125, 8.50],   // 76–200
        [100, 9.10],   // 201–300
        [100, 9.62],   // 301–400
        [200, 15.01],  // 401–600
        [Infinity, 17.35], // 601+
      ];
      let rem = monthlyKwh;
      for (const [cap, rate] of slabs) {
        const take = Math.min(rem, cap);
        energy += take * rate;
        rem -= take;
        if (rem <= 0) break;
      }
    }
    return energy * VAT_MULT;
  }

  function getEffectiveCostPerWpUsd(cat, kwp) {
    const base = cat.costPerWpUsd;
    if (cat.isSlab) {
      if (kwp <= 5) return base * 1.15;
      if (kwp <= 10) return base * 1.05;
      if (kwp <= 25) return base * 0.96;
      return base * 0.88;
    }
    if (kwp <= 20) return base * 1.18;
    if (kwp <= 50) return base * 1.10;
    if (kwp <= 150) return base * 1.02;
    if (kwp <= 500) return base * 0.95;
    if (kwp <= 1500) return base * 0.90;
    return base * 0.86;
  }

  // Single canonical calculation function shared by EN UI, BN UI, and WebMCP
  function calculateSolarRoi(categoryKey, kwpInputVal) {
    const cat = CATEGORIES[categoryKey] || CATEGORIES.large_industrial;
    const kwp = Number(kwpInputVal);
    const annualKwhYr1 = kwp * cat.yieldPerKwp;
    const effectiveCostPerWpUsd = getEffectiveCostPerWpUsd(cat, kwp);
    const capexUsd = kwp * 1000 * effectiveCostPerWpUsd;
    const capexBdt = capexUsd * FX_BDT_PER_USD;
    const capexBdtPerWp = effectiveCostPerWpUsd * FX_BDT_PER_USD;
    const annualOmBdt = capexBdt * ANNUAL_OM_PCT;

    // Year-by-year 25-year simulation:
    // - Years 1–3: SREDA ৳10.50/kWh export incentive (through Feb 28, 2030)
    // - Years 4–25: Post-2030 conservative export rate
    // - Annual linear degradation 0.45%/yr (Year 1 = 100%)
    let cumNetBdt = 0;
    let paybackYears = null;
    let yr1NetBdt = 0;
    let yr1ConsNetBdt = 0;

    for (let yr = 1; yr <= 25; yr++) {
      const degFactor = Math.max(0.80, 1 - (yr - 1) * ANNUAL_DEGRADATION);
      const yrKwh = annualKwhYr1 * degFactor;
      const exportRate = yr <= 3
        ? EXPORT_RATE_INCENTIVE_BDT
        : (cat.isSlab ? EXPORT_RATE_POST_2030_RES : EXPORT_RATE_POST_2030_IND);

      let grossBdt = 0;
      if (cat.isSlab) {
        // Avoided-bill methodology: Baseline household consumption minus remaining grid draw
        const monthlySolar = yrKwh / 12;
        const monthlySelf = monthlySolar * SELF_CONSUMPTION;
        const monthlyExport = monthlySolar * (1 - SELF_CONSUMPTION);
        const baselineMonthlyKwh = Math.max(monthlySolar * 1.25, 450);
        const originalBill = calcResidentialEnergyBillBdt(baselineMonthlyKwh);
        const remainingBill = calcResidentialEnergyBillBdt(Math.max(0, baselineMonthlyKwh - monthlySelf));
        const avoidedBillAnnual = (originalBill - remainingBill) * 12;
        grossBdt = avoidedBillAnnual + (monthlyExport * 12 * exportRate);
      } else {
        const selfKwh = yrKwh * SELF_CONSUMPTION;
        const exportKwh = yrKwh * (1 - SELF_CONSUMPTION);
        grossBdt = (selfKwh * cat.baseRate * VAT_MULT) + (exportKwh * exportRate);
      }

      const netBdt = grossBdt - annualOmBdt;
      if (yr === 1) {
        yr1NetBdt = netBdt;
        if (cat.isSlab) {
          const monthlySelfCons = (yrKwh / 12) * 0.70;
          const baselineMonthlyKwh = Math.max((yrKwh / 12) * 1.25, 450);
          const consAvoided = (calcResidentialEnergyBillBdt(baselineMonthlyKwh) - calcResidentialEnergyBillBdt(Math.max(0, baselineMonthlyKwh - monthlySelfCons))) * 12;
          yr1ConsNetBdt = consAvoided - annualOmBdt;
        } else {
          yr1ConsNetBdt = (yrKwh * 0.70 * cat.baseRate * VAT_MULT) - annualOmBdt;
        }
      }

      const prevCum = cumNetBdt;
      cumNetBdt += netBdt;
      if (paybackYears === null && cumNetBdt >= capexBdt && netBdt > 0) {
        paybackYears = (yr - 1) + ((capexBdt - prevCum) / netBdt);
      }
    }

    // Honest unclamped payback: null if not recovered within the 25-year modeling horizon
    const finalPaybackYrs = paybackYears;
    const consPaybackYrs = yr1ConsNetBdt > 0 && (capexBdt / yr1ConsNetBdt) <= 25 ? (capexBdt / yr1ConsNetBdt) : null;

    return {
      categoryKey: cat === CATEGORIES[categoryKey] ? categoryKey : 'large_industrial',
      categoryLabel: cat.label,
      categoryLabelBn: cat.labelBn,
      rateNote: cat.rateNote,
      rateNoteBn: cat.rateNoteBn,
      kwp,
      annualKwhYr1,
      capexUsd,
      capexBdt,
      capexBdtPerWp,
      annualOmBdt,
      yr1NetBdt,
      monthlyNetBdt: yr1NetBdt / 12,
      yr1NetUsd: yr1NetBdt / FX_BDT_PER_USD,
      total25YrNetBdt: cumNetBdt,
      paybackYears: finalPaybackYrs,
      conservativePaybackYears: consPaybackYrs,
      fxRate: FX_BDT_PER_USD,
    };
  }

  window.WellcoCalcSolarRoi = calculateSolarRoi;

  const IS_BN = (document.documentElement && (document.documentElement.lang || '').toLowerCase().startsWith('bn'));

  function fmtNum(n) {
    return Math.round(n).toLocaleString('en-US');
  }

  function fmtBdtSmart(bdt) {
    const sign = bdt < 0 ? '-' : '';
    const abs = Math.abs(bdt);
    if (IS_BN) {
      if (abs >= 10000000) return `${sign}৳${(abs / 10000000).toFixed(2)} কোটি`;
      if (abs >= 100000) return `${sign}৳${(abs / 100000).toFixed(2)} লক্ষ`;
      return `${sign}৳${fmtNum(abs)}`;
    }
    if (abs >= 10000000) return `${sign}৳${(abs / 10000000).toFixed(2)} Crore`;
    if (abs >= 100000) return `${sign}৳${(abs / 100000).toFixed(2)} Lakh`;
    return `${sign}৳${fmtNum(abs)}`;
  }

  function initWidget(root) {
    if (!root || root.dataset.roiInit) return;
    root.dataset.roiInit = '1';

    const catSel = root.querySelector('[data-roi="category"]');
    const kwpInput = root.querySelector('[data-roi="kwp"]');
    const kwpRange = root.querySelector('[data-roi="kwp-range"]');
    const presetsWrap = root.querySelector('[data-roi="presets"]');
    const rateBadge = root.querySelector('[data-roi="rate-note"]');
    const calcBtn = root.querySelector('[data-roi="calc-btn"]');

    const outMonthly = root.querySelector('[data-roi="out-monthly"]');
    const outAnnualBdt = root.querySelector('[data-roi="out-annual-bdt"]');
    const outAnnualUsd = root.querySelector('[data-roi="out-annual-usd"]');
    const out25Yr = root.querySelector('[data-roi="out-25yr"]');
    const outPayback = root.querySelector('[data-roi="out-payback"]');
    const outKwh = root.querySelector('[data-roi="out-kwh"]');
    const outCapex = root.querySelector('[data-roi="out-capex"]');
    const waBtn = root.querySelector('[data-roi="wa-btn"]');

    // Respect page-specific default category (e.g. data-default-cat="residential" on Home Solar pages)
    const defaultCat = root.dataset.defaultCat;
    if (defaultCat && CATEGORIES[defaultCat] && catSel) {
      catSel.value = defaultCat;
      if (kwpInput) kwpInput.value = String(CATEGORIES[defaultCat].defaultKwp);
      if (kwpRange) {
        kwpRange.min = String(CATEGORIES[defaultCat].minKwp);
        kwpRange.max = String(CATEGORIES[defaultCat].presets[CATEGORIES[defaultCat].presets.length - 1]);
        kwpRange.value = String(CATEGORIES[defaultCat].defaultKwp);
      }
    }

    function renderPresets(cat) {
      if (!presetsWrap) return;
      presetsWrap.innerHTML = '';
      cat.presets.forEach((val) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'v-filter-btn';
        b.style.padding = '6px 14px';
        b.style.fontSize = '12.5px';
        b.textContent = val >= 1000 ? `${val / 1000} MWp` : `${val} kWp`;
        b.dataset.presetVal = String(val);
        b.addEventListener('click', () => {
          if (kwpInput) kwpInput.value = String(val);
          if (kwpRange) kwpRange.value = String(Math.min(parseFloat(kwpRange.max || 5000), val));
          compute(true);
        });
        presetsWrap.appendChild(b);
      });
    }

    function syncPresetActive(kwp) {
      if (!presetsWrap) return;
      presetsWrap.querySelectorAll('button[data-preset-val]').forEach((b) => {
        b.classList.toggle('active', parseFloat(b.dataset.presetVal) === kwp);
      });
    }

    function compute(isUserAction) {
      const catKey = (catSel && catSel.value) || 'large_industrial';
      const cat = CATEGORIES[catKey] || CATEGORIES.large_industrial;
      const rawVal = kwpInput ? String(kwpInput.value).trim() : String(cat.defaultKwp);
      const parsed = Number(rawVal);
      const isValid = rawVal !== '' && Number.isFinite(parsed) && parsed >= cat.minKwp && parsed <= cat.maxKwp;

      if (kwpInput) {
        kwpInput.min = String(cat.minKwp);
        kwpInput.max = String(cat.maxKwp);
      }
      if (kwpRange) {
        kwpRange.min = String(cat.minKwp);
        kwpRange.max = String(cat.presets[cat.presets.length - 1]);
      }

      if (!isValid) {
        const msg = IS_BN
          ? `অনুগ্রহ করে এই ক্যাটাগরির জন্য ${cat.minKwp}–${cat.maxKwp.toLocaleString('en-US')} kWp এর মধ্যে সঠিক সাইজ লিখুন।`
          : `Enter a valid system size between ${cat.minKwp} and ${cat.maxKwp.toLocaleString('en-US')} kWp for ${cat.label}.`;
        if (rateBadge) rateBadge.textContent = msg;
        [outMonthly, outAnnualBdt, outAnnualUsd, out25Yr, outPayback, outKwh, outCapex].forEach((el) => { if (el) el.textContent = '—'; });
        if (waBtn) {
          waBtn.removeAttribute('href');
          waBtn.setAttribute('aria-disabled', 'true');
          waBtn.setAttribute('tabindex', '-1');
          waBtn.style.opacity = '0.5';
          waBtn.style.pointerEvents = 'none';
        }
        return;
      }

      if (waBtn) {
        waBtn.removeAttribute('aria-disabled');
        waBtn.removeAttribute('tabindex');
        waBtn.style.opacity = '';
        waBtn.style.pointerEvents = '';
      }

      const r = calculateSolarRoi(catKey, parsed);
      if (kwpRange) kwpRange.value = String(Math.min(parseFloat(kwpRange.max || 5000), parsed));

      const paybackLabel = r.paybackYears === null
        ? (IS_BN ? '২৫ বছরে উঠে আসে না' : 'Not recovered in 25 yrs')
        : (IS_BN ? `~${r.paybackYears.toFixed(1)} বছর` : `~${r.paybackYears.toFixed(1)} Years`);
      const consLabel = r.conservativePaybackYears === null
        ? (IS_BN ? '>২৫ বছর' : '>25 yrs')
        : (IS_BN ? `~${r.conservativePaybackYears.toFixed(1)} বছর` : `~${r.conservativePaybackYears.toFixed(1)} yrs`);

      const capexSummary = IS_BN
        ? `আনুমানিক CAPEX: ${fmtBdtSmart(r.capexBdt)} (~৳${r.capexBdtPerWp.toFixed(1)}/Wp @ ৳${FX_BDT_PER_USD}/USD, ভ্যাট/ডিউটি আলাদা)`
        : `Indicative CAPEX: ${fmtBdtSmart(r.capexBdt)} (~৳${r.capexBdtPerWp.toFixed(1)}/Wp @ ৳${FX_BDT_PER_USD}/USD, excl. VAT/duties)`;

      const baseNote = IS_BN ? r.rateNoteBn : r.rateNote;
      const assumptionSuffix = IS_BN
        ? ` · ${capexSummary} · ৮৫% স্ব-ব্যবহার, ১–৩ বছর ৳১০.৫০ এক্সপোর্ট (২০৩০ পর রক্ষণশীল রেট), ১% O&M বাদে · রক্ষণশীল পেব্যাক (৭০% ও শূন্য এক্সপোর্ট): ${consLabel}`
        : ` · ${capexSummary} · 85% self-use, Yr 1–3 ৳10.50 export (post-2030 conservative step-down), net of 1% O&M · Conservative (70% & ৳0 export): ${consLabel}`;

      if (rateBadge) rateBadge.textContent = baseNote + assumptionSuffix;
      if (outMonthly) outMonthly.textContent = IS_BN ? `${fmtBdtSmart(r.monthlyNetBdt)} / মাস` : `${fmtBdtSmart(r.monthlyNetBdt)} / mo`;
      if (outAnnualBdt) outAnnualBdt.textContent = IS_BN ? `${fmtBdtSmart(r.yr1NetBdt)} / বছর` : `${fmtBdtSmart(r.yr1NetBdt)} / yr`;
      if (outAnnualUsd) outAnnualUsd.textContent = IS_BN ? `≈ USD ${fmtNum(r.yr1NetUsd)} / বছর` : `≈ USD ${fmtNum(r.yr1NetUsd)} / yr`;
      if (out25Yr) out25Yr.textContent = `${fmtBdtSmart(r.total25YrNetBdt)}`;
      if (outPayback) outPayback.textContent = paybackLabel;
      if (outKwh) outKwh.textContent = IS_BN ? `${fmtNum(r.annualKwhYr1)} ইউনিট / বছর` : `${fmtNum(r.annualKwhYr1)} kWh / yr`;
      if (outCapex) outCapex.textContent = `${fmtBdtSmart(r.capexBdt)} (~৳${r.capexBdtPerWp.toFixed(1)}/Wp)`;

      syncPresetActive(parsed);

      const waNum = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.whatsappNumber) || '8801352424213';
      const utmTag = (window.wellcoGetUtmTag ? window.wellcoGetUtmTag() : '');
      const sizeLabel = parsed >= 1000 ? `${(parsed / 1000).toFixed(2)} MWp (${fmtNum(parsed)} kWp)` : `${fmtNum(parsed)} kWp`;
      const msg = IS_BN
        ? `আসসালামু আলাইকুম Wellco BD / Solar Well, আমি বাংলাদেশ সোলার ROI ক্যালকুলেটরে হিসাব করেছি:\n• ক্যাটাগরি: ${r.categoryLabelBn}\n• সিস্টেম সাইজ: ${sizeLabel}\n• আনুমানিক CAPEX: ${fmtBdtSmart(r.capexBdt)}\n• আনুমানিক মাসিক সাশ্রয়: ${fmtBdtSmart(r.monthlyNetBdt)}/মাস\n• আনুমানিক বার্ষিক সাশ্রয়: ${fmtBdtSmart(r.yr1NetBdt)}/বছর (${paybackLabel} পেব্যাক)\nঅনুগ্রহ করে ফ্রি সাইট সার্ভে ও BOQ কোটেশন দিন।${utmTag ? '\n' + utmTag : ''}`
        : `Hello Wellco BD, I checked my Bangladesh Solar Savings:\n• Category: ${r.categoryLabel}\n• Selected Size: ${sizeLabel}\n• Indicative CAPEX: ${fmtBdtSmart(r.capexBdt)}\n• Est. Monthly Savings: ${fmtBdtSmart(r.monthlyNetBdt)}/mo\n• Est. Annual Savings: ${fmtBdtSmart(r.yr1NetBdt)}/yr (${paybackLabel} payback)\nPlease share a formal BOQ & free site survey schedule.${utmTag ? '\n' + utmTag : ''}`;

      if (waBtn) waBtn.href = `https://wa.me/${waNum}?text=${encodeURIComponent(msg)}`;

      if (isUserAction && typeof window.wellcoTrack === 'function') {
        window.wellcoTrack('roi_calculator_complete', {
          category: catKey,
          selected_kwp: Math.round(parsed),
          est_monthly_bdt: Math.round(r.monthlyNetBdt),
          indicative_capex_bdt: Math.round(r.capexBdt),
        });
      }
    }

    if (catSel) {
      catSel.addEventListener('change', () => {
        const cat = CATEGORIES[catSel.value] || CATEGORIES.large_industrial;
        if (kwpInput) kwpInput.value = String(cat.defaultKwp);
        if (kwpRange) {
          kwpRange.min = String(cat.minKwp);
          kwpRange.max = String(cat.presets[cat.presets.length - 1]);
          kwpRange.value = String(cat.defaultKwp);
        }
        renderPresets(cat);
        compute(true);
      });
    }
    if (kwpInput) {
      kwpInput.addEventListener('input', () => {
        if (kwpRange) kwpRange.value = String(Math.min(parseFloat(kwpRange.max || 5000), parseFloat(kwpInput.value || 10)));
        compute(false);
      });
    }
    if (kwpRange) {
      kwpRange.addEventListener('input', () => {
        if (kwpInput) kwpInput.value = kwpRange.value;
        compute(false);
      });
    }
    if (calcBtn) {
      calcBtn.addEventListener('click', (e) => {
        e.preventDefault();
        compute(true);
      });
    }

    const initCat = CATEGORIES[(catSel && catSel.value) || 'large_industrial'];
    renderPresets(initCat);
    compute(false);
  }

  function boot() {
    document.querySelectorAll('[data-roi-widget]').forEach(initWidget);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }

  // Unified WebMCP tool registration — calls the exact same calculateSolarRoi() engine as the UI
  if (typeof navigator !== 'undefined' && navigator.modelContext && typeof navigator.modelContext.registerTool === 'function') {
    try {
      navigator.modelContext.registerTool({
        name: 'calculate_bangladesh_solar_roi',
        description: 'Estimate indicative CAPEX, monthly/annual/25-year net BDT savings, and unclamped simple payback for rooftop solar PV in Bangladesh using BERC June 2026 tariffs, 1% O&M, and post-2030 export step-down.',
        inputSchema: {
          type: 'object',
          properties: {
            category: {
              type: 'string',
              enum: ['large_industrial', 'small_factory', 'commercial', 'residential', 'irrigation', 'institution', 'construction'],
              description: 'Bangladesh BERC electricity meter category',
            },
            kwp: {
              type: 'number',
              minimum: 3,
              maximum: 10000,
              description: 'Proposed solar PV system capacity in kWp',
            },
          },
          required: ['category', 'kwp'],
        },
        execute: async ({ category, kwp }) => {
          const cat = CATEGORIES[category] || CATEGORIES.large_industrial;
          const size = Math.max(cat.minKwp, Math.min(cat.maxKwp, Number(kwp) || cat.defaultKwp));
          const r = calculateSolarRoi(category, size);
          return {
            category: r.categoryLabel,
            tariffBasis: r.rateNote,
            systemSizeKwp: r.kwp,
            indicativeCapexBdt: Math.round(r.capexBdt),
            indicativeCapexBdtPerWp: Number(r.capexBdtPerWp.toFixed(1)),
            fxBdtPerUsd: r.fxRate,
            annualGenerationYr1Kwh: Math.round(r.annualKwhYr1),
            annualOmReserveBdt: Math.round(r.annualOmBdt),
            monthlyNetSavingsYr1Bdt: Math.round(r.monthlyNetBdt),
            annualNetSavingsYr1Bdt: Math.round(r.yr1NetBdt),
            lifetime25YrNetSavingsBdt: Math.round(r.total25YrNetBdt),
            indicativePaybackYears: r.paybackYears !== null ? Number(r.paybackYears.toFixed(1)) : null,
            paybackStatus: r.paybackYears !== null ? 'recovered_within_25_years' : 'not_recovered_within_25_years',
            conservativePaybackYears: r.conservativePaybackYears !== null ? Number(r.conservativePaybackYears.toFixed(1)) : null,
            methodologyNote: '85% self-consumption, 15% export (৳10.50/kWh Years 1–3 through Feb 2030, conservative step-down Years 4–25), 0.45%/yr degradation, 1% CAPEX annual O&M, undiscounted.',
            whatsappContact: 'https://wa.me/8801352424213',
          };
        },
      });
    } catch (_) {}
  }
})();
