import React, { useEffect, useRef, useState } from 'react';
import type { DialogueChoice, DialogueTurn, PortraitKind } from '../state/chapterScript';

interface DialogueStageProps {
  turnData: DialogueTurn;
  instantReveal: boolean;
  reducedMotion: boolean;
  onChoose: (choice: DialogueChoice) => void;
  onTickType?: () => void;
}

export const DialogueStage: React.FC<DialogueStageProps> = ({
  turnData,
  instantReveal,
  reducedMotion,
  onChoose,
}) => {
  const [revealedCount, setRevealedCount] = useState(instantReveal ? turnData.line.length : 0);
  const [silencePct, setSilencePct] = useState(100);
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const hermanImgRef = useRef<HTMLImageElement | null>(null);
  const kowalImgRef = useRef<HTMLImageElement | null>(null);

  // Preload monochrome cooked portraits once
  useEffect(() => {
    const hImg = new Image();
    hImg.src = './assets/cooked/portrait_herman.webp';
    hImg.onload = () => {
      hermanImgRef.current = hImg;
    };
    const kImg = new Image();
    kImg.src = './assets/cooked/portrait_kowal.webp';
    kImg.onload = () => {
      kowalImgRef.current = kImg;
    };
  }, []);

  // Rhythmic 52 chars/sec typewriter reveal with punctuation pauses (reset per line change)
  useEffect(() => {
    if (instantReveal) {
      setRevealedCount(turnData.line.length);
      return;
    }
    setRevealedCount(0);
    let idx = 0;
    let timerId = 0;
    const step = () => {
      idx += 1;
      setRevealedCount(idx);
      if (idx < turnData.line.length) {
        const ch = turnData.line[idx - 1];
        const delay = ch === '.' || ch === '—' ? 95 : ch === ',' ? 55 : 19;
        timerId = window.setTimeout(step, delay);
      }
    };
    timerId = window.setTimeout(step, 24);
    return () => window.clearTimeout(timerId);
  }, [turnData.line, instantReveal]);

  // Timed Hold-Silence gentle countdown bar
  useEffect(() => {
    const timed = turnData.choices.find((c) => c.timedMs);
    if (!timed || !timed.timedMs) {
      setSilencePct(100);
      return;
    }
    const start = performance.now();
    const total = timed.timedMs;
    const iv = window.setInterval(() => {
      const rem = Math.max(0, 1 - (performance.now() - start) / total);
      setSilencePct(rem * 100);
    }, 50);
    return () => window.clearInterval(iv);
  }, [turnData]);

  // Live 60fps Animated Monochrome Speaker Portrait Canvas (Zero-Video Dynamic Rig)
  useEffect(() => {
    const cvs = canvasRef.current;
    if (!cvs) return;
    const ctx = cvs.getContext('2d');
    if (!ctx) return;

    let raf = 0;
    const render = (now: number) => {
      raf = requestAnimationFrame(render);
      const t = reducedMotion ? 0 : now * 0.001;
      const w = cvs.width;
      const h = cvs.height;
      ctx.fillStyle = '#08080a';
      ctx.fillRect(0, 0, w, h);

      const kind: PortraitKind = turnData.portrait;

      if (kind === 'herman' && hermanImgRef.current) {
        ctx.save();
        const breath = Math.sin(t * 1.9) * 1.4;
        ctx.translate(w * 0.5, h * 0.54 + breath);
        const im = hermanImgRef.current;
        const sc = Math.min((w * 0.92) / im.width, (h * 0.92) / im.height);
        ctx.drawImage(im, (-im.width * sc) / 2, (-im.height * sc) / 2, im.width * sc, im.height * sc);
        ctx.restore();
      } else if (kind === 'kowal' && kowalImgRef.current) {
        ctx.save();
        const shiftX = Math.sin(t * 1.6) * 2.0;
        ctx.drawImage(kowalImgRef.current, shiftX, 0, w, h);
        // Glinting peephole pinhole overhead
        ctx.fillStyle = `rgba(236,230,216,${(0.35 + 0.3 * Math.sin(t * 3.1)).toFixed(2)})`;
        ctx.beginPath();
        ctx.arc(w * 0.5, 11, 2.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      } else if (kind === 'phone') {
        // 60Hz vibrating copper dead wire behind three red wax tallies |||
        ctx.strokeStyle = '#8A2222';
        ctx.lineWidth = 3;
        for (let i = -1; i <= 1; i++) {
          ctx.beginPath();
          ctx.moveTo(w * 0.5 + i * 11, 18);
          ctx.lineTo(w * 0.5 + i * 11 + (i % 2), 46);
          ctx.stroke();
        }
        ctx.strokeStyle = '#ece6d8';
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        for (let x = 0; x <= w; x += 2) {
          const wave = Math.sin(x * 0.14 + t * 28) * 3.5 + Math.cos(x * 0.3 - t * 14) * 1.8;
          const y = h * 0.72 + wave;
          if (x === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();
        ctx.fillStyle = '#9d978c';
        ctx.font = 'bold 10px monospace';
        ctx.fillText('60HZ DEAD WIRE', 12, h - 10);
      } else if (kind === 'nadia') {
        // Live Belt Radio Ch. 6 Waveform + Pulsing Oxblood LED
        ctx.strokeStyle = 'rgba(236,230,216,0.2)';
        ctx.strokeRect(10, 26, w - 20, h - 54);
        ctx.strokeStyle = '#ece6d8';
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        const mid = h * 0.52;
        const active = revealedCount < turnData.line.length ? 1.0 : 0.22;
        for (let x = 14; x <= w - 14; x += 2) {
          const env = Math.sin(((x - 14) / (w - 28)) * Math.PI);
          const y = mid + (Math.sin(x * 0.22 + t * 15) * 12 + Math.cos(x * 0.41 - t * 9) * 6) * env * active;
          if (x === 14) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }
        ctx.stroke();

        // Pulsing CH. 6 LED
        const led = 0.5 + 0.5 * Math.sin(t * 5.2);
        ctx.fillStyle = `rgba(198, 46, 46, ${(0.55 + led * 0.45).toFixed(2)})`;
        ctx.beginPath();
        ctx.arc(w - 20, 16, 4, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ece6d8';
        ctx.font = 'bold 10px monospace';
        ctx.fillText('CH. 6 · RADIO', 12, 19);
      }

      // Subtle print scan frame
      ctx.strokeStyle = 'rgba(236, 230, 216, 0.16)';
      ctx.strokeRect(0.5, 0.5, w - 1, h - 1);
    };
    raf = requestAnimationFrame(render);
    return () => cancelAnimationFrame(raf);
  }, [turnData.portrait, turnData.line.length, revealedCount, reducedMotion]);

  const fullyRevealed = revealedCount >= turnData.line.length;
  const shownText = turnData.line.slice(0, revealedCount);

  return (
    <div className="dialogue-backdrop" data-testid="dialogue-stage">
      <div className="dialogue-box">
        <div className="portrait-frame">
          <canvas ref={canvasRef} width={112} height={112} style={{ width: '100%', height: '100%', display: 'block' }} />
        </div>
        <div>
          <div className="dialogue-speaker">{turnData.speaker}</div>
          <p
            className={`dialogue-line ${turnData.italic ? 'italic' : ''}`}
            onClick={() => {
              if (!fullyRevealed) setRevealedCount(turnData.line.length);
            }}
          >
            {shownText}
          </p>
          <div className="dialogue-choices">
            {fullyRevealed ? (
              turnData.choices.map((ch, idx) => (
                <button
                  key={idx}
                  type="button"
                  className={`choice-btn ${ch.isSilence ? 'silence' : ''} ${ch.isDeduction ? 'deduction' : ''}`}
                  onClick={() => onChoose(ch)}
                >
                  {ch.label}
                  {ch.timedMs && <span className="silence-bar" style={{ width: `${silencePct}%` }} />}
                </button>
              ))
            ) : (
              <button
                type="button"
                className="choice-btn"
                onClick={() => setRevealedCount(turnData.line.length)}
              >
                Reveal full line [Space / A]
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
