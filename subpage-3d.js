// Wellco BD — Lightweight Progressive Looping 3D Aerial Canvas Banner for Subpages & Blog
// Static WebP poster on mobile & Save-Data connections; streams 35 frames on desktop after idle/interaction.
(function () {
  const canvas = document.querySelector('.sub-hero-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d', { alpha: false });
  const base = canvas.dataset.framesBase || 'assets/frames/';
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const saveData = !!(navigator.connection && navigator.connection.saveData);
  const isMobile = window.innerWidth < 768;

  canvas.width = 1280;
  canvas.height = 720;

  if (reducedMotion || saveData || isMobile) return;

  let started = false;
  let revealed = false;

  function startSequence() {
    if (started) return;
    started = true;

    const step = 4; // 35 frames Desktop
    const indices = [];
    for (let i = 1; i <= 140; i += step) indices.push(i);

    const imgs = new Array(indices.length);
    let loaded = 0;
    let cursor = 0;
    const batchSize = 4;

    function loadBatch() {
      const end = Math.min(cursor + batchSize, indices.length);
      let rem = end - cursor;
      if (rem <= 0) return;

      for (let idx = cursor; idx < end; idx++) {
        const frameIdx = idx;
        const frameNum = indices[frameIdx];
        const img = new Image();
        img.decoding = 'async';
        img.onload = img.onerror = () => {
          if (img.naturalWidth) {
            imgs[frameIdx] = img;
            loaded++;
          }
          rem--;
          if (rem === 0 && cursor < indices.length) {
            if ('requestIdleCallback' in window) {
              requestIdleCallback(loadBatch, { timeout: 300 });
            } else {
              setTimeout(loadBatch, 50);
            }
          }
        };
        img.src = `${base}frame_${String(frameNum).padStart(3, '0')}.webp`;
      }
      cursor = end;
    }

    loadBatch();

    let pos = 0;
    let dir = 1;
    let lastTick = 0;

    function tick(ts) {
      if (loaded >= 5 && ts - lastTick >= 95) {
        lastTick = ts;
        const img = imgs[pos];
        if (img && img.complete && img.naturalWidth) {
          ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
          if (!revealed) {
            revealed = true;
            canvas.style.opacity = '1';
          }
        }
        pos += dir;
        if (pos >= indices.length - 1) { pos = indices.length - 1; dir = -1; }
        else if (pos <= 0) { pos = 0; dir = 1; }
      }
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  const triggerOnce = () => {
    window.removeEventListener('scroll', triggerOnce);
    window.removeEventListener('pointerdown', triggerOnce);
    window.removeEventListener('touchstart', triggerOnce);
    startSequence();
  };
  window.addEventListener('scroll', triggerOnce, { passive: true, once: true });
  window.addEventListener('pointerdown', triggerOnce, { passive: true, once: true });
  window.addEventListener('touchstart', triggerOnce, { passive: true, once: true });

  window.addEventListener('load', () => {
    setTimeout(() => {
      if ('requestIdleCallback' in window) {
        requestIdleCallback(startSequence, { timeout: 1500 });
      } else {
        startSequence();
      }
    }, 4500);
  }, { once: true });
})();
