// Language Toggle (EN / 中文) + Smooth Anchor Jump + Project Lightbox
(function () {
  const dict = {
    zh: {
      nav_cap: '核心业务',
      nav_flow: '交付流程',
      nav_after: '售后与质保',
      nav_proj: '代表业绩',
      nav_brands: '合作品牌',
      nav_contact: '联系与地图',
      btn_pdf: '下载 24 页公司简介 (PDF)',
      btn_wa: '联系 Dominic',
      hero_badge: '孟加拉达卡 · RJSC 注册号 C-211045/2026',
      hero_h1_a: '工业级能源动力，',
      hero_h1_b: '本地工程全周期掌控。',
      hero_lead: '威尔科机电（孟加拉）有限公司扎根达卡 Baridhara DOHS，为孟加拉大型制衣厂与工业园区提供不停产屋顶光伏并网、全专业建筑机电及本地 48 小时售后运维保障。',
      hero_cta_wa: 'WhatsApp 联系 Dominic Chow',
      hero_cta_pdf: '下载 24 页公司简介 (PDF) ↓',
      scroll_cue: '向下滚动 · 浏览 3D 航拍实景 ↓',
      kpi1_v: '双核心主业', kpi1_l: '建筑机电 + 光伏储能 EPC', kpi1_d: '强弱电底蕴赋能安全并网',
      kpi2_v: '一站式 EPC', kpi2_l: '设计 · 采购 · 施工 · 本地运维', kpi2_d: '全周期交钥匙责任闭环',
      kpi3_v: '3 个国家', kpi3_l: '孟加拉 · 中国 · 老挝交付', kpi3_d: '跨国工程管理与一线供应链',
      kpi4_v: '达卡总部', kpi4_l: 'Baridhara DOHS 本地办公', kpi4_d: '本地工程师与售后响应团队',
      s1_kicker: '01 / 核心业务与孟加拉资质',
      s1_title: '双工程引擎，',
      s1_title_b: '孟加拉本地合法注册与责任闭环。',
      s1_sub: '纯光伏小团队往往不熟悉工厂高压配电与消防验收。Wellco BD 将大型电厂机电经验与一线光伏 EPC 标准融为一体。',
      eng1_t: '建筑机电安装 (Building MEP)',
      eng2_t: '光伏与储能系统 EPC (Solar PV & BESS)',
      s2_kicker: '02 / 系统工程与六阶段 EPC 交付',
      s2_title: '六大受控阶段，',
      s2_title_b: '实现制衣厂不停产安全并网。',
      s2_sub: '采用彩钢瓦免打孔锁边夹具、错峰计划停电接线，并通过连续 7 天性能测试（PR）验证发电出力。',
      s3_kicker: '03 / 售后服务、质保与达卡本地运维',
      s3_title: '25 年资产守护，',
      s3_title_b: '由扎根达卡的本地工程师团队兑现。',
      s3_sub: '工厂客户无需跨国对接海外厂家。前 24 个月内由 Wellco BD 本地团队免费负责故障排查、拆装更换与原厂质保代办。',
      s4_kicker: '04 / 代表项目业绩',
      s4_title: '经大型燃煤电站',
      s4_title_b: '与 MW 级工业厂房屋顶实绩验证。',
      s4_sub: '点击任意实景照片可放大查看。真实跨国工程履历覆盖孟加拉、中国与老挝。',
      s5_kicker: '05 / 国际一线合作品牌',
      s5_title: '银行可融资一线设备，',
      s5_title_b: '从出厂序列号到移交全程可追溯。',
      s6_kicker: '06 / 达卡办公地址与直连顾问',
      s6_title: '预约现场屋顶勘查',
      s6_title_b: '与定制化工厂投资回报（ROI）方案。',
      map_btn: '在 GOOGLE 地图中打开导航 ↗',
    },
  };

  let currentLang = 'en';
  const enCache = {};

  document.querySelectorAll('[data-i18n]').forEach((el) => {
    enCache[el.dataset.i18n] = el.textContent;
  });

  const langBtn = document.getElementById('lang-toggle');
  if (langBtn) {
    langBtn.addEventListener('click', () => {
      currentLang = currentLang === 'en' ? 'zh' : 'en';
      langBtn.textContent = currentLang === 'en' ? '中文' : 'EN';
      document.documentElement.lang = currentLang === 'en' ? 'en' : 'zh-CN';
      document.querySelectorAll('[data-i18n]').forEach((el) => {
        const key = el.dataset.i18n;
        if (currentLang === 'zh' && dict.zh[key]) {
          el.textContent = dict.zh[key];
        } else if (enCache[key]) {
          el.textContent = enCache[key];
        }
      });
    });
  }

  // Smooth anchor links compatible with Lenis
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      const target = document.querySelector(a.getAttribute('href'));
      if (!target) return;
      e.preventDefault();
      if (window.__lenis) {
        window.__lenis.scrollTo(target, { offset: -70 });
      } else {
        target.scrollIntoView({ behavior: 'smooth' });
      }
    });
  });

  // Project Lightbox
  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lb-img');
  const lbCap = document.getElementById('lb-cap');
  const lbClose = document.getElementById('lb-close');

  document.querySelectorAll('.proj-item').forEach((card) => {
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
    lb.addEventListener('click', (e) => {
      if (e.target === lb) lb.classList.remove('open');
    });
  }
})();
