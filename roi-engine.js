// Wellco BD — Interactive Bangladesh Solar ROI & Payback Estimator
// Supports EN / বাংলা / 中文 labels + fires unified tracking events
(function () {
  const FX_BDT_PER_USD = 123;

  const SEGMENTS = {
    industrial: {
      label: 'Industrial Factory (50 kWp – 10 MWp)',
      defaultTariff: 12.14,     // BDT/kWh industrial grid benchmark
      costPerWpUsd: 0.39,       // Indicative EPC range benchmark
      yieldPerKwp: 1320,        // kWh/kWp/yr Bangladesh rooftop average
      sqFtPerKwp: 75,           // approx roof area per kWp
    },
    commercial: {
      label: 'Commercial / Warehouse (20 – 500 kWp)',
      defaultTariff: 13.50,
      costPerWpUsd: 0.44,
      yieldPerKwp: 1300,
      sqFtPerKwp: 80,
    },
    home: {
      label: 'Home / Farmhouse Hybrid (5 – 50 kWp)',
      defaultTariff: 11.50,
      costPerWpUsd: 0.65,       // Includes hybrid inverter + LiFePO4 backup allowance
      yieldPerKwp: 1280,
      sqFtPerKwp: 85,
    },
  };

  function fmtNum(n) {
    return Math.round(n).toLocaleString('en-US');
  }

  function initWidget(root) {
    if (!root || root.dataset.roiInit) return;
    root.dataset.roiInit = '1';

    const segSel = root.querySelector('[data-roi="segment"]');
    const modeSel = root.querySelector('[data-roi="mode"]');
    const billWrap = root.querySelector('[data-roi="bill-wrap"]');
    const roofWrap = root.querySelector('[data-roi="roof-wrap"]');
    const billInput = root.querySelector('[data-roi="bill"]');
    const roofInput = root.querySelector('[data-roi="roof"]');
    const tariffInput = root.querySelector('[data-roi="tariff"]');
    const calcBtn = root.querySelector('[data-roi="calc-btn"]');

    const outKwp = root.querySelector('[data-roi="out-kwp"]');
    const outKwh = root.querySelector('[data-roi="out-kwh"]');
    const outSaveBdt = root.querySelector('[data-roi="out-save-bdt"]');
    const outSaveUsd = root.querySelector('[data-roi="out-save-usd"]');
    const outPayback = root.querySelector('[data-roi="out-payback"]');
    const outCapex = root.querySelector('[data-roi="out-capex"]');
    const waBtn = root.querySelector('[data-roi="wa-btn"]');
    const quoteBtn = root.querySelector('[data-roi="quote-btn"]');

    let lastResult = null;

    function syncMode() {
      const isRoof = modeSel && modeSel.value === 'roof';
      if (billWrap) billWrap.style.display = isRoof ? 'none' : '';
      if (roofWrap) roofWrap.style.display = isRoof ? '' : 'none';
    }

    function syncSegmentDefault() {
      const seg = SEGMENTS[segSel.value] || SEGMENTS.industrial;
      if (tariffInput) tariffInput.value = seg.defaultTariff.toFixed(2);
    }

    function compute(isUserAction) {
      const segKey = segSel ? segSel.value : 'industrial';
      const seg = SEGMENTS[segKey] || SEGMENTS.industrial;
      const tariff = Math.max(5, parseFloat(tariffInput ? tariffInput.value : seg.defaultTariff) || seg.defaultTariff);
      const isRoof = modeSel && modeSel.value === 'roof';

      let kwp = 0;
      if (isRoof) {
        const sqFt = Math.max(400, parseFloat(roofInput ? roofInput.value : 15000) || 15000);
        kwp = sqFt / seg.sqFtPerKwp;
      } else {
        const monthlyBillBdt = Math.max(10000, parseFloat(billInput ? billInput.value : 1500000) || 1500000);
        const monthlyKwh = monthlyBillBdt / tariff;
        // Target ~80% daytime/net-metering offset
        kwp = (monthlyKwh * 12 * 0.8) / seg.yieldPerKwp;
      }

      kwp = Math.max(5, Math.round(kwp * 10) / 10);
      const annualKwh = kwp * seg.yieldPerKwp;
      const annualSaveBdt = annualKwh * tariff;
      const annualSaveUsd = annualSaveBdt / FX_BDT_PER_USD;
      const capexUsd = kwp * 1000 * seg.costPerWpUsd;
      const paybackYrs = Math.max(1.8, capexUsd / Math.max(1, annualSaveUsd));

      if (outKwp) outKwp.textContent = `${kwp >= 1000 ? (kwp / 1000).toFixed(2) + ' MWp' : fmtNum(kwp) + ' kWp'}`;
      if (outKwh) outKwh.textContent = `${fmtNum(annualKwh)} kWh/yr`;
      if (outSaveBdt) outSaveBdt.textContent = `BDT ${(annualSaveBdt / 100000).toFixed(1)} Lakh / yr`;
      if (outSaveUsd) outSaveUsd.textContent = `≈ USD ${fmtNum(annualSaveUsd)} / yr`;
      if (outPayback) outPayback.textContent = `${paybackYrs.toFixed(1)} Years`;
      if (outCapex) outCapex.textContent = `≈ USD ${fmtNum(capexUsd)}`;

      lastResult = {
        segment: seg.label,
        kwp: kwp,
        annualKwh: Math.round(annualKwh),
        annualSaveBdtLakh: (annualSaveBdt / 100000).toFixed(1),
        annualSaveUsd: Math.round(annualSaveUsd),
        paybackYrs: paybackYrs.toFixed(1),
        tariff: tariff.toFixed(2),
      };

      const waNum = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.whatsappNumber) || '8801352424213';
      const utmTag = (window.wellcoGetUtmTag ? window.wellcoGetUtmTag() : '');
      const msg = `Hello Wellco BD, I used your Solar ROI Calculator:\n• Segment: ${lastResult.segment}\n• Est. System: ${lastResult.kwp} kWp\n• Tariff: BDT ${lastResult.tariff}/kWh\n• Est. Savings: BDT ${lastResult.annualSaveBdtLakh} Lakh/yr (${lastResult.paybackYrs} yrs payback)\nPlease share a formal BOQ & site survey schedule.${utmTag ? '\n' + utmTag : ''}`;

      if (waBtn) {
        waBtn.href = `https://wa.me/${waNum}?text=${encodeURIComponent(msg)}`;
      }

      if (isUserAction && typeof window.wellcoTrack === 'function') {
        window.wellcoTrack('roi_calculator_complete', {
          segment: segKey,
          estimated_kwp: Math.round(kwp),
          estimated_payback_yrs: parseFloat(paybackYrs.toFixed(1)),
        });
      }
    }

    if (segSel) {
      segSel.addEventListener('change', () => {
        syncSegmentDefault();
        compute(true);
      });
    }
    if (modeSel) {
      modeSel.addEventListener('change', () => {
        syncMode();
        compute(false);
      });
    }
    if (calcBtn) {
      calcBtn.addEventListener('click', (e) => {
        e.preventDefault();
        compute(true);
      });
    }
    if (quoteBtn) {
      quoteBtn.addEventListener('click', () => {
        const notesField = document.querySelector('#quick-quote-form [name="notes"]');
        const typeField = document.querySelector('#quick-quote-form [name="project_type"]');
        if (notesField && lastResult) {
          notesField.value = `ROI Calculator Estimate: ${lastResult.kwp} kWp (${lastResult.segment}), Tariff BDT ${lastResult.tariff}/kWh, Est. Payback ${lastResult.paybackYrs} yrs.`;
        }
        if (typeField && segSel) {
          if (segSel.value === 'industrial') typeField.value = 'Industrial Factory Solar EPC';
          else if (segSel.value === 'commercial') typeField.value = 'Commercial / Warehouse Solar';
          else typeField.value = 'Home / Farmhouse Solar';
        }
      });
    }

    syncMode();
    compute(false);
  }

  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-roi-widget]').forEach(initWidget);
  });
})();
