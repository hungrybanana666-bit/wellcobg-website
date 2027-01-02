// Pinned Hero Runway WebP Canvas Scroll-Scrubbing Engine (faers.tech + Apple standard)
// Smart Progressive Loading: instant hero_poster.webp LCP first, then streams frames
// in small batches after interaction or idle (140 frames Desktop, 35 sampled frames Mobile).
(function () {
  const canvas = document.getElementById('scroll-canvas');
  const runway = document.getElementById('hero-runway');
  if (!canvas || !runway) return;
  const ctx = canvas.getContext('2d', { alpha: false });

  const loaderEl = document.getElementById('preloader');
  const progressBar = document.getElementById('scroll-progress-bar');
  const frameReadout = document.getElementById('frame-readout');

  const rootPrefix = canvas.dataset.rootPrefix || '';
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isMobile = window.innerWidth < 768;
  const manifestUrl = rootPrefix + 'assets/frames/manifest.json';

  let frames = [];
  let frameCount = 0;
  let currentFrame = 0;
  let useSequence = false;
  let sequenceStarted = false;
  let canvasRevealed = false;

  if (loaderEl) loaderEl.classList.add('hidden');

  canvas.width = 1280;
  canvas.height = 720;

  function drawCurrent() {
    if (useSequence && frames[currentFrame] && frames[currentFrame].complete && frames[currentFrame].naturalWidth) {
      ctx.drawImage(frames[currentFrame], 0, 0, canvas.width, canvas.height);
      if (!canvasRevealed) {
        canvasRevealed = true;
        canvas.style.opacity = '1';
      }
      if (frameReadout) {
        const f = String(currentFrame + 1).padStart(3, '0');
        const tot = String(frameCount).padStart(3, '0');
        frameReadout.textContent = `3D AERIAL SEQUENCE · ${f} / ${tot}`;
      }
    }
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
        drawCurrent();
      }
    }
  }

  function initScrollEngine() {
    window.addEventListener('scroll', syncByScroll, { passive: true });

    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
      return;
    }

    gsap.registerPlugin(ScrollTrigger);

    if (typeof Lenis !== 'undefined' && !reducedMotion && !isMobile) {
      const lenis = new Lenis({
        lerp: 0.16,
        wheelMultiplier: 1.35,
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

    gsap.utils.toArray('.reveal').forEach((el) => {
      gsap.from(el, {
        y: 22,
        opacity: 0,
        duration: 0.65,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: el,
          start: 'top 90%',
          once: true,
        },
      });
    });
  }

  function startFrameStreaming() {
    if (sequenceStarted || reducedMotion) return;
    sequenceStarted = true;

    fetch(manifestUrl)
      .then((r) => (r.ok ? r.json() : null))
      .then((data) => {
        if (!data || !Array.isArray(data.frames) || data.frames.length < 10) return;

        // Desktop: all 140 frames; Mobile: 35 sampled frames (every 4th)
        const selected = isMobile
          ? data.frames.filter((_, idx) => idx % 4 === 0)
          : data.frames;

        frameCount = selected.length;
        frames = new Array(frameCount);
        useSequence = true;

        // Progressive batch loader (6 frames per batch) to keep main thread TBT at 0ms
        const batchSize = 6;
        let cursor = 0;

        function loadBatch() {
          const end = Math.min(cursor + batchSize, frameCount);
          let remaining = end - cursor;
          if (remaining <= 0) return;

          for (let i = cursor; i < end; i++) {
            const idx = i;
            const img = new Image();
            img.decoding = 'async';
            img.onload = img.onerror = () => {
              if (idx === currentFrame || (idx === 0 && !canvasRevealed)) {
                drawCurrent();
              }
              remaining--;
              if (remaining === 0 && cursor < frameCount) {
                const next = () => loadBatch();
                if ('requestIdleCallback' in window) {
                  requestIdleCallback(next, { timeout: 300 });
                } else {
                  setTimeout(next, 40);
                }
              }
            };
            img.src = rootPrefix + selected[idx];
            frames[idx] = img;
          }
          cursor = end;
        }

        loadBatch();
      })
      .catch(() => {});
  }

  // Initialize scroll engine immediately (non-blocking)
  initScrollEngine();

  if (!reducedMotion) {
    const triggerOnce = () => {
      window.removeEventListener('scroll', triggerOnce);
      window.removeEventListener('wheel', triggerOnce);
      window.removeEventListener('touchstart', triggerOnce);
      window.removeEventListener('pointerdown', triggerOnce);
      startFrameStreaming();
    };
    window.addEventListener('scroll', triggerOnce, { passive: true, once: true });
    window.addEventListener('wheel', triggerOnce, { passive: true, once: true });
    window.addEventListener('touchstart', triggerOnce, { passive: true, once: true });
    window.addEventListener('pointerdown', triggerOnce, { passive: true, once: true });

    window.addEventListener('load', () => {
      setTimeout(() => {
        if ('requestIdleCallback' in window) {
          requestIdleCallback(startFrameStreaming, { timeout: 1500 });
        } else {
          startFrameStreaming();
        }
      }, 4500);
    }, { once: true });
  }
})();
