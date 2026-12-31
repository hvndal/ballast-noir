import type { SurfaceKind } from '../engine/tenementLayout';

/**
 * Zero-KB Procedural Web Audio DSP + Sparse Solo Bowed Cello & Felt Piano Noir Soundscape.
 * Morphs acoustic stairwell slapback reverb continuously based on Herman's 3D elevation.
 */
export class NoirAudioEngine {
  private ctx: AudioContext | null = null;
  private masterGain: GainNode | null = null;
  private droneGain: GainNode | null = null;
  private windGain: GainNode | null = null;
  private buzzGain: GainNode | null = null;
  private musicTimer: number | null = null;
  private noiseBuffer: AudioBuffer | null = null;
  private enabled = true;
  private reverbMix = 0.06;
  private outdoorMix = 0.0;
  private alertLevel = 0.0;
  private lastFoghornTime = 0;

  public setEnabled(on: boolean): void {
    this.enabled = on;
    if (this.masterGain && this.ctx) {
      this.masterGain.gain.setTargetAtTime(on ? 0.72 : 0.0, this.ctx.currentTime, 0.08);
    }
  }

  public unlock(): void {
    if (typeof window === 'undefined') return;
    const AudioCtor = window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
    if (!AudioCtor) return;
    if (!this.ctx) {
      this.ctx = new AudioCtor();
      const limiter = this.ctx.createDynamicsCompressor();
      limiter.threshold.value = -3;
      limiter.ratio.value = 12;

      this.masterGain = this.ctx.createGain();
      this.masterGain.gain.value = this.enabled ? 0.72 : 0.0;
      this.masterGain.connect(limiter);
      limiter.connect(this.ctx.destination);

      this.noiseBuffer = this.buildNoiseBuffer(this.ctx);
      this.startAmbienceBeds(this.ctx, this.masterGain);
    }
    if (this.ctx.state === 'suspended') {
      void this.ctx.resume();
    }
  }

  private buildNoiseBuffer(ctx: AudioContext): AudioBuffer {
    const len = ctx.sampleRate * 2;
    const buf = ctx.createBuffer(1, len, ctx.sampleRate);
    const data = buf.getChannelData(0);
    for (let i = 0; i < len; i++) {
      data[i] = Math.random() * 2 - 1;
    }
    return buf;
  }

  private startAmbienceBeds(ctx: AudioContext, dest: AudioNode): void {
    // Low lonely D2 bowed cello fifth drone
    const cello1 = ctx.createOscillator();
    const cello2 = ctx.createOscillator();
    cello1.type = 'sawtooth';
    cello2.type = 'triangle';
    cello1.frequency.value = 73.42; // D2
    cello2.frequency.value = 110.0; // A2

    const filter = ctx.createBiquadFilter();
    filter.type = 'lowpass';
    filter.frequency.value = 195;
    filter.Q.value = 1.8;

    this.droneGain = ctx.createGain();
    this.droneGain.gain.value = 0.032;

    cello1.connect(filter);
    cello2.connect(filter);
    filter.connect(this.droneGain);
    this.droneGain.connect(dest);
    cello1.start();
    cello2.start();

    // Harbor cold wind noise bed
    if (this.noiseBuffer) {
      const windSrc = ctx.createBufferSource();
      windSrc.buffer = this.noiseBuffer;
      windSrc.loop = true;
      const windFilter = ctx.createBiquadFilter();
      windFilter.type = 'bandpass';
      windFilter.frequency.value = 380;
      windFilter.Q.value = 1.4;
      this.windGain = ctx.createGain();
      this.windGain.gain.value = 0.014;
      windSrc.connect(windFilter);
      windFilter.connect(this.windGain);
      this.windGain.connect(dest);
      windSrc.start();
    }

    // 120Hz exit bulb buzz for Zone 3A stealth alert
    const buzzOsc = ctx.createOscillator();
    buzzOsc.type = 'sawtooth';
    buzzOsc.frequency.value = 120;
    const buzzFlt = ctx.createBiquadFilter();
    buzzFlt.type = 'bandpass';
    buzzFlt.frequency.value = 240;
    buzzFlt.Q.value = 3.0;
    this.buzzGain = ctx.createGain();
    this.buzzGain.gain.value = 0.0;
    buzzOsc.connect(buzzFlt);
    buzzFlt.connect(this.buzzGain);
    this.buzzGain.connect(dest);
    buzzOsc.start();

    // Sparse felt-piano motif timer every 5-8s
    this.musicTimer = window.setInterval(() => {
      if (!this.enabled || !this.ctx || this.ctx.state !== 'running') return;
      if (Math.random() < 0.65) {
        const notes = [293.66, 329.63, 349.23, 440.0, 220.0]; // D minor noir felt piano
        this.playFeltNote(notes[Math.floor(Math.random() * notes.length)]);
      }
      const now = performance.now();
      if (this.outdoorMix > 0.5 && now - this.lastFoghornTime > 17000) {
        this.lastFoghornTime = now;
        this.playHarborFoghorn();
      }
    }, 4500);
  }

  public updateSpatialMix(reverbMix: number, outdoorMix: number, alertLevel: number): void {
    this.reverbMix = reverbMix;
    this.outdoorMix = outdoorMix;
    this.alertLevel = alertLevel;
    if (!this.ctx || !this.enabled) return;
    const t = this.ctx.currentTime;
    if (this.windGain) {
      this.windGain.gain.setTargetAtTime(0.012 + outdoorMix * 0.055, t, 0.25);
    }
    if (this.buzzGain) {
      this.buzzGain.gain.setTargetAtTime(alertLevel * 0.042, t, 0.08);
    }
    if (this.droneGain) {
      this.droneGain.gain.setTargetAtTime(0.03 + outdoorMix * 0.015, t, 0.3);
    }
  }

  public playFeltNote(freq = 293.66): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const t = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(freq, t);
    const lpf = this.ctx.createBiquadFilter();
    lpf.type = 'lowpass';
    lpf.frequency.setValueAtTime(920, t);
    lpf.frequency.exponentialRampToValueAtTime(240, t + 1.9);
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0.001, t);
    g.gain.linearRampToValueAtTime(0.045, t + 0.025);
    g.gain.exponentialRampToValueAtTime(0.0005, t + 2.2);
    osc.connect(lpf);
    lpf.connect(g);
    g.connect(this.masterGain);
    osc.start(t);
    osc.stop(t + 2.3);
  }

  public playStep(surface: SurfaceKind, creeping: boolean, hurrying = false): void {
    if (!this.enabled || !this.ctx || !this.masterGain || !this.noiseBuffer) return;
    const t = this.ctx.currentTime;
    const vol = (hurrying ? 1.18 : creeping ? 0.36 : 0.85) * (0.85 + Math.random() * 0.25);
    const decayScale = hurrying ? 0.85 : 1.0;

    const src = this.ctx.createBufferSource();
    src.buffer = this.noiseBuffer;
    const flt = this.ctx.createBiquadFilter();
    const g = this.ctx.createGain();

    if (surface === 'wood') {
      flt.type = 'lowpass';
      flt.frequency.value = 340 + Math.random() * 90;
      g.gain.setValueAtTime(0.11 * vol, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.095 * decayScale);
    } else if (surface === 'concrete') {
      flt.type = 'bandpass';
      flt.frequency.value = 780 + Math.random() * 140;
      flt.Q.value = 1.6;
      g.gain.setValueAtTime(0.14 * vol, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.065 * decayScale);
    } else if (surface === 'slush') {
      flt.type = 'highpass';
      flt.frequency.value = 1350 + Math.random() * 450;
      g.gain.setValueAtTime(0.12 * vol, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.14 * decayScale);
    } else {
      flt.type = 'bandpass';
      flt.frequency.value = 620 + Math.random() * 110;
      g.gain.setValueAtTime(0.11 * vol, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.07 * decayScale);
    }

    src.connect(flt);
    flt.connect(g);
    g.connect(this.masterGain);
    src.start(t);
    src.stop(t + 0.18);

    // Dual concrete stairwell slapback tails (78ms & 155ms) in Zone 2 & Vestibule
    if ((surface === 'concrete' || this.reverbMix > 0.25) && !creeping) {
      for (const [delayS, gainMul] of [[0.078, 0.36], [0.155, 0.18]] as const) {
        const echoSrc = this.ctx.createBufferSource();
        echoSrc.buffer = this.noiseBuffer;
        const echoLpf = this.ctx.createBiquadFilter();
        echoLpf.type = 'lowpass';
        echoLpf.frequency.value = 1250;
        const echoGain = this.ctx.createGain();
        echoGain.gain.setValueAtTime(0.09 * vol * gainMul * Math.max(0.4, this.reverbMix), t + delayS);
        echoGain.gain.exponentialRampToValueAtTime(0.0008, t + delayS + 0.09);
        echoSrc.connect(echoLpf);
        echoLpf.connect(echoGain);
        echoGain.connect(this.masterGain);
        echoSrc.start(t + delayS);
        echoSrc.stop(t + delayS + 0.12);
      }
    }
  }

  public playFlashlightClick(): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const t = this.ctx.currentTime;
    for (const [freq, delay, gainPeak] of [[2200, 0, 0.09], [950, 0.011, 0.07]] as const) {
      const osc = this.ctx.createOscillator();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(freq, t + delay);
      const hpf = this.ctx.createBiquadFilter();
      hpf.type = 'highpass';
      hpf.frequency.value = 700;
      const g = this.ctx.createGain();
      g.gain.setValueAtTime(gainPeak, t + delay);
      g.gain.exponentialRampToValueAtTime(0.001, t + delay + 0.014);
      osc.connect(hpf);
      hpf.connect(g);
      g.connect(this.masterGain);
      osc.start(t + delay);
      osc.stop(t + delay + 0.018);
    }
  }

  public playDoorKnock(): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const base = this.ctx.currentTime;
    for (const offset of [0, 0.16]) {
      const osc = this.ctx.createOscillator();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(118, base + offset);
      osc.frequency.exponentialRampToValueAtTime(52, base + offset + 0.08);
      const g = this.ctx.createGain();
      g.gain.setValueAtTime(0.26, base + offset);
      g.gain.exponentialRampToValueAtTime(0.001, base + offset + 0.11);
      osc.connect(g);
      g.connect(this.masterGain);
      osc.start(base + offset);
      osc.stop(base + offset + 0.12);
    }
  }

  public playPhoneRing(): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const t = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    osc.type = 'square';
    osc.frequency.setValueAtTime(1420, t);
    const lpf = this.ctx.createBiquadFilter();
    lpf.type = 'bandpass';
    lpf.frequency.value = 1800;
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0.038, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + 0.34);
    osc.connect(lpf);
    lpf.connect(g);
    g.connect(this.masterGain);
    osc.start(t);
    osc.stop(t + 0.36);
  }

  public playSpringCreak(): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const t = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    osc.type = 'sawtooth';
    osc.frequency.setValueAtTime(380, t);
    osc.frequency.linearRampToValueAtTime(295, t + 0.24);
    osc.frequency.linearRampToValueAtTime(340, t + 0.42);
    const bpf = this.ctx.createBiquadFilter();
    bpf.type = 'bandpass';
    bpf.frequency.value = 1100;
    bpf.Q.value = 6.0;
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0.055, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + 0.45);
    osc.connect(bpf);
    bpf.connect(g);
    g.connect(this.masterGain);
    osc.start(t);
    osc.stop(t + 0.48);
  }

  public playPaperTear(intensity = 0.7): void {
    if (!this.enabled || !this.ctx || !this.masterGain || !this.noiseBuffer) return;
    const t = this.ctx.currentTime;
    const src = this.ctx.createBufferSource();
    src.buffer = this.noiseBuffer;
    const hpf = this.ctx.createBiquadFilter();
    hpf.type = 'highpass';
    hpf.frequency.value = 1850;
    const bpf = this.ctx.createBiquadFilter();
    bpf.type = 'bandpass';
    bpf.frequency.setValueAtTime(3400 + intensity * 1100, t);
    bpf.Q.value = 2.4;
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0.09 * Math.min(1, intensity), t);
    g.gain.exponentialRampToValueAtTime(0.001, t + 0.085);
    src.connect(hpf);
    hpf.connect(bpf);
    bpf.connect(g);
    g.connect(this.masterGain);
    src.start(t);
    src.stop(t + 0.095);
  }

  public playCylinderClick(): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const t = this.ctx.currentTime;
    const osc = this.ctx.createOscillator();
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(2200, t);
    osc.frequency.exponentialRampToValueAtTime(640, t + 0.025);
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0.11, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + 0.032);
    osc.connect(g);
    g.connect(this.masterGain);
    osc.start(t);
    osc.stop(t + 0.035);
  }

  public playPenScratch(): void {
    if (!this.enabled || !this.ctx || !this.masterGain || !this.noiseBuffer) return;
    const t = this.ctx.currentTime;
    const src = this.ctx.createBufferSource();
    src.buffer = this.noiseBuffer;
    const bpf = this.ctx.createBiquadFilter();
    bpf.type = 'bandpass';
    bpf.frequency.setValueAtTime(2800, t);
    bpf.frequency.linearRampToValueAtTime(4100, t + 0.35);
    bpf.Q.value = 3.5;
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0.065, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + 0.38);
    src.connect(bpf);
    bpf.connect(g);
    g.connect(this.masterGain);
    src.start(t);
    src.stop(t + 0.4);
  }

  public playHarborFoghorn(): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const t = this.ctx.currentTime;
    const o1 = this.ctx.createOscillator();
    const o2 = this.ctx.createOscillator();
    const o3 = this.ctx.createOscillator();
    o1.type = 'sawtooth';
    o2.type = 'sawtooth';
    o3.type = 'triangle';
    o1.frequency.value = 55.0;
    o2.frequency.value = 55.45;
    o3.frequency.value = 82.41;
    const lpf = this.ctx.createBiquadFilter();
    lpf.type = 'lowpass';
    lpf.frequency.setValueAtTime(140, t);
    lpf.frequency.linearRampToValueAtTime(260, t + 0.8);
    lpf.frequency.linearRampToValueAtTime(115, t + 2.8);
    const g = this.ctx.createGain();
    g.gain.setValueAtTime(0.001, t);
    g.gain.linearRampToValueAtTime(0.065, t + 0.55);
    g.gain.exponentialRampToValueAtTime(0.0006, t + 3.1);
    o1.connect(lpf);
    o2.connect(lpf);
    o3.connect(lpf);
    lpf.connect(g);
    g.connect(this.masterGain);
    o1.start(t);
    o2.start(t);
    o3.start(t);
    o1.stop(t + 3.2);
    o2.stop(t + 3.2);
    o3.stop(t + 3.2);
  }

  public playSpliceRewind(): void {
    if (!this.enabled || !this.ctx || !this.masterGain) return;
    const t = this.ctx.currentTime;
    // Projector shutter clack
    const clack = this.ctx.createOscillator();
    clack.type = 'square';
    clack.frequency.setValueAtTime(180, t);
    clack.frequency.exponentialRampToValueAtTime(48, t + 0.08);
    const cg = this.ctx.createGain();
    cg.gain.setValueAtTime(0.24, t);
    cg.gain.exponentialRampToValueAtTime(0.001, t + 0.09);
    clack.connect(cg);
    cg.connect(this.masterGain);
    clack.start(t);
    clack.stop(t + 0.1);

    // Reverse cello scrape sweep
    const rev = this.ctx.createOscillator();
    rev.type = 'sawtooth';
    rev.frequency.setValueAtTime(140, t + 0.06);
    rev.frequency.exponentialRampToValueAtTime(420, t + 0.78);
    const lpf = this.ctx.createBiquadFilter();
    lpf.type = 'bandpass';
    lpf.frequency.value = 680;
    const rg = this.ctx.createGain();
    rg.gain.setValueAtTime(0.005, t + 0.06);
    rg.gain.linearRampToValueAtTime(0.085, t + 0.7);
    rg.gain.exponentialRampToValueAtTime(0.001, t + 0.86);
    rev.connect(lpf);
    lpf.connect(rg);
    rg.connect(this.masterGain);
    rev.start(t + 0.06);
    rev.stop(t + 0.88);
  }

  public dispose(): void {
    if (this.musicTimer !== null) window.clearInterval(this.musicTimer);
    if (this.ctx) void this.ctx.close();
  }
}
