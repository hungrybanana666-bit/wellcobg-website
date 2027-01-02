// Virya Edition UI: Scrolled Header + Filter Pills (Projects / Products / Blog) + Smooth Scroll + Lightbox
// 100% English + Bangla crawlable routing (zero Chinese strings)
(function () {
  const header = document.getElementById('virya-header');
  if (header && !header.dataset.staticHeader) {
    const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 60);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // Mobile Hamburger Menu (<= 1080px) — auto-built from page's exact .v-nav links (EN or বাংলা)
  if (header) {
    const nav = header.querySelector('.v-nav');
    const rightSlot = header.querySelector('.v-header-right');
    if (nav && rightSlot && !header.querySelector('.v-menu-btn')) {
      const isBn = (document.documentElement.lang || '').toLowerCase().startsWith('bn');
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'v-menu-btn';
      btn.setAttribute('aria-label', isBn ? 'মেনু খুলুন' : 'Toggle navigation menu');
      btn.setAttribute('aria-expanded', 'false');
      btn.innerHTML = '<span></span><span></span><span></span>';
      rightSlot.appendChild(btn);

      const backdrop = document.createElement('div');
      backdrop.className = 'v-mobile-backdrop';

      const drawer = document.createElement('div');
      drawer.className = 'v-mobile-drawer';
      drawer.setAttribute('role', 'dialog');
      drawer.setAttribute('aria-label', isBn ? 'মোবাইল নেভিগেশন' : 'Mobile Navigation');

      const mNav = document.createElement('nav');
      nav.querySelectorAll('a').forEach((origLink) => {
        const a = document.createElement('a');
        a.href = origLink.getAttribute('href') || '#';
        a.textContent = origLink.textContent.trim();
        a.addEventListener('click', () => setOpen(false));
        mNav.appendChild(a);
      });
      drawer.appendChild(mNav);

      const ctaWrap = document.createElement('div');
      ctaWrap.className = 'v-mobile-drawer-cta';
      const waLink = document.createElement('a');
      waLink.href = 'https://wa.me/8801352424213?text=Hello%20Wellco%20BD%2C%20I%20would%20like%20a%20solar%20quote%20in%20Bangladesh.';
      waLink.target = '_blank';
      waLink.rel = 'noopener';
      waLink.textContent = isBn ? 'হোয়াটসঅ্যাপ +880 1352-424213' : 'WhatsApp +880 1352-424213';
      ctaWrap.appendChild(waLink);
      drawer.appendChild(ctaWrap);

      document.body.appendChild(backdrop);
      document.body.appendChild(drawer);

      function setOpen(open) {
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
        drawer.classList.toggle('open', open);
        backdrop.classList.toggle('open', open);
      }
      btn.addEventListener('click', () => setOpen(!drawer.classList.contains('open')));
      backdrop.addEventListener('click', () => setOpen(false));
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
    }
  }

  // Filter Pills (works for Projects, Products, and Blog Hub cards)
  const filterBtns = document.querySelectorAll('.v-filter-btn');
  const filterItems = document.querySelectorAll('[data-cat]');
  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const cat = btn.dataset.filter;
      filterBtns.forEach((b) => b.classList.toggle('active', b === btn));
      filterItems.forEach((card) => {
        const cats = (card.dataset.cat || '').split(/\s+/);
        const match = cat === 'all' || cats.includes(cat);
        card.classList.toggle('is-hidden', !match);
      });
      if (typeof ScrollTrigger !== 'undefined') ScrollTrigger.refresh();
    });
  });

  // Smooth anchor links
  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      const href = a.getAttribute('href');
      if (!href || href === '#') return;
      const target = document.querySelector(href);
      if (!target) return;
      e.preventDefault();
      if (window.__lenis) window.__lenis.scrollTo(target, { offset: -70 });
      else target.scrollIntoView({ behavior: 'smooth' });
    });
  });

  // Project Lightbox
  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lb-img');
  const lbCap = document.getElementById('lb-cap');
  const lbClose = document.getElementById('lb-close');
  document.querySelectorAll('.v-proj').forEach((card) => {
    card.addEventListener('click', (e) => {
      if (e.target.closest('a')) return;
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
