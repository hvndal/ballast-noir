import React from 'react';
import { PROLOGUE_FRAMES } from '../state/chapterScript';

interface PrologueCurtainProps {
  beat: number;
  hasSavedSession: boolean;
  onAdvance: () => void;
  onSkip: (resume?: boolean) => void;
}

export const PrologueCurtain: React.FC<PrologueCurtainProps> = ({
  beat,
  hasSavedSession,
  onAdvance,
  onSkip,
}) => {
  const frame = PROLOGUE_FRAMES[Math.min(PROLOGUE_FRAMES.length - 1, beat)];

  return (
    <div className="prologue-overlay" data-testid="prologue-curtain" onClick={onAdvance}>
      <div className="pro-frame">
        <img
          key={frame.index}
          src={frame.image}
          alt={`Prologue Frame ${frame.index + 1}`}
          className="pro-img"
        />
        <div className="pro-vignette" />
      </div>
      <p className="pro-caption">{frame.caption}</p>
      <div className="pro-pips" aria-label="Prologue progress">
        {PROLOGUE_FRAMES.map((f) => (
          <span key={f.index} className={`pro-pip ${f.index === beat ? 'active' : ''}`} />
        ))}
      </div>
      <div className="pro-actions" onClick={(e) => e.stopPropagation()}>
        <button type="button" className="hud-btn" onClick={onAdvance}>
          {beat >= 2 ? 'ENTER ROOM 4A [SPACE / A]' : 'CONTINUE [SPACE / A]'}
        </button>
        {hasSavedSession && (
          <button type="button" className="hud-btn" onClick={() => onSkip(true)}>
            RESUME NIGHT
          </button>
        )}
        <button type="button" className="hud-btn" onClick={() => onSkip(false)}>
          SKIP
        </button>
      </div>
    </div>
  );
};
