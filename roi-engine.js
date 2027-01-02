// Wellco BD — Simplified Bangladesh Solar Savings Calculator (BERC June 2026 Tariff Edition)
// Zero tariff jargon: users pick Meter Category + System Size (kWp) -> instant Monthly / Annual / 25-Yr BDT Savings & Payback
// Indicative budget is intentionally hidden to encourage direct WhatsApp (+880 1352-424213) BOQ inquiries.
(function () {
  const FX_BDT_PER_USD = 123;
  const VAT_MULT = 1.05; // Standard 5% VAT on Bangladesh electricity bills
  const AVG_25YR_RETENTION = 0.935; // Standard Tier-1 N-Type 25-yr average output factor
  const SELF_CONSUMPTION = 0.85; // 85% daytime self-use, 15% net-metered surplus export
  const EXPORT_RATE_BDT = 10.50; // SREDA Feb 2027 surplus rooftop export tariff (BDT/kWh)
  const ANNUAL_OM_PCT = 0.01; // 1.0% annual O&M reserve deducted from gross savings

  // Official BERC June 2026 retail base rates (BDT/kWh before 5% VAT)
  const CATEGORIES = {
    large_industrial: {
      label: 'Large Industrial Factory (up to 5 MW)',
      baseRate: 13.81, // Daytime blended between 11.56 off-peak & 16.06 peak
      rateNote: 'BERC June 2026 Industrial (৳11.56 off-peak – ৳16.06 peak + 5% VAT)',
      defaultKwp: 500,
      minKwp: 50,
      maxKwp: 10000,
      costPerWpUsd: 0.37,
      yieldPerKwp: 1320,
      presets: [100, 250, 500, 1000, 2000, 5000],
    },
    small_factory: {
      label: 'Small Factory (LT-C1)',
      baseRate: 12.73, // Flat 12.73 (11.45 off-peak – 15.27 peak)
      rateNote: 'BERC June 2026 Small Industry LT-C1 (৳12.73 flat + 5% VAT)',
      defaultKwp: 100,
      minKwp: 10,
      maxKwp: 500,
      costPerWpUsd: 0.41,
      yieldPerKwp: 1310,
      presets: [20, 50, 100, 200, 350, 500],
    },
    commercial: {
      label: 'Office, Shop & Commercial (LT-E)',
      baseRate: 15.36, // Flat 15.36 (13.82 off-peak – 18.43 peak)
      rateNote: 'BERC June 2026 Commercial LT-E (৳15.36 flat + 5% VAT)',
      defaultKwp: 50,
      minKwp: 5,
      maxKwp: 500,
      costPerWpUsd: 0.44,
      yieldPerKwp: 1300,
      presets: [10, 25, 50, 100, 250, 500],
    },
    residential: {
      label: 'Home / Farmhouse (Residential LT-A)',
      isSlab: true,
      rateNote: 'BERC June 2026 Residential LT-A Slabs (৳4.63–৳17.35 + ৳42/kW + 5% VAT)',
      defaultKwp: 10,
      minKwp: 3,
      maxKwp: 50,
      costPerWpUsd: 0.65,
      yieldPerKwp: 1280,
      presets: [5, 8, 10, 15, 25, 50],
    },
    irrigation: {
      label: 'Irrigation & Farming',
      baseRate: 6.04,
      rateNote: 'BERC June 2026 Irrigation & Farming (৳6.04 + 5% VAT)',
      defaultKwp: 30,
      minKwp: 5,
      maxKwp: 200,
      costPerWpUsd: 0.46,
      yieldPerKwp: 1320,
      presets: [10, 20, 30, 50, 100, 200],
    },
    institution: {
      label: 'School, Hospital & Charity',
      baseRate: 9.05,
      rateNote: 'BERC June 2026 Education / Hospital / Charity (৳9.05 + 5% VAT)',
      defaultKwp: 50,
      minKwp: 5,
      maxKwp: 500,
      costPerWpUsd: 0.44,
      yieldPerKwp: 1300,
      presets: [10, 25, 50, 100, 200, 300],
    },
    construction: {
      label: 'Construction & Temporary Site',
      baseRate: 18.09, // 18.09 to 23.81
      rateNote: 'BERC June 2026 Construction / Temporary (৳18.09+ + 5% VAT)',
      defaultKwp: 50,
      minKwp: 5,
      maxKwp: 500,
      costPerWpUsd: 0.45,
      yieldPerKwp: 1300,
      presets: [15, 30, 50, 100, 200, 300],
    },
  };

  // Exact BERC June 2026 Residential LT-A progressive slab calculation (monthly kWh -> monthly BDT incl. 5% VAT)
  function calcResidentialMonthlyBdt(monthlyKwh, kwp) {
    if (monthlyKwh <= 0) return 0;
    let energy = 0;
    if (monthlyKwh <= 50) {
      energy = monthlyKwh * 4.63;
    } else {
      const slabs = [
        [75, 5.26],
        [125, 8.50],  // 76–200
        [100, 9.10],  // 201–300
        [100, 9.62],  // 301–400
        [200, 15.01], // 401–600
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
    const demandCharge = Math.max(2, Math.round(kwp * 0.8)) * 42;
    return (energy + demandCharge) * VAT_MULT;
  }

  // Realistic Bangladesh EPC economy-of-scale unit cost curve (USD/Wp)
  // Smaller sites carry higher fixed mobilization/BOS overhead per Wp; MW-scale unlocks bulk Tier-1 pricing
  function getEffectiveCostPerWp(cat, kwp) {
    const base = cat.costPerWpUsd;
    if (cat.isSlab) {
      // Residential / Farmhouse Hybrid (5–50 kWp)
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

  const IS_BN = (document.documentElement && (document.documentElement.lang || '').toLowerCase().startsWith('bn'));

  const RATE_NOTES_BN = {
    large_industrial: 'BERC জুন ২০২৬ ইন্ডাস্ট্রিয়াল ট্যারিফ (৳১১.৫৬ অফ-পিক – ৳১৬.০৬ পিক + ৫% ভ্যাট)',
    small_factory: 'BERC জুন ২০২৬ ক্ষুদ্র শিল্প LT-C1 (৳১২.৭৩ ফ্ল্যাট + ৫% ভ্যাট)',
    commercial: 'BERC জুন ২০২৬ কমার্শিয়াল LT-E (৳১৫.৩৬ ফ্ল্যাট + ৫% ভ্যাট)',
    residential: 'BERC জুন ২০২৬ আবাসিক LT-A স্ল্যাব (৳৪.৬৩–৳১৭.৩৫ + ৳৪২/কিলোওয়াট + ৫% ভ্যাট)',
    irrigation: 'BERC জুন ২০২৬ সেচ ও কৃষি (৳৬.০৪ + ৫% ভ্যাট)',
    institution: 'BERC জুন ২০২৬ শিক্ষা, হাসপাতাল ও দাতব্য প্রতিষ্ঠান (৳৯.০৫ + ৫% ভ্যাট)',
    construction: 'BERC জুন ২০২৬ কনস্ট্রাকশন ও অস্থায়ী সংযোগ (৳১৮.০৯+ + ৫% ভ্যাট)',
  };

  function fmtNum(n) {
    return Math.round(n).toLocaleString('en-US');
  }

  function fmtBdtSmart(bdt) {
    if (IS_BN) {
      if (bdt >= 10000000) return `৳${(bdt / 10000000).toFixed(2)} কোটি`;
      if (bdt >= 100000) return `৳${(bdt / 100000).toFixed(2)} লক্ষ`;
      return `৳${fmtNum(bdt)}`;
    }
    if (bdt >= 10000000) return `৳${(bdt / 10000000).toFixed(2)} Crore`;
    if (bdt >= 100000) return `৳${(bdt / 100000).toFixed(2)} Lakh`;
    return `৳${fmtNum(bdt)}`;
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
    const waBtn = root.querySelector('[data-roi="wa-btn"]');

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
        kwpRange.max = String(cat.maxKwp);
      }

      if (!isValid) {
        const msg = IS_BN
          ? `অনুগ্রহ করে এই ক্যাটাগরির জন্য ${cat.minKwp}–${cat.maxKwp.toLocaleString('en-US')} kWp এর মধ্যে সঠিক সাইজ লিখুন।`
          : `Enter a valid system size between ${cat.minKwp} and ${cat.maxKwp.toLocaleString('en-US')} kWp for ${cat.label}.`;
        if (rateBadge) rateBadge.textContent = msg;
        [outMonthly, outAnnualBdt, outAnnualUsd, out25Yr, outPayback, outKwh].forEach((el) => { if (el) el.textContent = '—'; });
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

      const kwp = parsed;
      if (kwpRange) kwpRange.value = String(kwp);
      const annualKwh = kwp * cat.yieldPerKwp;
      const monthlyKwh = annualKwh / 12;

      let grossAnnualSaveBdt = 0;
      let consAnnualSaveBdt = 0;
      if (cat.isSlab) {
        grossAnnualSaveBdt = calcResidentialMonthlyBdt(monthlyKwh, kwp) * 12;
        consAnnualSaveBdt = grossAnnualSaveBdt * 0.80;
      } else {
        const selfKwh = annualKwh * SELF_CONSUMPTION;
        const exportKwh = annualKwh * (1 - SELF_CONSUMPTION);
        grossAnnualSaveBdt = (selfKwh * cat.baseRate * VAT_MULT) + (exportKwh * EXPORT_RATE_BDT);
        // Conservative zero-export-revenue scenario (70% daytime self-use, ৳0 surplus cash)
        consAnnualSaveBdt = (annualKwh * 0.70 * cat.baseRate * VAT_MULT);
      }

      // Internal payback calculation with realistic kWp economy-of-scale curve & 1% annual O&M reserve
      const effectiveCostPerWp = getEffectiveCostPerWp(cat, kwp);
      const internalCapexUsd = kwp * 1000 * effectiveCostPerWp;
      const annualOmBdt = internalCapexUsd * FX_BDT_PER_USD * ANNUAL_OM_PCT;
      const annualSaveBdt = Math.max(1, grossAnnualSaveBdt - annualOmBdt);
      const consNetBdt = Math.max(1, consAnnualSaveBdt - annualOmBdt);
      const monthlySaveBdt = annualSaveBdt / 12;
      const annualSaveUsd = annualSaveBdt / FX_BDT_PER_USD;
      const total25YrBdt = annualSaveBdt * 25 * AVG_25YR_RETENTION;
      const paybackYrs = Math.max(2.2, Math.min(8.5, internalCapexUsd / Math.max(1, annualSaveUsd)));
      const consPaybackYrs = Math.max(paybackYrs + 0.4, Math.min(9.5, internalCapexUsd / Math.max(1, consNetBdt / FX_BDT_PER_USD)));

      const baseNote = (IS_BN && RATE_NOTES_BN[catKey]) ? RATE_NOTES_BN[catKey] : cat.rateNote;
      const assumptionSuffix = cat.isSlab
        ? (IS_BN ? ` · ১% O&M বাদে (রক্ষণশীল পেব্যাক ~${consPaybackYrs.toFixed(1)} বছর)` : ` · Net of 1% O&M, undiscounted (Conservative ~${consPaybackYrs.toFixed(1)} yrs)`)
        : (IS_BN ? ` · বেস: ৮৫% স্ব-ব্যবহার | রক্ষণশীল (৭০% ও শূন্য এক্সপোর্ট): ~${consPaybackYrs.toFixed(1)} বছর · ১% O&M বাদে` : ` · Base 85% self-use (~${paybackYrs.toFixed(1)} yrs) | Conservative 70% & ৳0 export (~${consPaybackYrs.toFixed(1)} yrs) · Net of 1% O&M, undiscounted`);
      if (rateBadge) rateBadge.textContent = baseNote + assumptionSuffix;
      if (outMonthly) outMonthly.textContent = IS_BN ? `${fmtBdtSmart(monthlySaveBdt)} / মাস` : `${fmtBdtSmart(monthlySaveBdt)} / mo`;
      if (outAnnualBdt) outAnnualBdt.textContent = IS_BN ? `${fmtBdtSmart(annualSaveBdt)} / বছর` : `${fmtBdtSmart(annualSaveBdt)} / yr`;
      if (outAnnualUsd) outAnnualUsd.textContent = IS_BN ? `≈ USD ${fmtNum(annualSaveUsd)} / বছর` : `≈ USD ${fmtNum(annualSaveUsd)} / yr`;
      if (out25Yr) out25Yr.textContent = `${fmtBdtSmart(total25YrBdt)}`;
      if (outPayback) outPayback.textContent = IS_BN ? `~${paybackYrs.toFixed(1)} বছর` : `~${paybackYrs.toFixed(1)} Years`;
      if (outKwh) outKwh.textContent = IS_BN ? `${fmtNum(annualKwh)} ইউনিট / বছর` : `${fmtNum(annualKwh)} kWh / yr`;

      syncPresetActive(kwp);

      const waNum = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.whatsappNumber) || '8801352424213';
      const utmTag = (window.wellcoGetUtmTag ? window.wellcoGetUtmTag() : '');
      const sizeLabel = kwp >= 1000 ? `${(kwp / 1000).toFixed(2)} MWp (${fmtNum(kwp)} kWp)` : `${fmtNum(kwp)} kWp`;
      const msg = IS_BN
        ? `আসসালামু আলাইকুম Wellco BD / Solar Well, আমি বাংলাদেশ সোলার ROI ক্যালকুলেটরে হিসাব করেছি:\n• ক্যাটাগরি: ${cat.label}\n• সিস্টেম সাইজ: ${sizeLabel}\n• আনুমানিক মাসিক সাশ্রয়: ${fmtBdtSmart(monthlySaveBdt)}/মাস\n• আনুমানিক বার্ষিক সাশ্রয়: ${fmtBdtSmart(annualSaveBdt)}/বছর (~${paybackYrs.toFixed(1)} বছরে পেব্যাক)\nঅনুগ্রহ করে ফ্রি সাইট সার্ভে ও BOQ কোটেশন দিন।${utmTag ? '\n' + utmTag : ''}`
        : `Hello Wellco BD, I checked my Bangladesh Solar Savings:\n• Category: ${cat.label}\n• Selected Size: ${sizeLabel}\n• Est. Monthly Savings: ${fmtBdtSmart(monthlySaveBdt)}/mo\n• Est. Annual Savings: ${fmtBdtSmart(annualSaveBdt)}/yr (~${paybackYrs.toFixed(1)} yrs payback)\nPlease share a formal BOQ & free site survey schedule.${utmTag ? '\n' + utmTag : ''}`;

      if (waBtn) waBtn.href = `https://wa.me/${waNum}?text=${encodeURIComponent(msg)}`;

      if (isUserAction && typeof window.wellcoTrack === 'function') {
        window.wellcoTrack('roi_calculator_complete', {
          category: catKey,
          selected_kwp: Math.round(kwp),
          est_monthly_bdt: Math.round(monthlySaveBdt),
        });
      }
    }

    if (catSel) {
      catSel.addEventListener('change', () => {
        const cat = CATEGORIES[catSel.value] || CATEGORIES.large_industrial;
        if (kwpInput) kwpInput.value = String(cat.defaultKwp);
        if (kwpRange) {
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

  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-roi-widget]').forEach(initWidget);
  });

  // Progressive-enhancement WebMCP tool registration (zero overhead in standard browsers)
  if (typeof navigator !== 'undefined' && navigator.modelContext && typeof navigator.modelContext.registerTool === 'function') {
    try {
      navigator.modelContext.registerTool({
        name: 'calculate_bangladesh_solar_roi',
        description: 'Estimate monthly, annual, and 25-year BDT electricity savings and payback period for a rooftop solar PV system in Bangladesh using BERC June 2026 tariffs.',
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
              minimum: 1,
              maximum: 10000,
              description: 'Proposed solar PV system capacity in kWp',
            },
          },
          required: ['category', 'kwp'],
        },
        execute: async ({ category, kwp }) => {
          const cat = CATEGORIES[category] || CATEGORIES.large_industrial;
          const size = Math.max(1, Math.min(10000, Number(kwp) || cat.defaultKwp));
          const annualKwh = size * cat.yieldPerKwp;
          const effRate = (cat.isSlab ? 13.5 : cat.baseRate) * VAT_MULT;
          const annualBdt = Math.round(annualKwh * effRate);
          const monthlyBdt = Math.round(annualBdt / 12);
          const lifetime25YrBdt = Math.round(annualBdt * 25 * AVG_25YR_RETENTION);
          const estCapexBdt = size * 1000 * cat.costPerWpUsd * FX_BDT_PER_USD;
          const paybackYears = Number((estCapexBdt / Math.max(1, annualBdt)).toFixed(1));
          return {
            category: cat.label,
            tariffBasis: cat.rateNote,
            systemSizeKwp: size,
            annualGenerationKwh: Math.round(annualKwh),
            monthlySavingsBdt: monthlyBdt,
            annualSavingsBdt: annualBdt,
            lifetime25YrSavingsBdt: lifetime25YrBdt,
            indicativePaybackYears: paybackYears,
            whatsappContact: 'https://wa.me/8801352424213',
          };
        },
      });
    } catch (_) {}
  }
})();
