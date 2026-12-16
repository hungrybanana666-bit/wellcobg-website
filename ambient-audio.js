// Árstraumur-inspired Nordic Felt-Piano & Architectural Ambient Soundscape Engine
// 100% original Web Audio API (zero external MP3 lag, infinite seamless loop, $0 cost)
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
      name: 'SOLAR HORIZON · FELT PIANO',
      mode: 'piano',
      chords: [
        [130.81, 196.00, 246.94, 293.66], // Cmaj9
        [110.00, 164.81, 246.94, 261.63], // Am9
        [174.61, 220.00, 261.63, 329.63], // Fmaj7
        [146.83, 196.00, 246.94, 293.66], // G6/D
      ],
      melody: [523.25, 587.33, 659.25, 783.99, 987.77, 659.25, 587.33, 493.88, 440.00, 523.25],
      cutoff: 760,
      chordMs: 8200,
      noteMs: 1850,
    },
    {
      name: 'DHAKA TWILIGHT · COSMIC PAD',
      mode: 'cosmic',
      chords: [
        [116.54, 174.61, 220.00, 261.63], // Bbmaj9
        [98.00,  146.83, 196.00, 233.08], // Gm7
        [130.81, 196.00, 233.08, 293.66], // Cm9
        [174.61, 220.00, 261.63, 349.23], // Fadd9
      ],
      melody: [466.16, 523.25, 587.33, 698.46, 880.00, 698.46, 587.33],
      cutoff: 540,
      chordMs: 9200,
      noteMs: 2600,
    },
    {
      name: 'CLEAN GRID PULSE · MINIMAL',
      mode: 'pulse',
      chords: [
        [146.83, 220.00, 277.18, 329.63], // Dmaj9
        [123.47, 185.00, 220.00, 293.66], // Bm7
        [196.00, 246.94, 293.66, 369.99], // Gmaj7
        [164.81, 220.00, 277.18, 329.63], // A6/E
      ],
      melody: [587.33, 659.25, 739.99, 880.00, 1108.73, 880.00, 739.99, 659.25],
      cutoff: 920,
      chordMs: 7400,
      noteMs: 1150,
    },
  ];

  let ctx = null;
  let masterGain = null;
  let padBus = null;
  let noteBus = null;
  let padFilter = null;
  let analyser = null;
  let isPlaying = false;
  let trackIdx = 0;
  let chordIdx = 0;
  let noteStep = 0;
  let chordTimer = null;
  let noteTimer = null;
  let activePadNodes = [];
  let vuRaf = null;

  function buildHallImpulse(audioCtx, duration = 4.2, decay = 2.9) {
    const rate = audioCtx.sampleRate;
    const len = Math.floor(rate * duration);
    const buf = audioCtx.createBuffer(2, len, rate);
    for (let ch = 0; ch < 2; ch++) {
      const data = buf.getChannelData(ch);
      let prev = 0;
      for (let i = 0; i < len; i++) {
        // Gentle low-passed reverb tail for warm concert-hall felt-piano acoustics
        const white = (Math.random() * 2 - 1) * Math.pow(1 - i / len, decay);
        prev = prev * 0.65 + white * 0.35;
        data[i] = prev;
      }
    }
    return buf;
  }

  function initAudio() {
    if (ctx) return;
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    ctx = new AudioCtx();

    masterGain = ctx.createGain();
    masterGain.gain.value = 0.0001;

    padFilter = ctx.createBiquadFilter();
    padFilter.type = 'lowpass';
    padFilter.frequency.value = TRACKS[trackIdx].cutoff;
    padFilter.Q.value = 0.7;

    padBus = ctx.createGain();
    padBus.gain.value = 0.55;

    noteBus = ctx.createGain();
    noteBus.gain.value = 0.65;

    const reverb = ctx.createConvolver();
    reverb.buffer = buildHallImpulse(ctx, 4.2, 2.9);

    const wet = ctx.createGain();
    wet.gain.value = 0.64;
    const dry = ctx.createGain();
    dry.gain.value = 0.36;

    // Gentle soft-knee compressor so pads + piano notes sit smoothly together
    const comp = ctx.createDynamicsCompressor();
    comp.threshold.value = -18;
    comp.ratio.value = 3;

    analyser = ctx.createAnalyser();
    analyser.fftSize = 64;

    padBus.connect(padFilter);
    padFilter.connect(dry);
    padFilter.connect(reverb);

    noteBus.connect(dry);
    noteBus.connect(reverb);

    reverb.connect(wet);
    dry.connect(comp);
    wet.connect(comp);
    comp.connect(masterGain);
    masterGain.connect(analyser);
    analyser.connect(ctx.destination);
  }

  function stopPads() {
    const now = ctx ? ctx.currentTime : 0;
    activePadNodes.forEach(({ osc, gain }) => {
      try {
        gain.gain.cancelScheduledValues(now);
        gain.gain.setTargetAtTime(0.0001, now, 0.9);
        osc.stop(now + 2.6);
      } catch (_) {}
    });
    activePadNodes = [];
  }

  function playPadChord() {
    if (!ctx || !isPlaying) return;
    const track = TRACKS[trackIdx];
    const freqs = track.chords[chordIdx % track.chords.length];
    chordIdx++;

    stopPads();
    const now = ctx.currentTime;
    padFilter.frequency.setTargetAtTime(track.cutoff + Math.sin(chordIdx * 0.9) * 160, now, 3.0);

    freqs.forEach((f, idx) => {
      const panner = ctx.createStereoPanner ? ctx.createStereoPanner() : null;
      if (panner) panner.pan.value = (idx - 1.5) * 0.28;

      [
        { type: 'sine', detune: -4.5 + idx * 1.4, level: idx === 0 ? 0.16 : 0.10 },
        { type: 'triangle', detune: 5.0 - idx * 1.1, level: 0.038 },
      ].forEach((cfg) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = cfg.type;
        osc.frequency.value = idx === 0 ? f * 0.5 : f;
        osc.detune.value = cfg.detune;
        gain.gain.setValueAtTime(0.0001, now);
        gain.gain.exponentialRampToValueAtTime(cfg.level, now + 2.8);
        osc.connect(gain);
        if (panner) {
          gain.connect(panner);
          panner.connect(padBus);
        } else {
          gain.connect(padBus);
        }
        osc.start(now);
        activePadNodes.push({ osc, gain });
      });
    });
  }

  function playFeltNote() {
    if (!ctx || !isPlaying) return;
    const track = TRACKS[trackIdx];
    // Natural musical breathing — skip ~22% of beats so it feels human, never robotic
    if (noteStep > 0 && Math.random() < 0.22) {
      noteStep++;
      return;
    }

    const scale = track.melody;
    const idx = (noteStep + Math.floor(Math.random() * 2)) % scale.length;
    const freq = scale[idx];
    noteStep++;

    const now = ctx.currentTime;
    const panner = ctx.createStereoPanner ? ctx.createStereoPanner() : null;
    if (panner) panner.pan.value = (Math.random() * 0.8 - 0.4);

    // Warm felt-piano tone: fundamental sine + soft 2nd harmonic filtered gently
    const toneFilter = ctx.createBiquadFilter();
    toneFilter.type = 'lowpass';
    toneFilter.frequency.setValueAtTime(track.mode === 'cosmic' ? 1400 : 1950, now);
    toneFilter.frequency.exponentialRampToValueAtTime(420, now + 2.8);

    const env = ctx.createGain();
    const peak = track.mode === 'piano' ? 0.18 : track.mode === 'pulse' ? 0.14 : 0.11;
    env.gain.setValueAtTime(0.0001, now);
    env.gain.linearRampToValueAtTime(peak, now + (track.mode === 'cosmic' ? 0.18 : 0.025));
    env.gain.exponentialRampToValueAtTime(0.0001, now + (track.mode === 'pulse' ? 2.1 : 3.6));

    const osc1 = ctx.createOscillator();
    osc1.type = 'sine';
    osc1.frequency.value = freq;

    const osc2 = ctx.createOscillator();
    osc2.type = 'triangle';
    osc2.frequency.value = freq * 2;
    const g2 = ctx.createGain();
    g2.gain.value = track.mode === 'cosmic' ? 0.22 : 0.12;

    osc1.connect(toneFilter);
    osc2.connect(g2);
    g2.connect(toneFilter);
    toneFilter.connect(env);
    if (panner) {
      env.connect(panner);
      panner.connect(noteBus);
    } else {
      env.connect(noteBus);
    }

    osc1.start(now);
    osc2.start(now);
    osc1.stop(now + 4.0);
    osc2.stop(now + 4.0);
  }

  function drawVu() {
    if (!vuCtx) return;
    vuCtx.clearRect(0, 0, vuCanvas.width, vuCanvas.height);
    const bars = 4, bw = 3, gap = 3;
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
        h = Math.max(3, Math.min(14, Math.round((raw * 0.65 + wave * 0.55) * 14)));
      }
      vuCtx.fillStyle = isPlaying ? '#8fc7a4' : '#5c6470';
      vuCtx.fillRect(i * (bw + gap) + 1, 15 - h, bw, h);
    }
    if (isPlaying) vuRaf = requestAnimationFrame(drawVu);
  }

  function scheduleTrack() {
    clearInterval(chordTimer);
    clearInterval(noteTimer);
    const tr = TRACKS[trackIdx];
    playPadChord();
    setTimeout(playFeltNote, 650);
    chordTimer = setInterval(playPadChord, tr.chordMs);
    noteTimer = setInterval(playFeltNote, tr.noteMs);
  }

  function startAudio() {
    initAudio();
    if (ctx.state === 'suspended') ctx.resume();
    isPlaying = true;
    const vol = volSlider ? parseFloat(volSlider.value) : 0.55;
    masterGain.gain.cancelScheduledValues(ctx.currentTime);
    masterGain.gain.setTargetAtTime(vol * 0.68, ctx.currentTime, 0.7);
    dock.classList.add('is-playing');
    playBtn.textContent = '❚❚';
    playBtn.setAttribute('aria-label', 'Pause ambient audio');
    scheduleTrack();
    drawVu();
  }

  function pauseAudio() {
    isPlaying = false;
    clearInterval(chordTimer);
    clearInterval(noteTimer);
    if (vuRaf) cancelAnimationFrame(vuRaf);
    if (ctx && masterGain) {
      masterGain.gain.cancelScheduledValues(ctx.currentTime);
      masterGain.gain.setTargetAtTime(0.0001, ctx.currentTime, 0.35);
    }
    stopPads();
    dock.classList.remove('is-playing');
    playBtn.textContent = '▶';
    playBtn.setAttribute('aria-label', 'Play ambient audio');
    drawVu();
  }

  playBtn.addEventListener('click', () => (isPlaying ? pauseAudio() : startAudio()));

  if (expandBtn && panel) {
    expandBtn.addEventListener('click', () => {
      const open = panel.classList.toggle('open');
      expandBtn.textContent = open ? '▾' : '▴';
    });
  }

  if (volSlider) {
    volSlider.addEventListener('input', () => {
      if (ctx && masterGain && isPlaying) {
        masterGain.gain.setTargetAtTime(parseFloat(volSlider.value) * 0.68, ctx.currentTime, 0.1);
      }
    });
  }

  trackBtns.forEach((btn, idx) => {
    btn.addEventListener('click', () => {
      trackIdx = idx;
      chordIdx = 0;
      noteStep = 0;
      trackBtns.forEach((b, j) => b.classList.toggle('active', j === idx));
      if (titleEl) titleEl.textContent = TRACKS[idx].name;
      if (isPlaying) scheduleTrack();
      else startAudio();
    });
  });

  if (titleEl) titleEl.textContent = TRACKS[0].name;
  drawVu();
})();
