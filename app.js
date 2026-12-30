// Virya Edition UI: Scrolled Header + Filter Pills (Projects / Products / Blog) + Smooth Scroll + Lightbox
// 100% English + Bangla crawlable routing (zero Chinese strings)
(function () {
  const header = document.getElementById('virya-header');
  if (header && !header.dataset.staticHeader) {
    const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 60);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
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
