// Seamless Auto-Play Nordic Felt-Piano & Warm Architectural Ambient Engine (Zero Visible UI)
// Attempts immediate playback on entry; if blocked by browser autoplay policy, silently fades in on first gesture.
(function () {
  const CHORDS = [
    [130.81, 196.00, 246.94, 293.66], // Cmaj9
    [110.00, 164.81, 246.94, 261.63], // Am9
    [174.61, 220.00, 261.63, 329.63], // Fmaj7
    [146.83, 196.00, 246.94, 293.66], // G6/D
  ];
  const MELODY = [523.25, 587.33, 659.25, 783.99, 987.77, 659.25, 587.33, 493.88, 440.00, 523.25];

  let ctx = null;
  let masterGain = null;
  let padBus = null;
  let noteBus = null;
  let padFilter = null;
  let started = false;
  let chordIdx = 0;
  let noteStep = 0;
  let activePads = [];

  function buildHallImpulse(audioCtx, duration = 4.2, decay = 2.9) {
    const rate = audioCtx.sampleRate;
    const len = Math.floor(rate * duration);
    const buf = audioCtx.createBuffer(2, len, rate);
    for (let ch = 0; ch < 2; ch++) {
      const data = buf.getChannelData(ch);
      let prev = 0;
      for (let i = 0; i < len; i++) {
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
    if (!AudioCtx) return;
    ctx = new AudioCtx();

    masterGain = ctx.createGain();
    masterGain.gain.value = 0.0001;

    padFilter = ctx.createBiquadFilter();
    padFilter.type = 'lowpass';
    padFilter.frequency.value = 760;
    padFilter.Q.value = 0.7;

    padBus = ctx.createGain();
    padBus.gain.value = 0.52;

    noteBus = ctx.createGain();
    noteBus.gain.value = 0.62;

    const reverb = ctx.createConvolver();
    reverb.buffer = buildHallImpulse(ctx, 4.2, 2.9);

    const wet = ctx.createGain();
    wet.gain.value = 0.64;
    const dry = ctx.createGain();
    dry.gain.value = 0.36;

    const comp = ctx.createDynamicsCompressor();
    comp.threshold.value = -18;
    comp.ratio.value = 3;

    padBus.connect(padFilter);
    padFilter.connect(dry);
    padFilter.connect(reverb);

    noteBus.connect(dry);
    noteBus.connect(reverb);

    reverb.connect(wet);
    dry.connect(comp);
    wet.connect(comp);
    comp.connect(masterGain);
    masterGain.connect(ctx.destination);
  }

  function playPadChord() {
    if (!ctx || ctx.state !== 'running') return;
    const freqs = CHORDS[chordIdx % CHORDS.length];
    chordIdx++;
    const now = ctx.currentTime;

    activePads.forEach(({ osc, gain }) => {
      try {
        gain.gain.cancelScheduledValues(now);
        gain.gain.setTargetAtTime(0.0001, now, 0.9);
        osc.stop(now + 2.6);
      } catch (_) {}
    });
    activePads = [];

    padFilter.frequency.setTargetAtTime(760 + Math.sin(chordIdx * 0.9) * 160, now, 3.0);

    freqs.forEach((f, idx) => {
      const panner = ctx.createStereoPanner ? ctx.createStereoPanner() : null;
      if (panner) panner.pan.value = (idx - 1.5) * 0.28;

      [
        { type: 'sine', detune: -4.5 + idx * 1.4, level: idx === 0 ? 0.15 : 0.095 },
        { type: 'triangle', detune: 5.0 - idx * 1.1, level: 0.036 },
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
        activePads.push({ osc, gain });
      });
    });
  }

  function playFeltNote() {
    if (!ctx || ctx.state !== 'running') return;
    if (noteStep > 0 && Math.random() < 0.22) {
      noteStep++;
      return;
    }
    const freq = MELODY[(noteStep + Math.floor(Math.random() * 2)) % MELODY.length];
    noteStep++;

    const now = ctx.currentTime;
    const panner = ctx.createStereoPanner ? ctx.createStereoPanner() : null;
    if (panner) panner.pan.value = Math.random() * 0.8 - 0.4;

    const toneFilter = ctx.createBiquadFilter();
    toneFilter.type = 'lowpass';
    toneFilter.frequency.setValueAtTime(1900, now);
    toneFilter.frequency.exponentialRampToValueAtTime(420, now + 2.8);

    const env = ctx.createGain();
    env.gain.setValueAtTime(0.0001, now);
    env.gain.linearRampToValueAtTime(0.17, now + 0.025);
    env.gain.exponentialRampToValueAtTime(0.0001, now + 3.6);

    const osc1 = ctx.createOscillator();
    osc1.type = 'sine';
    osc1.frequency.value = freq;

    const osc2 = ctx.createOscillator();
    osc2.type = 'triangle';
    osc2.frequency.value = freq * 2;
    const g2 = ctx.createGain();
    g2.gain.value = 0.12;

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

  function beginPlayback() {
    if (started) return;
    started = true;
    masterGain.gain.cancelScheduledValues(ctx.currentTime);
    masterGain.gain.setTargetAtTime(0.36, ctx.currentTime, 1.0);
    playPadChord();
    setTimeout(playFeltNote, 650);
    setInterval(playPadChord, 8200);
    setInterval(playFeltNote, 1850);
  }

  function tryStart() {
    initAudio();
    if (!ctx) return;
    if (ctx.state === 'running') {
      beginPlayback();
      removeUnlockers();
    } else {
      ctx.resume().then(() => {
        if (ctx.state === 'running') {
          beginPlayback();
          removeUnlockers();
        }
      }).catch(() => {});
    }
  }

  const events = ['pointerdown', 'click', 'touchstart', 'keydown', 'wheel'];
  function removeUnlockers() {
    events.forEach((ev) => window.removeEventListener(ev, tryStart, { passive: true }));
  }
  events.forEach((ev) => window.addEventListener(ev, tryStart, { passive: true }));

  // Attempt immediate start on entry
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', tryStart, { once: true });
  } else {
    tryStart();
  }
})();
