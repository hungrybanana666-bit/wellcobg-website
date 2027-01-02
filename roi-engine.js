// Wellco BD — Simplified Bangladesh Solar Savings Calculator (BERC June 2026 Tariff Edition)
// Zero tariff jargon: users pick Meter Category + System Size (kWp) -> instant Monthly / Annual / 25-Yr BDT Savings & Payback
// Indicative budget is intentionally hidden to encourage direct WhatsApp (+880 1352-424213) BOQ inquiries.
(function () {
  const FX_BDT_PER_USD = 123;
  const VAT_MULT = 1.05; // Standard 5% VAT on Bangladesh electricity bills
  const AVG_25YR_RETENTION = 0.935; // Standard Tier-1 N-Type 25-yr average output factor

  // Official BERC June 2026 retail base rates (BDT/kWh before 5% VAT)
  const CATEGORIES = {
    large_industrial: {
      label: 'Large Industrial Factory (up to 5 MW)',
      baseRate: 13.81, // Daytime blended between 11.56 off-peak & 16.06 peak
      rateNote: 'BERC June 2026 Industrial (৳11.56 off-peak – ৳16.06 peak + 5% VAT)',
      defaultKwp: 500,
      costPerWpUsd: 0.37,
      yieldPerKwp: 1320,
      presets: [100, 250, 500, 1000, 2000, 5000],
    },
    small_factory: {
      label: 'Small Factory (LT-C1)',
      baseRate: 12.73, // Flat 12.73 (11.45 off-peak – 15.27 peak)
      rateNote: 'BERC June 2026 Small Industry LT-C1 (৳12.73 flat + 5% VAT)',
      defaultKwp: 100,
      costPerWpUsd: 0.41,
      yieldPerKwp: 1310,
      presets: [20, 50, 100, 200, 350, 500],
    },
    commercial: {
      label: 'Office, Shop & Commercial (LT-E)',
      baseRate: 15.36, // Flat 15.36 (13.82 off-peak – 18.43 peak)
      rateNote: 'BERC June 2026 Commercial LT-E (৳15.36 flat + 5% VAT)',
      defaultKwp: 50,
      costPerWpUsd: 0.44,
      yieldPerKwp: 1300,
      presets: [10, 25, 50, 100, 250, 500],
    },
    residential: {
      label: 'Home / Farmhouse (Residential LT-A)',
      isSlab: true,
      rateNote: 'BERC June 2026 Residential LT-A Slabs (৳4.63–৳17.35 + ৳42/kW + 5% VAT)',
      defaultKwp: 10,
      costPerWpUsd: 0.65,
      yieldPerKwp: 1280,
      presets: [5, 8, 10, 15, 25, 50],
    },
    irrigation: {
      label: 'Irrigation & Farming',
      baseRate: 6.04,
      rateNote: 'BERC June 2026 Irrigation & Farming (৳6.04 + 5% VAT)',
      defaultKwp: 30,
      costPerWpUsd: 0.46,
      yieldPerKwp: 1320,
      presets: [10, 20, 30, 50, 100, 200],
    },
    institution: {
      label: 'School, Hospital & Charity',
      baseRate: 9.05,
      rateNote: 'BERC June 2026 Education / Hospital / Charity (৳9.05 + 5% VAT)',
      defaultKwp: 50,
      costPerWpUsd: 0.44,
      yieldPerKwp: 1300,
      presets: [10, 25, 50, 100, 200, 300],
    },
    construction: {
      label: 'Construction & Temporary Site',
      baseRate: 18.09, // 18.09 to 23.81
      rateNote: 'BERC June 2026 Construction / Temporary (৳18.09+ + 5% VAT)',
      defaultKwp: 50,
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

  function fmtNum(n) {
    return Math.round(n).toLocaleString('en-US');
  }

  function fmtBdtSmart(bdt) {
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
      const kwp = Math.max(3, parseFloat(kwpInput ? kwpInput.value : cat.defaultKwp) || cat.defaultKwp);

      const annualKwh = kwp * cat.yieldPerKwp;
      const monthlyKwh = annualKwh / 12;

      let monthlySaveBdt = 0;
      if (cat.isSlab) {
        monthlySaveBdt = calcResidentialMonthlyBdt(monthlyKwh, kwp);
      } else {
        monthlySaveBdt = monthlyKwh * cat.baseRate * VAT_MULT;
      }

      const annualSaveBdt = monthlySaveBdt * 12;
      const annualSaveUsd = annualSaveBdt / FX_BDT_PER_USD;
      const total25YrBdt = annualSaveBdt * 25 * AVG_25YR_RETENTION;

      // Internal payback calculation with realistic kWp economy-of-scale curve (budget stays private)
      const effectiveCostPerWp = getEffectiveCostPerWp(cat, kwp);
      const internalCapexUsd = kwp * 1000 * effectiveCostPerWp;
      const paybackYrs = Math.max(1.8, Math.min(8.5, internalCapexUsd / Math.max(1, annualSaveUsd)));

      if (rateBadge) rateBadge.textContent = cat.rateNote;
      if (outMonthly) outMonthly.textContent = `${fmtBdtSmart(monthlySaveBdt)} / mo`;
      if (outAnnualBdt) outAnnualBdt.textContent = `${fmtBdtSmart(annualSaveBdt)} / yr`;
      if (outAnnualUsd) outAnnualUsd.textContent = `≈ USD ${fmtNum(annualSaveUsd)} / yr`;
      if (out25Yr) out25Yr.textContent = `${fmtBdtSmart(total25YrBdt)}`;
      if (outPayback) outPayback.textContent = `~${paybackYrs.toFixed(1)} Years`;
      if (outKwh) outKwh.textContent = `${fmtNum(annualKwh)} kWh / yr`;

      syncPresetActive(kwp);

      const waNum = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.whatsappNumber) || '8801352424213';
      const utmTag = (window.wellcoGetUtmTag ? window.wellcoGetUtmTag() : '');
      const sizeLabel = kwp >= 1000 ? `${(kwp / 1000).toFixed(2)} MWp (${fmtNum(kwp)} kWp)` : `${fmtNum(kwp)} kWp`;
      const msg = `Hello Wellco BD, I checked my Bangladesh Solar Savings:\n• Category: ${cat.label}\n• Selected Size: ${sizeLabel}\n• Est. Monthly Savings: ${fmtBdtSmart(monthlySaveBdt)}/mo\n• Est. Annual Savings: ${fmtBdtSmart(annualSaveBdt)}/yr (~${paybackYrs.toFixed(1)} yrs payback)\nPlease share a formal BOQ & free site survey schedule.${utmTag ? '\n' + utmTag : ''}`;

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
