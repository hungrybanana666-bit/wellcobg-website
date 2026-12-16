// Árstraumur-inspired Generative Ambient Audio Engine + Minimal Onboard Audio Dock
// 100% original Web Audio API slow-evolving cosmic/architectural pads (zero external audio files, zero copyright risk)
(function () {
  const playBtn = document.getElementById('pd-play');
  const expandBtn = document.getElementById('pd-expand');
  const panel = document.getElementById('pd-panel');
  const dock = document.getElementById('pdock');
  const titleEl = document.getElementById('pd-title');
  const volSlider = document.getElementById('pd-vol');
  const vuCanvas = document.getElementById('pd-vu');
  const vuCtx = vuCanvas ? vuCanvas.getContext('2d') : null;
  const trackBtns = Array.from(document.querySelectorAll('.pd-track'));

  if (!playBtn || !dock) return;

  const TRACKS = [
    {
      name: 'SOLAR HORIZON · AMBIENT',
      chords: [
        [130.81, 164.81, 196.00, 246.94, 293.66], // Cmaj9
        [110.00, 164.81, 196.00, 261.63, 329.63], // Am9
        [174.61, 220.00, 261.63, 329.63, 392.00], // Fmaj9
        [146.83, 196.00, 246.94, 293.66, 392.00], // G6/D
      ],
      cutoff: 680,
      tempoMs: 7500,
    },
    {
      name: 'DHAKA TWILIGHT · PAD',
      chords: [
        [116.54, 174.61, 220.00, 261.63, 349.23], // Bbmaj9
        [98.00, 146.83, 196.00, 233.08, 293.66],  // Gm9
        [130.81, 196.00, 233.08, 293.66, 349.23], // Cm9
        [174.61, 220.00, 261.63, 311.13, 392.00], // F9sus
      ],
      cutoff: 540,
      tempoMs: 8500,
    },
    {
      name: 'CLEAN GRID PULSE · MINIMAL',
      chords: [
        [146.83, 220.00, 277.18, 329.63, 440.00], // Dmaj9
        [123.47, 185.00, 220.00, 293.66, 369.99], // Bm9
        [196.00, 246.94, 293.66, 369.99, 440.00], // Gmaj9
        [164.81, 220.00, 277.18, 329.63, 415.30], // A6/E
      ],
      cutoff: 820,
      tempoMs: 6800,
    },
  ];

  let ctx = null;
  let masterGain = null;
  let filter = null;
  let analyser = null;
  let isPlaying = false;
  let trackIdx = 0;
  let chordIdx = 0;
  let chordTimer = null;
  let activeNodes = [];
  let vuRaf = null;

  function createImpulseResponse(audioCtx, duration = 3.2, decay = 2.6) {
    const rate = audioCtx.sampleRate;
    const length = Math.floor(rate * duration);
    const impulse = audioCtx.createBuffer(2, length, rate);
    for (let ch = 0; ch < 2; ch++) {
      const data = impulse.getChannelData(ch);
      for (let i = 0; i < length; i++) {
        data[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / length, decay);
      }
    }
    return impulse;
  }

  function initAudio() {
    if (ctx) return;
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    ctx = new AudioCtx();

    masterGain = ctx.createGain();
    masterGain.gain.value = 0.0001;

    filter = ctx.createBiquadFilter();
    filter.type = 'lowpass';
    filter.frequency.value = TRACKS[trackIdx].cutoff;
    filter.Q.value = 0.8;

    const convolver = ctx.createConvolver();
    convolver.buffer = createImpulseResponse(ctx, 3.6, 2.8);

    const wetGain = ctx.createGain();
    wetGain.gain.value = 0.58;
    const dryGain = ctx.createGain();
    dryGain.gain.value = 0.42;

    analyser = ctx.createAnalyser();
    analyser.fftSize = 64;

    filter.connect(dryGain);
    filter.connect(convolver);
    convolver.connect(wetGain);
    dryGain.connect(masterGain);
    wetGain.connect(masterGain);
    masterGain.connect(analyser);
    analyser.connect(ctx.destination);
  }

  function stopVoices() {
    const now = ctx ? ctx.currentTime : 0;
    activeNodes.forEach(({ osc, gain }) => {
      try {
        gain.gain.cancelScheduledValues(now);
        gain.gain.setTargetAtTime(0.0001, now, 0.8);
        osc.stop(now + 2.2);
      } catch (_) {}
    });
    activeNodes = [];
  }

  function playChord() {
    if (!ctx || !isPlaying) return;
    const track = TRACKS[trackIdx];
    const freqs = track.chords[chordIdx % track.chords.length];
    chordIdx++;

    stopVoices();
    const now = ctx.currentTime;
    filter.frequency.setTargetAtTime(track.cutoff + Math.sin(chordIdx) * 140, now, 2.5);

    freqs.forEach((f, idx) => {
      // Pair slightly detuned sine + triangle oscillators for lush analog pad warmth
      [
        { type: 'sine', detune: -4 + idx * 1.5, level: 0.14 },
        { type: 'triangle', detune: 5 - idx * 1.2, level: 0.055 },
      ].forEach((cfg) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = cfg.type;
        osc.frequency.value = idx === 0 ? f * 0.5 : f; // warm sub-bass root
        osc.detune.value = cfg.detune;
        gain.gain.setValueAtTime(0.0001, now);
        gain.gain.exponentialRampToValueAtTime(cfg.level, now + 2.4);
        osc.connect(gain);
        gain.connect(filter);
        osc.start(now);
        activeNodes.push({ osc, gain });
      });
    });
  }

  function drawVu() {
    if (!vuCtx) return;
    vuCtx.clearRect(0, 0, vuCanvas.width, vuCanvas.height);
    const bars = 4;
    const bw = 3;
    const gap = 3;
    const t = performance.now() * 0.004;

    let data = null;
    if (isPlaying && analyser) {
      data = new Uint8Array(analyser.frequencyBinCount);
      analyser.getByteFrequencyData(data);
    }

    for (let i = 0; i < bars; i++) {
      let h = 2;
      if (isPlaying) {
        const raw = data ? data[i * 2 + 1] / 255 : 0.4;
        const wave = 0.25 + 0.75 * Math.abs(Math.sin(t + i * 1.1));
        h = Math.max(3, Math.min(14, Math.round((raw * 0.7 + wave * 0.5) * 14)));
      }
      vuCtx.fillStyle = isPlaying ? '#8fc7a4' : '#5c6470';
      vuCtx.fillRect(i * (bw + gap) + 1, 15 - h, bw, h);
    }
    if (isPlaying) {
      vuRaf = requestAnimationFrame(drawVu);
    }
  }

  function startAudio() {
    initAudio();
    if (ctx.state === 'suspended') ctx.resume();
    isPlaying = true;
    const vol = volSlider ? parseFloat(volSlider.value) : 0.45;
    masterGain.gain.cancelScheduledValues(ctx.currentTime);
    masterGain.gain.setTargetAtTime(vol * 0.55, ctx.currentTime, 0.6);
    dock.classList.add('is-playing');
    playBtn.textContent = '❚❚';
    playBtn.setAttribute('aria-label', 'Pause ambient audio');
    playChord();
    clearInterval(chordTimer);
    chordTimer = setInterval(playChord, TRACKS[trackIdx].tempoMs);
    drawVu();
  }

  function pauseAudio() {
    isPlaying = false;
    clearInterval(chordTimer);
    if (vuRaf) cancelAnimationFrame(vuRaf);
    if (ctx && masterGain) {
      masterGain.gain.cancelScheduledValues(ctx.currentTime);
      masterGain.gain.setTargetAtTime(0.0001, ctx.currentTime, 0.35);
    }
    stopVoices();
    dock.classList.remove('is-playing');
    playBtn.textContent = '▶';
    playBtn.setAttribute('aria-label', 'Play ambient audio');
    drawVu();
  }

  playBtn.addEventListener('click', () => {
    if (isPlaying) pauseAudio();
    else startAudio();
  });

  if (expandBtn && panel) {
    expandBtn.addEventListener('click', () => {
      const open = panel.classList.toggle('open');
      expandBtn.textContent = open ? '▾' : '▴';
    });
  }

  if (volSlider) {
    volSlider.addEventListener('input', () => {
      if (ctx && masterGain && isPlaying) {
        masterGain.gain.setTargetAtTime(parseFloat(volSlider.value) * 0.55, ctx.currentTime, 0.1);
      }
    });
  }

  trackBtns.forEach((btn, idx) => {
    btn.addEventListener('click', () => {
      trackIdx = idx;
      chordIdx = 0;
      trackBtns.forEach((b, j) => b.classList.toggle('active', j === idx));
      if (titleEl) titleEl.textContent = TRACKS[idx].name;
      if (isPlaying) {
        clearInterval(chordTimer);
        playChord();
        chordTimer = setInterval(playChord, TRACKS[trackIdx].tempoMs);
      } else {
        startAudio();
      }
    });
  });

  drawVu();
})();
