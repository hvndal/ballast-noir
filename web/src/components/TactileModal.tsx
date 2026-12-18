import React, { useEffect, useRef, useState } from 'react';
import type { GameState } from '../state/gameReducer';
import type { NoirAudioEngine } from '../audio/NoirAudioEngine';

interface TactileModalProps {
  kind: 'mirror' | 'desk' | 'phone' | 'envelope';
  state: GameState;
  audio: NoirAudioEngine;
  onClose: () => void;
  onMirrorWiped: () => void;
  onDeskStubFound: () => void;
  onDrawerAction: (field: 'drawerOpened' | 'watchTapped' | 'cylinderSpun') => void;
  onPhoneLifted: () => void;
  onEnvelopeTorn: () => void;
}

export const TactileModal: React.FC<TactileModalProps> = ({
  kind,
  state,
  audio,
  onClose,
  onMirrorWiped,
  onDeskStubFound,
  onDrawerAction,
  onPhoneLifted,
  onEnvelopeTorn,
}) => {
  const cvsRef = useRef<HTMLCanvasElement | null>(null);
  const [deskTab, setDeskTab] = useState<'slip' | 'drawer'>('slip');
  const [wipePct, setWipePct] = useState(state.mirrorWiped ? 100 : 0);
  const [phoneLift, setPhoneLift] = useState(state.phoneLifted ? 100 : 0);
  const [tearPct, setTearPct] = useState(state.box4ATorn ? 100 : 0);
  const [cylinderAngle, setCylinderAngle] = useState(0);
  const draggingRef = useRef(false);
  const lastDragPtRef = useRef<{ x: number; y: number } | null>(null);

  // Mirror fog grid (16x16 downsampled ROI)
  const fogMaskRef = useRef<Uint8Array>(new Uint8Array(16 * 16).fill(state.mirrorWiped ? 0 : 1));
  const mirrorImgRef = useRef<HTMLImageElement | null>(null);

  useEffect(() => {
    if (kind === 'mirror') {
      const im = new Image();
      im.src = './assets/cooked/mirror_ink.webp';
      im.onload = () => {
        mirrorImgRef.current = im;
      };
    }
  }, [kind]);

  // Draw the active tactile 380x420 panel at smooth 60fps during interactions
  useEffect(() => {
    const cvs = cvsRef.current;
    if (!cvs) return;
    const ctx = cvs.getContext('2d');
    if (!ctx) return;

    let raf = 0;
    const draw = (now: number) => {
      raf = requestAnimationFrame(draw);
      const t = now * 0.001;
      const w = cvs.width;
      const h = cvs.height;
      ctx.fillStyle = '#09090b';
      ctx.fillRect(0, 0, w, h);

      if (kind === 'mirror') {
        if (mirrorImgRef.current) {
          const im = mirrorImgRef.current;
          const sc = Math.max(w / im.width, h / im.height);
          ctx.drawImage(im, (w - im.width * sc) / 2, (h - im.height * sc) / 2, im.width * sc, im.height * sc);
        }
        // Pulsing single oxblood pager LED behind shoulder
        const p = 0.55 + 0.45 * Math.sin(t * 4.5);
        ctx.fillStyle = `rgba(195, 42, 42, ${p.toFixed(2)})`;
        ctx.beginPath();
        ctx.arc(w * 0.72, h * 0.67, 5, 0, Math.PI * 2);
        ctx.fill();

        // Soft condensation fog overlay (zero hard grid borders)
        const mask = fogMaskRef.current;
        const cw = w / 16;
        const ch = h / 16;
        ctx.fillStyle = 'rgba(218, 222, 228, 0.92)';
        ctx.beginPath();
        for (let r = 0; r < 16; r++) {
          for (let c = 0; c < 16; c++) {
            if (mask[r * 16 + c]) {
              ctx.rect(c * cw, r * ch, cw + 0.6, ch + 0.6);
            }
          }
        }
        ctx.fill();
      } else if (kind === 'desk') {
        if (deskTab === 'slip') {
          // Damp Harbor Registry Stub #409
          ctx.fillStyle = '#ebe3d2';
          ctx.fillRect(28, 36, w - 56, h - 72);
          ctx.strokeStyle = '#18181a';
          ctx.lineWidth = 2;
          ctx.strokeRect(28, 36, w - 56, h - 72);
          ctx.fillStyle = '#161618';
          ctx.font = 'bold 14px monospace';
          ctx.fillText('HARBOR REGISTRY · BERTH 14', 48, 72);
          ctx.fillText('SLIP NO. #409  /  CRANE SHIFT', 48, 96);
          ctx.strokeStyle = '#9a9181';
          ctx.beginPath();
          ctx.moveTo(46, 112);
          ctx.lineTo(w - 46, 112);
          ctx.stroke();

          ctx.font = '15px Georgia, serif';
          ctx.fillText('Vessel: MV Helga (Seized)', 48, 152);
          ctx.fillText('Dock Log Time:', 48, 198);

          // Razor-scraped 22:10 forgery spot
          ctx.fillStyle = '#d6cebd';
          ctx.fillRect(172, 178, 86, 30);
          ctx.fillStyle = '#141416';
          ctx.font = 'bold 18px monospace';
          ctx.fillText('22:10', 184, 199);

          if (state.deskStubFound) {
            ctx.strokeStyle = '#8A2222';
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            ctx.ellipse(215, 193, 44, 18, -0.06, 0, Math.PI * 2);
            ctx.stroke();
            ctx.fillStyle = '#8A2222';
            ctx.font = 'bold 12px monospace';
            ctx.fillText('RAZOR-THINNED PAPER FIBERS', 48, 250);
          } else {
            ctx.fillStyle = '#8A2222';
            ctx.font = 'bold 12px monospace';
            ctx.fillText('TAP [22:10] TO INSPECT SCRAPE', 48, 250);
          }
          ctx.fillStyle = '#333';
          ctx.font = '13px Georgia, serif';
          ctx.fillText('Clerk Signature: ____________', 48, 320);
        } else {
          // Bedside Top Drawer on folded white cotton handkerchief
          ctx.fillStyle = '#181614';
          ctx.fillRect(24, 30, w - 48, h - 60);
          ctx.fillStyle = '#ece6da';
          ctx.fillRect(46, 62, w - 92, h - 124);

          // Cracked 10:45 Wristwatch on upper left
          ctx.save();
          ctx.translate(122, 165);
          ctx.fillStyle = '#111';
          ctx.fillRect(-16, -68, 32, 136);
          ctx.fillStyle = '#f5f1e8';
          ctx.beginPath();
          ctx.arc(0, 0, 38, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = '#141416';
          ctx.lineWidth = 3;
          ctx.stroke();
          // Hands locked at 10:45
          ctx.beginPath();
          ctx.moveTo(0, 0);
          ctx.lineTo(-15, -12);
          ctx.moveTo(0, 0);
          ctx.lineTo(-26, 0);
          ctx.stroke();
          // Cracked glass across 10:45
          ctx.strokeStyle = '#666';
          ctx.lineWidth = 1.2;
          ctx.beginPath();
          ctx.moveTo(-24, -22);
          ctx.lineTo(18, 20);
          ctx.moveTo(-4, -3);
          ctx.lineTo(28, -10);
          ctx.stroke();
          ctx.restore();
          ctx.fillStyle = '#161513';
          ctx.font = 'bold 11px monospace';
          ctx.fillText('TAP CROWN (10:45)', 66, 254);

          // Cold .38 Snub-Nose Cylinder (4 brass chambers loaded)
          ctx.save();
          ctx.translate(268, 205);
          ctx.rotate(cylinderAngle);
          ctx.fillStyle = '#1b1b20';
          ctx.beginPath();
          ctx.arc(0, 0, 52, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = '#070709';
          ctx.lineWidth = 2.5;
          ctx.stroke();
          for (let c = 0; c < 6; c++) {
            const ang = (c / 6) * Math.PI * 2;
            const cx = Math.cos(ang) * 28;
            const cy = Math.sin(ang) * 28;
            ctx.beginPath();
            ctx.arc(cx, cy, 11, 0, Math.PI * 2);
            if (c < 4) {
              ctx.fillStyle = '#b4a379'; // 4 loaded brass rims!
            } else {
              ctx.fillStyle = '#08080a'; // 2 empty chambers
            }
            ctx.fill();
            ctx.strokeStyle = '#333';
            ctx.lineWidth = 1.5;
            ctx.stroke();
          }
          ctx.fillStyle = '#ece6d8';
          ctx.beginPath();
          ctx.arc(0, 0, 8, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();
          ctx.fillStyle = '#161513';
          ctx.font = 'bold 11px monospace';
          ctx.fillText('FLICK .38 CYLINDER (4/6)', 190, 286);
        }
      } else if (kind === 'phone') {
        // Wall Plaster + Revealed ||| Red Wax Tallies completely hidden behind cradle bar until lifted!
        ctx.fillStyle = '#ded7c7';
        ctx.fillRect(0, 0, w, h);
        ctx.strokeStyle = '#8A2222';
        ctx.lineWidth = 5;
        ctx.lineCap = 'round';
        for (let i = -1; i <= 1; i++) {
          ctx.beginPath();
          ctx.moveTo(w * 0.5 + i * 16, 146);
          ctx.lineTo(w * 0.5 + i * 16 + (i === 0 ? 2 : -1), 178);
          ctx.stroke();
        }
        // Black Bakelite base box & rotary dial
        ctx.fillStyle = '#111114';
        ctx.fillRect(102, 224, 176, 142);
        ctx.strokeStyle = '#ece6d8';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.arc(w * 0.5, 296, 44, 0, Math.PI * 2);
        ctx.stroke();
        for (let d = 0; d < 10; d++) {
          const da = -Math.PI * 0.7 + (d / 10) * Math.PI * 1.5;
          ctx.beginPath();
          ctx.arc(w * 0.5 + Math.cos(da) * 30, 296 + Math.sin(da) * 30, 4.5, 0, Math.PI * 2);
          ctx.fillStyle = '#e5dfd1';
          ctx.fill();
        }

        // Liftable Bakelite Handset (completely covers y=132..192 when resting!)
        const liftPx = (phoneLift / 100) * 104;
        ctx.save();
        ctx.translate(0, -liftPx);
        ctx.fillStyle = '#08080a';
        ctx.fillRect(68, 132, 244, 58);
        ctx.beginPath();
        ctx.arc(84, 184, 24, 0, Math.PI * 2);
        ctx.arc(296, 184, 24, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();

        ctx.fillStyle = '#141416';
        ctx.font = 'bold 12px monospace';
        ctx.fillText(phoneLift >= 65 ? 'CRADLE OPEN · ||| REVEALED' : 'DRAG RECEIVER UPWARD TO LIFT', 74, 34);
      } else if (kind === 'envelope') {
        // Box 4A Brine Envelope + Cracked Anchor Wax Seal + Sliding Berth 14 Note
        ctx.fillStyle = '#141312';
        ctx.fillRect(0, 0, w, h);

        // Slide out note cleanly upward ABOVE flap when torn!
        const slideUp = Math.max(0, (tearPct - 45) / 55) * 118;
        if (slideUp > 2) {
          ctx.fillStyle = '#f5f0e2';
          ctx.fillRect(54, 152 - slideUp, w - 108, 145);
          ctx.strokeStyle = '#18181a';
          ctx.strokeRect(54, 152 - slideUp, w - 108, 145);
          ctx.fillStyle = '#8A2222';
          ctx.font = 'italic 15px Georgia, serif';
          ctx.fillText('Berth 14 — Crane 04.', 72, 192 - slideUp);
          ctx.fillText('Check the cold locker', 72, 216 - slideUp);
          ctx.fillText('before 22:10.  — N.', 72, 240 - slideUp);
        }

        // Cream brine envelope body
        ctx.fillStyle = '#dbd2bf';
        ctx.fillRect(36, 178, w - 72, 185);
        ctx.strokeStyle = '#18181a';
        ctx.lineWidth = 2;
        ctx.strokeRect(36, 178, w - 72, 185);

        // Jagged tear seam & cracked #8A2222 wax seal
        const tearX = 36 + (tearPct / 100) * (w - 72);
        ctx.strokeStyle = '#141416';
        ctx.setLineDash([6, 4]);
        ctx.beginPath();
        ctx.moveTo(tearX, 224);
        ctx.lineTo(w - 36, 224);
        ctx.stroke();
        ctx.setLineDash([]);

        if (tearPct < 92) {
          ctx.fillStyle = '#8A2222';
          ctx.beginPath();
          ctx.arc(w * 0.5, 224, 22, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = '#4f1010';
          ctx.stroke();
        }
        ctx.fillStyle = '#141416';
        ctx.font = 'bold 12px monospace';
        ctx.fillText(tearPct >= 78 ? 'WAX SEAL TORN OPEN' : 'DRAG HORIZONTALLY TO TEAR WAX', 64, 338);
      }
    };
    raf = requestAnimationFrame(draw);
    return () => cancelAnimationFrame(raf);
  }, [kind, deskTab, state.deskStubFound, phoneLift, tearPct, cylinderAngle]);

  const handlePointer = (clientX: number, clientY: number, isClick = false) => {
    const cvs = cvsRef.current;
    if (!cvs) return;
    const rect = cvs.getBoundingClientRect();
    const x = ((clientX - rect.left) / rect.width) * cvs.width;
    const y = ((clientY - rect.top) / rect.height) * cvs.height;

    if (kind === 'mirror') {
      const col = Math.floor((x / cvs.width) * 16);
      const row = Math.floor((y / cvs.height) * 16);
      const m = fogMaskRef.current;
      let changed = false;
      for (let dr = -1; dr <= 1; dr++) {
        for (let dc = -1; dc <= 1; dc++) {
          const rr = row + dr;
          const cc = col + dc;
          if (rr >= 0 && rr < 16 && cc >= 0 && cc < 16 && m[rr * 16 + cc]) {
            m[rr * 16 + cc] = 0;
            changed = true;
          }
        }
      }
      if (changed) {
        audio.playStep('tile', true);
      }
      // Check center ROI clearance
      let cleared = 0;
      let total = 0;
      for (let r = 3; r <= 12; r++) {
        for (let c = 3; c <= 13; c++) {
          total++;
          if (!m[r * 16 + c]) cleared++;
        }
      }
      const pct = Math.round((cleared / total) * 100);
      setWipePct(pct);
      if (pct >= 42 && !state.mirrorWiped) {
        onMirrorWiped();
      }
    } else if (kind === 'desk') {
      if (deskTab === 'slip' && isClick && x >= 150 && x <= 280 && y >= 155 && y <= 235) {
        audio.playPenScratch();
        onDeskStubFound();
      } else if (deskTab === 'drawer') {
        if (isClick && x >= 70 && x <= 175 && y >= 110 && y <= 230) {
          audio.playCylinderClick();
          onDrawerAction('watchTapped');
        } else if (!isClick && lastDragPtRef.current) {
          const dx = x - lastDragPtRef.current.x;
          if (Math.abs(dx) > 4) {
            setCylinderAngle((a) => a + dx * 0.04);
            audio.playCylinderClick();
            onDrawerAction('cylinderSpun');
          }
        }
      }
    } else if (kind === 'phone' && lastDragPtRef.current) {
      const dy = lastDragPtRef.current.y - y;
      if (dy > 1 || dy < -1) {
        setPhoneLift((prev) => {
          const next = Math.max(0, Math.min(100, prev + dy * 1.1));
          if (next >= 65 && !state.phoneLifted) {
            audio.playPhoneRing();
            onPhoneLifted();
          }
          return next;
        });
      }
    } else if (kind === 'envelope' && lastDragPtRef.current) {
      const dx = Math.abs(x - lastDragPtRef.current.x);
      if (dx > 1.5 && tearPct < 100) {
        audio.playPaperTear(Math.min(1, dx / 18));
        setTearPct((prev) => {
          const next = Math.min(100, prev + dx * 0.55);
          if (next >= 78 && !state.box4ATorn) {
            onEnvelopeTorn();
          }
          return next;
        });
      }
    }
    lastDragPtRef.current = { x, y };
  };

  return (
    <div className="modal-overlay" data-testid={`modal-${kind}`} onClick={onClose}>
      <div className="modal-card" onClick={(e) => e.stopPropagation()}>
        <header className="modal-header">
          <div className="modal-title">
            {kind === 'mirror' && 'ROOM 4A · BATHROOM MIRROR'}
            {kind === 'desk' && 'ROOM 4A · WRITING DESK & TOP DRAWER'}
            {kind === 'phone' && '4F LANDING · ROTARY WALL TELEPHONE'}
            {kind === 'envelope' && 'VESTIBULE · MAILBOX 4A BRINE ENVELOPE'}
          </div>
          <button type="button" className="hud-btn" onClick={onClose}>
            CLOSE [B / ESC]
          </button>
        </header>

        <div className="modal-split">
          <div className="tactile-canvas-wrap">
            <canvas
              ref={cvsRef}
              width={380}
              height={420}
              className="tactile-canvas"
              onPointerDown={(e) => {
                audio.unlock();
                draggingRef.current = true;
                (e.currentTarget as HTMLCanvasElement).setPointerCapture(e.pointerId);
                const rect = e.currentTarget.getBoundingClientRect();
                lastDragPtRef.current = {
                  x: ((e.clientX - rect.left) / rect.width) * 380,
                  y: ((e.clientY - rect.top) / rect.height) * 420,
                };
                handlePointer(e.clientX, e.clientY, true);
              }}
              onPointerMove={(e) => {
                if (draggingRef.current) handlePointer(e.clientX, e.clientY, false);
              }}
              onPointerUp={() => {
                draggingRef.current = false;
                lastDragPtRef.current = null;
              }}
            />
          </div>

          <div className="modal-copy">
            {kind === 'mirror' && (
              <>
                <h2>Cold Condensation on Cracked Glass</h2>
                <p>
                  {state.mirrorWiped
                    ? 'Behind Herman’s shoulder, a tiny red pager light blinks on the sink porcelain. He has seen this reflection before.'
                    : `Drag across the glass (${wipePct}% cleared). Warm steam hides what waits behind him.`}
                </p>
              </>
            )}

            {kind === 'desk' && (
              <>
                <div className="tab-row">
                  <button
                    type="button"
                    className={`tab-btn ${deskTab === 'slip' ? 'active' : ''}`}
                    onClick={() => setDeskTab('slip')}
                  >
                    REGISTRY SLIP
                  </button>
                  <button
                    type="button"
                    className={`tab-btn ${deskTab === 'drawer' ? 'active' : ''}`}
                    onClick={() => {
                      setDeskTab('drawer');
                      onDrawerAction('drawerOpened');
                    }}
                  >
                    TOP DRAWER
                  </button>
                </div>
                {deskTab === 'slip' ? (
                  <>
                    <h2>Harbor Registry Stub #409</h2>
                    <p>
                      {state.deskStubFound
                        ? 'Clue logged: someone scraped out the original timestamp with a single-edge blade after the stamp dried at 22:10.'
                        : 'Tap directly on the smeared [22:10] figure to check the paper fiber.'}
                    </p>
                  </>
                ) : (
                  <>
                    <h2>Cracked Watch &amp; .38 Snub-Nose</h2>
                    <p>
                      Glass stopped cleanly at 10:45. Beside the cotton rag rests a four-round .38 cylinder—checked once, left pocketed.
                    </p>
                  </>
                )}
              </>
            )}

            {kind === 'phone' && (
              <>
                <h2>Heavy Bakelite Receiver</h2>
                <p>
                  {state.phoneLifted
                    ? 'Behind the cradle hook: three sharp ||| wax scratches carved into damp plaster.'
                    : 'Drag the receiver upward off the hook to break the ringing line.'}
                </p>
              </>
            )}

            {kind === 'envelope' && (
              <>
                <h2>Anchor-Sealed Brine Paper</h2>
                <p>
                  {state.box4ATorn
                    ? 'Nadia’s slip is logged in your Pocket Ledger. Open [LEDGER] to cross-reference the 22:10 dates.'
                    : 'Drag steadily across the red wax seal to tear the paper seam open.'}
                </p>
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
