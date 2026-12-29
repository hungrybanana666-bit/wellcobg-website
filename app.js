// Virya Edition UI: Scrolled Header + 3-Way Language Toggle (EN / বাংলা / 中文) + Project Filter + Lightbox
(function () {
  const header = document.getElementById('virya-header');
  if (header) {
    const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 60);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // Multilingual EN / বাংলা (Bangla) / 中文 Dictionary
  const dict = {
    bn: {
      nav_cap: 'সমাধানসমূহ',
      nav_roi: 'ROI ক্যালকুলেটর',
      nav_after: 'ওয়ারেন্টি ও O&M',
      nav_proj: 'প্রকল্পসমূহ',
      nav_faq: 'প্রশ্নোত্তর',
      nav_contact: 'যোগাযোগ',
      btn_wa: 'হোয়াটসঅ্যাপ →',
      btn_pdf: '২৪-পৃষ্ঠার কোম্পানি প্রোফাইল (PDF) ↓',
      hero_badge: 'ওয়েলকো বিডি ইলেক্ট্রোমেকানিক্যাল কোং লিঃ · ঢাকা, বাংলাদেশ',
      hero_h1_a: 'বাংলাদেশের শিল্প ও বাসার জন্য',
      hero_h1_b: 'নির্ভরযোগ্য সোলার ও MEP সমাধান।',
      hero_lead: 'গার্মেন্টস ফ্যাক্টরি সোলার EPC, বিল্ডিং MEP, সোলার স্ট্রিট লাইট এবং হোম/ফার্মহাউস সোলার — ঢাকায় নিবন্ধিত অফিস ও ৪৮-ঘণ্টা অন-সাইট সার্ভিস সাপোর্ট।',
      hero_cta_wa: 'হোয়াটসঅ্যাপে কথা বলুন →',
      hero_cta_roi: 'সোলার ROI হিসাব করুন →',
      hero_cta_pdf: 'কোম্পানি প্রোফাইল (PDF) ↓',
      s1_kicker: '০১ / আমাদের পরিচিতি · বাংলাদেশে নিবন্ধিত',
      s1_title: 'শক্তিশালী ইঞ্জিনিয়ারিং,',
      s1_title_b: 'ঢাকা থেকেই সম্পূর্ণ দায়বদ্ধতা।',
      s1_sub: 'Wellco BD শিল্প কারখানার সোলার PV, এনার্জি স্টোরেজ (BESS), বিল্ডিং MEP, সোলার স্ট্রিট ল্যাম্প এবং হোম সোলার — সব এক ছাদের নিচে সরবরাহ করে।',
      s6_kicker: '০৬ / ঢাকা অফিস ও সরাসরি যোগাযোগ',
      s6_title: 'আমাদের সাথে যুক্ত হোন',
      s6_title_b: '— ফ্রি সাইট সার্ভে ও ROI রিপোর্ট নিন।',
      map_btn: 'গুগল ম্যাপে দেখুন ↗',
    },
    zh: {
      nav_cap: '核心方案',
      nav_roi: 'ROI 测算',
      nav_after: '售后与质保',
      nav_proj: '代表业绩',
      nav_faq: '常见问题',
      nav_contact: '联系我们',
      btn_pdf: '下载 24 页公司简介 (PDF) ↓',
      btn_wa: '联系我们 →',
      hero_badge: '威尔科机电（孟加拉）有限公司 · 孟加拉达卡',
      hero_h1_a: '因地制宜的清洁能源，',
      hero_h1_b: '赋能孟加拉工业与商业。',
      hero_lead: '提供工业厂房屋顶光伏 EPC、建筑机电 MEP、太阳能路灯/广告灯及别墅农庄储能光伏——达卡本地注册，48 小时售后团队驻守。',
      hero_cta_wa: 'WhatsApp 联系 →',
      hero_cta_roi: '测算光伏回本周期 →',
      hero_cta_pdf: '下载 24 页公司简介 (PDF) ↓',
      s1_kicker: '01 / 我们是谁 · 孟加拉本地合法注册',
      s1_title: '双工程引擎，',
      s1_title_b: '扎根达卡、全周期负责。',
      s1_sub: 'Wellco BD 将大型电厂建筑机电底蕴与一线光伏储能 EPC 深度融合，保障制衣厂不停产安全并网、免打孔防漏与国际买家验厂合规。',
      kpi1_v: '4 大产品线', kpi1_l: '工业光伏 · MEP · 路灯 · 户用储能', kpi1_d: '强弱电工业工程底蕴',
      kpi2_v: '一站式 EPC', kpi2_l: '设计 · 采购 · 施工 · 本地运维', kpi2_d: '单一主体全程负责',
      kpi3_v: '3 个国家', kpi3_l: '孟加拉 · 中国 · 老挝交付', kpi3_d: '跨国工程与一线供应链',
      kpi4_v: 'RJSC 正规注册', kpi4_l: '达卡 Baridhara DOHS 总部', kpi4_d: 'C-211045/2026 · DNCC 与 TIN',
      s2_kicker: '02 / 核心专长与六阶段交钥匙交付',
      s2_title: '从结构勘查到并网投运，',
      s2_title_b: '全程不影响制衣厂正常生产。',
      eng1_t: '建筑机电安装 (Building MEP)',
      eng2_t: '光伏与储能系统 EPC (Solar PV & BESS)',
      s3_kicker: '03 / 售后服务、质保与 25 年资产守护',
      s3_title: '长期发电收益无忧，',
      s3_title_b: '由达卡本地工程师团队亲自兑现。',
      s3_sub: '工厂业主无需跨国对接海外厂家。前 24 个月内，Wellco BD 从 Baridhara DOHS 基地免费提供故障排查、拆装更换与原厂质保代办。',
      s4_kicker: '04 / 代表项目业绩',
      s4_title: '经大型燃煤电站',
      s4_title_b: '与 MW 级工业厂房屋顶实绩验证。',
      s5_kicker: '05 / 国际一线合作品牌',
      s5_title: '银行可融资全球一线设备，',
      s5_title_b: '100% 原厂正品与质保认证。',
      s6_kicker: '06 / 达卡办公地址与直连顾问',
      s6_title: '携手共建清洁能源',
      s6_title_b: '——预约免费屋顶勘查与 ROI 测算。',
      map_btn: '在 GOOGLE 地图中打开导航 ↗',
    },
  };

  const LANG_ORDER = ['en', 'bn', 'zh'];
  const LANG_NEXT_LABEL = { en: 'বাংলা', bn: '中文', zh: 'EN' };
  const LANG_HTML = { en: 'en', bn: 'bn', zh: 'zh-CN' };

  let langIdx = 0;
  const enCache = {};
  document.querySelectorAll('[data-i18n]').forEach((el) => {
    enCache[el.dataset.i18n] = el.textContent;
  });

  const langBtn = document.getElementById('lang-toggle');
  if (langBtn) {
    langBtn.addEventListener('click', () => {
      langIdx = (langIdx + 1) % LANG_ORDER.length;
      const code = LANG_ORDER[langIdx];
      langBtn.textContent = LANG_NEXT_LABEL[code];
      document.documentElement.lang = LANG_HTML[code];
      document.querySelectorAll('[data-i18n]').forEach((el) => {
        const key = el.dataset.i18n;
        if (code === 'en') el.textContent = enCache[key] || el.textContent;
        else el.textContent = (dict[code] && dict[code][key]) ? dict[code][key] : (enCache[key] || el.textContent);
      });
    });
  }

  // Virya-Style Project Filter Pills
  const filterBtns = document.querySelectorAll('.v-filter-btn');
  const projCards = document.querySelectorAll('.v-proj');
  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const cat = btn.dataset.filter;
      filterBtns.forEach((b) => b.classList.toggle('active', b === btn));
      projCards.forEach((card) => {
        const match = cat === 'all' || card.dataset.cat === cat;
        card.classList.toggle('is-hidden', !match);
      });
      if (typeof ScrollTrigger !== 'undefined') ScrollTrigger.refresh();
    });
  });

  // Smooth anchor links
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      const target = document.querySelector(a.getAttribute('href'));
      if (!target) return;
      e.preventDefault();
      if (window.__lenis) window.__lenis.scrollTo(target, { offset: -70 });
      else target.scrollIntoView({ behavior: 'smooth' });
    });
  });

  // Lightbox
  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lb-img');
  const lbCap = document.getElementById('lb-cap');
  const lbClose = document.getElementById('lb-close');
  projCards.forEach((card) => {
    card.addEventListener('click', () => {
      const img = card.querySelector('img');
      const title = card.querySelector('h3');
      if (!img || !lb) return;
      lbImg.src = img.src;
      lbCap.textContent = title ? title.textContent : '';
      lb.classList.add('open');
    });
  });
  if (lbClose && lb) {
    lbClose.addEventListener('click', () => lb.classList.remove('open'));
    lb.addEventListener('click', (e) => { if (e.target === lb) lb.classList.remove('open'); });
  }
})();
