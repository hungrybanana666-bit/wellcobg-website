// Apple / Awwwards-grade WebP Canvas Scroll-Scrubbing Engine
// Unified Lenis + GSAP ScrollTrigger ticker (zero mouse-wheel micro-stutters)
(function () {
  const canvas = document.getElementById('scroll-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d', { alpha: false });

  const loaderEl = document.getElementById('preloader');
  const loaderBar = document.getElementById('loader-bar');
  const loaderPct = document.getElementById('loader-pct');
  const progressBar = document.getElementById('scroll-progress-bar');
  const hudChapter = document.getElementById('hud-chapter');

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const manifestUrl = 'assets/frames/manifest.json';

  let frames = [];
  let frameCount = 0;
  let currentFrame = 0;
  let posterImg = null;
  let useSequence = false;

  function resizeCanvas() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(window.innerWidth * dpr);
    canvas.height = Math.floor(window.innerHeight * dpr);
    canvas.style.width = window.innerWidth + 'px';
    canvas.style.height = window.innerHeight + 'px';
    drawCurrent();
  }

  function drawCover(img, zoom = 1.0, panY = 0) {
    if (!img || !img.complete || !img.naturalWidth) return;
    const cw = canvas.width;
    const ch = canvas.height;
    const iw = img.naturalWidth;
    const ih = img.naturalHeight;
    const scale = Math.max(cw / iw, ch / ih) * zoom;
    const dw = iw * scale;
    const dh = ih * scale;
    const dx = (cw - dw) / 2;
    const dy = (ch - dh) / 2 + panY * ch * 0.04;
    ctx.fillStyle = '#060d1a';
    ctx.fillRect(0, 0, cw, ch);
    ctx.drawImage(img, dx, dy, dw, dh);
  }

  function drawCurrent(scrollProg = 0) {
    if (useSequence && frames[currentFrame] && frames[currentFrame].complete) {
      drawCover(frames[currentFrame], 1.0, 0);
    } else if (posterImg && posterImg.complete) {
      // Smooth fallback zoom/pan if reduced-motion or sequence not yet loaded
      drawCover(posterImg, 1.04 + scrollProg * 0.14, (scrollProg - 0.5) * -1);
    }
  }

  function hideLoader() {
    if (loaderEl) loaderEl.classList.add('hidden');
  }

  function updateHud(prog) {
    if (progressBar) progressBar.style.width = (prog * 100).toFixed(2) + '%';
    if (!hudChapter) return;
    const chapters = [
      '01 / AERIAL SOLAR OVERVIEW',
      '02 / MEP & SOLAR EPC',
      '03 / AFTER-SALES & 25-YR SLA',
      '04 / PROVEN PROJECTS',
      '05 / DHAKA HQ & CONTACT',
    ];
    const idx = Math.min(chapters.length - 1, Math.floor(prog * chapters.length));
    hudChapter.textContent = chapters[idx];
  }

  function initScrollEngine() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      window.addEventListener('scroll', () => {
        const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
        const prog = Math.min(1, Math.max(0, window.scrollY / max));
        if (useSequence) currentFrame = Math.min(frameCount - 1, Math.round(prog * (frameCount - 1)));
        drawCurrent(prog);
        updateHud(prog);
      }, { passive: true });
      return;
    }

    gsap.registerPlugin(ScrollTrigger);

    // Unified Lenis + GSAP ticker (Awwwards standard)
    if (typeof Lenis !== 'undefined' && !reducedMotion) {
      const lenis = new Lenis({
        lerp: 0.085,
        wheelMultiplier: 1.0,
        smoothTouch: false,
      });
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add((time) => {
        lenis.raf(time * 1000);
      });
      gsap.ticker.lagSmoothing(0);
      window.__lenis = lenis;
    }

    // Smooth scrub across full document height
    const state = { progress: 0 };
    gsap.to(state, {
      progress: 1,
      ease: 'none',
      scrollTrigger: {
        trigger: document.body,
        start: 'top top',
        end: 'bottom bottom',
        scrub: 0.55,
        invalidateOnRefresh: true,
      },
      onUpdate: () => {
        const p = state.progress;
        if (useSequence && frameCount > 1) {
          const next = Math.min(frameCount - 1, Math.max(0, Math.round(p * (frameCount - 1))));
          if (next !== currentFrame) {
            currentFrame = next;
            drawCurrent(p);
          }
        } else {
          drawCurrent(p);
        }
        updateHud(p);
      },
    });

    // Also sync on direct window scroll (programmatic jumps / mobile touch)
    window.addEventListener('scroll', () => {
      const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      const p = Math.min(1, Math.max(0, window.scrollY / max));
      if (useSequence && frameCount > 1) {
        const next = Math.min(frameCount - 1, Math.max(0, Math.round(p * (frameCount - 1))));
        if (next !== currentFrame) {
          currentFrame = next;
          drawCurrent(p);
        }
      }
      updateHud(p);
    }, { passive: true });

    // Subtle reveal animations for cards
    gsap.utils.toArray('.reveal').forEach((el) => {
      gsap.from(el, {
        y: 30,
        opacity: 0,
        duration: 0.75,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: el,
          start: 'top 86%',
          once: true,
        },
      });
    });
  }

  // Load poster immediately for instant First Contentful Paint
  posterImg = new Image();
  posterImg.src = 'assets/img/hero_poster.webp';
  posterImg.onload = () => {
    resizeCanvas();
  };

  window.addEventListener('resize', resizeCanvas);
  resizeCanvas();

  if (reducedMotion) {
    hideLoader();
    initScrollEngine();
    return;
  }

  // Try loading WebP frame sequence manifest generated from Google Flow video
  fetch(manifestUrl)
    .then((r) => (r.ok ? r.json() : null))
    .then((data) => {
      if (!data || !Array.isArray(data.frames) || data.frames.length < 10) {
        hideLoader();
        initScrollEngine();
        return;
      }
      frameCount = data.frames.length;
      useSequence = true;
      let loaded = 0;
      const unlockThreshold = Math.min(frameCount, 24); // Unlock page fast after first 24 frames!
      let unlocked = false;

      data.frames.forEach((src, i) => {
        const img = new Image();
        img.decoding = 'async';
        img.src = src;
        img.onload = img.onerror = () => {
          loaded++;
          const pct = Math.min(100, Math.round((loaded / unlockThreshold) * 100));
          if (!unlocked && loaderBar) loaderBar.style.width = pct + '%';
          if (!unlocked && loaderPct) loaderPct.textContent = 'LOADING 3D EXPERIENCE · ' + pct + '%';
          if (i === 0) drawCurrent(0);
          if (!unlocked && loaded >= unlockThreshold) {
            unlocked = true;
            hideLoader();
            initScrollEngine();
          }
        };
        frames[i] = img;
      });

      // Safety timeout so loader never hangs on slow mobile networks
      setTimeout(() => {
        if (!unlocked) {
          unlocked = true;
          hideLoader();
          initScrollEngine();
        }
      }, 4500);
    })
    .catch(() => {
      hideLoader();
      initScrollEngine();
    });
})();
