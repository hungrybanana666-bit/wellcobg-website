// Wellco BD — Interactive Home & Farmhouse Backup Appliance Selector (EN + বাংলা)
// Helps homeowners understand Watts (running load), Inverter kW, and LiFePO4 Battery kWh before buying.
(function () {
  const IS_BN = (document.documentElement && (document.documentElement.lang || '').toLowerCase().startsWith('bn'));

  const ITEMS = [
    { id: 'lights', en: 'LED Lights', bn: 'LED লাইট', watts: 10, def: 6, max: 30 },
    { id: 'fans', en: 'Ceiling Fans', bn: 'সিলিং ফ্যান', watts: 65, def: 3, max: 15 },
    { id: 'fridge', en: 'Refrigerator', bn: 'ফ্রিজ', watts: 150, def: 1, max: 4 },
    { id: 'router', en: 'Wi-Fi Router & CCTV', bn: 'ওয়াই-ফাই রাউটার', watts: 20, def: 1, max: 4 },
    { id: 'tv', en: 'LED TV', bn: 'টিভি', watts: 100, def: 1, max: 4 },
    { id: 'ac', en: 'Inverter AC (1.5 Ton)', bn: 'ইনভার্টার এসি (১.৫ টন)', watts: 1000, def: 1, max: 6 },
    { id: 'pump', en: 'Water Pump', bn: 'পানির পাম্প', watts: 750, def: 0, max: 2 },
  ];

  function mount(root) {
    if (!root || root.dataset.appInit) return;
    root.dataset.appInit = '1';

    const state = {};
    ITEMS.forEach((it) => { state[it.id] = it.def; });
    let hours = 4;

    root.innerHTML = `
      <div class="v-kicker" style="margin-bottom:8px;">${IS_BN ? 'ইন্টারঅ্যাক্টিভ ব্যাকআপ ক্যালকুলেটর · kW বনাম kWh বুঝুন' : 'INTERACTIVE BACKUP SELECTOR · SEPARATE kW FROM BATTERY kWh'}</div>
      <h3 style="margin:0 0 6px; font-size:24px;">${IS_BN ? 'বাসায় লোডশেডিংয়ের সময় কোন যন্ত্রগুলো চালাতে চান?' : 'Which appliances do you want to run during load-shedding?'}</h3>
      <p style="margin:0 0 14px; font-size:14px; color:var(--muted);">
        ${IS_BN
          ? 'যন্ত্রের সংখ্যা ও ব্যাকআপ সময় নির্বাচন করুন — তাৎক্ষণিক আনুমানিক লোড (Watt), ইনভার্টার (kW) এবং LiFePO4 ব্যাটারি (kWh) হিসাব দেখুন।'
          : 'Pick your essential appliances and backup duration to see estimated running load (W), inverter capacity (kW), and LiFePO4 battery storage (kWh).'}
      </p>
      <div class="v-app-grid" data-app-items></div>
      <div style="font-size:13px; font-weight:600; margin-top:10px;">${IS_BN ? 'ব্যাকআপ সময়কাল (ঘণ্টা):' : 'Desired Backup Duration (Hours):'}</div>
      <div class="v-app-hours" data-app-hours></div>
      <div class="v-roi-results" style="margin-top:12px;">
        <div class="v-roi-metric"><small>${IS_BN ? 'আনুমানিক চলমান লোড' : 'Est. Running Load'}</small><strong data-out-watts>—</strong></div>
        <div class="v-roi-metric"><small>${IS_BN ? 'প্রস্তাবিত হাইব্রিড ইনভার্টার' : 'Suggested Hybrid Inverter'}</small><strong class="accent" data-out-inv>—</strong></div>
        <div class="v-roi-metric"><small>${IS_BN ? 'প্রয়োজনীয় ব্যাটারি (LiFePO4)' : 'Est. Battery Storage (kWh)'}</small><strong class="accent" data-out-kwh>—</strong></div>
      </div>
      <div class="v-contact-actions" style="margin-top:16px;">
        <a href="https://wa.me/8801352424213" target="_blank" rel="noopener" class="v-btn v-btn-orange v-btn-sm" data-app-wa>${IS_BN ? 'এই লোডের সঠিক কোটেশন হোয়াটসঅ্যাপে নিন' : 'Get Exact Quote for This Load on WhatsApp'}</a>
      </div>
      <p class="v-roi-note" style="margin-top:10px;">
        ${IS_BN
          ? '*আনুমানিক হিসাব (৮৫% ইনভার্টার ও ব্যাটারি দক্ষতা ধরে)। প্রকৃত কম্প্রেসার স্টার্টআপ লোড, সোলার প্যানেল সাইজ ও ব্যাটারি ক্ষমতা ফ্রি সাইট সার্ভের পর চূড়ান্ত করা হবে।'
          : '*Illustrative sizing estimate (assuming ~85% usable battery & inverter efficiency). Actual compressor surge, roof area, and exact LiFePO4 battery bank are confirmed during free site survey.'}
      </p>
    `;

    const itemsWrap = root.querySelector('[data-app-items]');
    const hoursWrap = root.querySelector('[data-app-hours]');
    const outWatts = root.querySelector('[data-out-watts]');
    const outInv = root.querySelector('[data-out-inv]');
    const outKwh = root.querySelector('[data-out-kwh]');
    const waLink = root.querySelector('[data-app-wa]');

    ITEMS.forEach((it) => {
      const card = document.createElement('div');
      card.className = 'v-app-item';
      card.innerHTML = `
        <div><strong>${IS_BN ? it.bn : it.en}</strong><small>${it.watts} W / ${IS_BN ? 'প্রতিটি' : 'each'}</small></div>
        <div class="v-app-ctrl">
          <button type="button" data-act="dec" aria-label="Decrease ${it.en}">−</button>
          <span data-qty>${state[it.id]}</span>
          <button type="button" data-act="inc" aria-label="Increase ${it.en}">+</button>
        </div>
      `;
      const qtyEl = card.querySelector('[data-qty]');
      card.querySelector('[data-act="dec"]').addEventListener('click', () => {
        state[it.id] = Math.max(0, state[it.id] - 1);
        qtyEl.textContent = String(state[it.id]);
        update();
      });
      card.querySelector('[data-act="inc"]').addEventListener('click', () => {
        state[it.id] = Math.min(it.max, state[it.id] + 1);
        qtyEl.textContent = String(state[it.id]);
        update();
      });
      itemsWrap.appendChild(card);
    });

    [2, 4, 6, 8].forEach((h) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = IS_BN ? `${h} ঘণ্টা` : `${h} Hours`;
      if (h === hours) btn.classList.add('active');
      btn.addEventListener('click', () => {
        hours = h;
        hoursWrap.querySelectorAll('button').forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        update();
      });
      hoursWrap.appendChild(btn);
    });

    function update() {
      let totalW = 0;
      const summary = [];
      ITEMS.forEach((it) => {
        const q = state[it.id] || 0;
        if (q > 0) {
          totalW += q * it.watts;
          summary.push(`${IS_BN ? it.bn : it.en} x${q}`);
        }
      });
      const rawKwh = (totalW * hours) / 1000;
      const reqBatteryKwh = rawKwh / 0.85;
      const invKw = totalW <= 2500 ? '5 kW' : (totalW <= 6500 ? '10 kW' : '15–20 kW');
      const batLabel = reqBatteryKwh <= 4.5 ? '5 kWh' : (reqBatteryKwh <= 9.5 ? '10 kWh' : `${Math.ceil(reqBatteryKwh / 5) * 5} kWh`);

      outWatts.textContent = `${totalW.toLocaleString('en-US')} W`;
      outInv.textContent = invKw;
      outKwh.textContent = `${reqBatteryKwh.toFixed(1)} kWh (${IS_BN ? 'প্রস্তাবিত' : 'rec.'} ${batLabel})`;

      const waNum = (window.WELLCO_TRACKING && window.WELLCO_TRACKING.whatsappNumber) || '8801352424213';
      const msg = IS_BN
        ? `আসসালামু আলাইকুম Wellco BD, আমার বাসার লোডশেডিং ব্যাকআপের হিসাব:\n• যন্ত্রপাতি: ${summary.join(', ')}\n• ব্যাকআপ সময়: ${hours} ঘণ্টা\n• চলমান লোড: ${totalW} W (প্রস্তাবিত ${invKw} হাইব্রিড + ${batLabel} LiFePO4 ব্যাটারি)\nঅনুগ্রহ করে ইনস্টলেশনসহ কোটেশন দিন।`
        : `Hello Wellco BD, here is my Home Hybrid Backup requirement:\n• Appliances: ${summary.join(', ')}\n• Backup Duration: ${hours} hours\n• Est. Load: ${totalW} W (Suggested ${invKw} Hybrid + ${batLabel} LiFePO4)\nPlease share an indicative quotation & site survey schedule.`;
      waLink.href = `https://wa.me/${waNum}?text=${encodeURIComponent(msg)}`;
    }

    update();
  }

  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-appliance-selector]').forEach(mount);
  });
})();
