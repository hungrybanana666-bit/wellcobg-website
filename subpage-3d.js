// Wellco BD — Lightweight Looping 3D Aerial Canvas Banner for Subpages & Blog
// Uses sampled frames from our 140-frame Google Flow 3D solar factory sequence
(function () {
  const canvas = document.querySelector('.sub-hero-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d', { alpha: false });
  const base = canvas.dataset.framesBase || 'assets/frames/';
  const posterSrc = canvas.dataset.poster || 'assets/img/hero_poster.webp';

  canvas.width = 1280;
  canvas.height = 720;

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const poster = new Image();
  poster.src = posterSrc;
  poster.onload = () => ctx.drawImage(poster, 0, 0, canvas.width, canvas.height);

  if (reducedMotion) return;

  // Sample 35 smooth frames (every 4th frame of 1..140) for fast load & fluid motion
  const indices = [];
  for (let i = 1; i <= 140; i += 4) indices.push(i);

  const imgs = new Array(indices.length);
  let loaded = 0;

  indices.forEach((frameNum, idx) => {
    const img = new Image();
    img.src = `${base}frame_${String(frameNum).padStart(3, '0')}.webp`;
    img.onload = () => {
      imgs[idx] = img;
      loaded++;
    };
  });

  let pos = 0;
  let dir = 1;
  let lastTick = 0;

  function tick(ts) {
    if (loaded >= 6 && ts - lastTick >= 85) {
      lastTick = ts;
      const img = imgs[pos];
      if (img && img.complete) {
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      }
      pos += dir;
      if (pos >= indices.length - 1) { pos = indices.length - 1; dir = -1; }
      else if (pos <= 0) { pos = 0; dir = 1; }
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();
