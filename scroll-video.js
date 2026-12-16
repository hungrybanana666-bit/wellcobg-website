// Pinned Hero Runway WebP Canvas Scroll-Scrubbing Engine (faers.tech + Apple standard)
// Scrubs all 140 Google Flow 3D solar factory frames cleanly across the 240vh hero runway!
(function () {
  const canvas = document.getElementById('scroll-canvas');
  const runway = document.getElementById('hero-runway');
  if (!canvas || !runway) return;
  const ctx = canvas.getContext('2d', { alpha: false });

  const loaderEl = document.getElementById('preloader');
  const loaderBar = document.getElementById('loader-bar');
  const loaderPct = document.getElementById('loader-pct');
  const progressBar = document.getElementById('scroll-progress-bar');
  const frameReadout = document.getElementById('frame-readout');

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const manifestUrl = 'assets/frames/manifest.json';

  let frames = [];
  let frameCount = 0;
  let currentFrame = 0;
  let posterImg = null;
  let useSequence = false;

  function resizeCanvas() {
    const rect = canvas.parentElement.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(rect.width * dpr);
    canvas.height = Math.floor(rect.height * dpr);
    drawCurrent();
  }

  function drawCover(img, zoom = 1.0) {
    if (!img || !img.complete || !img.naturalWidth) return;
    const cw = canvas.width;
    const ch = canvas.height;
    const iw = img.naturalWidth;
    const ih = img.naturalHeight;
    const scale = Math.max(cw / iw, ch / ih) * zoom;
    const dw = iw * scale;
    const dh = ih * scale;
    const dx = (cw - dw) / 2;
    const dy = (ch - dh) / 2;
    ctx.fillStyle = '#06080c';
    ctx.fillRect(0, 0, cw, ch);
    ctx.drawImage(img, dx, dy, dw, dh);
  }

  function drawCurrent(heroProg = 0) {
    if (useSequence && frames[currentFrame] && frames[currentFrame].complete) {
      drawCover(frames[currentFrame], 1.0);
    } else if (posterImg && posterImg.complete) {
      drawCover(posterImg, 1.02 + heroProg * 0.12);
    }
    if (frameReadout && useSequence) {
      const f = String(currentFrame + 1).padStart(3, '0');
      const tot = String(frameCount).padStart(3, '0');
      frameReadout.textContent = `3D AERIAL SEQUENCE · ${f} / ${tot}`;
    }
  }

  function hideLoader() {
    if (loaderEl) loaderEl.classList.add('hidden');
  }

  function syncByScroll() {
    const docMax = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const docProg = Math.min(1, Math.max(0, window.scrollY / docMax));
    if (progressBar) progressBar.style.width = (docProg * 100).toFixed(2) + '%';

    const runwayMax = Math.max(1, runway.offsetHeight - window.innerHeight);
    const heroProg = Math.min(1, Math.max(0, window.scrollY / runwayMax));
    if (useSequence && frameCount > 1) {
      const next = Math.min(frameCount - 1, Math.max(0, Math.round(heroProg * (frameCount - 1))));
      if (next !== currentFrame) {
        currentFrame = next;
        drawCurrent(heroProg);
      }
    } else {
      drawCurrent(heroProg);
    }
  }

  function initScrollEngine() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      window.addEventListener('scroll', syncByScroll, { passive: true });
      return;
    }

    gsap.registerPlugin(ScrollTrigger);

    if (typeof Lenis !== 'undefined' && !reducedMotion) {
      const lenis = new Lenis({
        lerp: 0.085,
        wheelMultiplier: 1.0,
        smoothTouch: false,
      });
      lenis.on('scroll', () => {
        ScrollTrigger.update();
        syncByScroll();
      });
      gsap.ticker.add((time) => lenis.raf(time * 1000));
      gsap.ticker.lagSmoothing(0);
      window.__lenis = lenis;
    }

    window.addEventListener('scroll', syncByScroll, { passive: true });

    // Subtle editorial fade-up reveals
    gsap.utils.toArray('.reveal').forEach((el) => {
      gsap.from(el, {
        y: 24,
        opacity: 0,
        duration: 0.7,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: el,
          start: 'top 88%',
          once: true,
        },
      });
    });
  }

  posterImg = new Image();
  posterImg.src = 'assets/img/hero_poster.webp';
  posterImg.onload = resizeCanvas;

  window.addEventListener('resize', resizeCanvas);
  resizeCanvas();

  if (reducedMotion) {
    hideLoader();
    initScrollEngine();
    return;
  }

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
      const unlockThreshold = Math.min(frameCount, 24);
      let unlocked = false;

      data.frames.forEach((src, i) => {
        const img = new Image();
        img.decoding = 'async';
        img.src = src;
        img.onload = img.onerror = () => {
          loaded++;
          const pct = Math.min(100, Math.round((loaded / unlockThreshold) * 100));
          if (!unlocked && loaderBar) loaderBar.style.width = pct + '%';
          if (!unlocked && loaderPct) loaderPct.textContent = `LOADING ${pct}%`;
          if (i === 0) drawCurrent(0);
          if (!unlocked && loaded >= unlockThreshold) {
            unlocked = true;
            hideLoader();
            initScrollEngine();
          }
        };
        frames[i] = img;
      });

      setTimeout(() => {
        if (!unlocked) {
          unlocked = true;
          hideLoader();
          initScrollEngine();
        }
      }, 4200);
    })
    .catch(() => {
      hideLoader();
      initScrollEngine();
    });
})();
